// The Python-facing Carbon identity is independent of the selected binding.
#define PY_SSIZE_T_CLEAN
#include <Python.h>
#include "carbongrpc/client/metadata.h"
#include "carbon/destiny/v1/matchmaking.grpc.pb.h"
#include "carbon/destiny/v1/replication.grpc.pb.h"
#include "carbon/destiny/v1/simulation.grpc.pb.h"
#include <google/protobuf/util/json_util.h>
#include <chrono>
#include <cmath>
#include <memory>
#include <string_view>

namespace {
namespace api = carbon::destiny::v1;
using monolith_grpc::client::Metadata;
using Channel = std::shared_ptr<grpc::Channel>;
using Millis = std::chrono::milliseconds;
PyObject* rpc_error = nullptr;

class WithoutGil {
    PyThreadState* thread_ = PyEval_SaveThread();
public:
    ~WithoutGil() { PyEval_RestoreThread(thread_); }
};

template <PyObject* (*Function)(PyObject*, PyObject*)>
PyObject* guarded(PyObject* self, PyObject* args) {
    try {
        return Function(self, args);
    } catch (const std::bad_alloc&) {
        return PyErr_NoMemory();
    } catch (const std::exception& e) {
        PyErr_SetString(PyExc_RuntimeError, e.what());
        return nullptr;
    }
}

PyObject* configure(PyObject*, PyObject* args) {
    const char *instance, *token;
    if (!PyArg_ParseTuple(args, "ss", &instance, &token)) return nullptr;
    Metadata::set_application_instance_uuid(instance);
    Metadata::set_auth_token(token);
    Py_RETURN_NONE;
}

PyObject* identity(PyObject*, PyObject*) {
    return Py_BuildValue("(ssK)", Metadata::application_instance_uuid().c_str(),
        Metadata::auth_token().c_str(), static_cast<unsigned long long>(Metadata::auth_generation()));
}

constexpr char channel_key[] = "destiny.carbon.Channel";
constexpr char stream_key[] = "destiny.carbon.Stream";

template <class T, const char* Key>
PyObject* capsule(std::unique_ptr<T> value) {
    auto result = PyCapsule_New(value.get(), Key, [](PyObject* obj) {
        delete static_cast<T*>(PyCapsule_GetPointer(obj, Key));
    });
    if (result) value.release();
    return result;
}

PyObject* open_channel(PyObject*, PyObject* args) {
    const char* address;
    int tls;
    if (!PyArg_ParseTuple(args, "sp", &address, &tls)) return nullptr;
    auto creds = tls ? grpc::SslCredentials(grpc::SslCredentialsOptions{})
                     : grpc::InsecureChannelCredentials();
    return capsule<Channel, channel_key>(std::make_unique<Channel>(grpc::CreateChannel(address, creds)));
}

PyObject* status_error(const grpc::Status& status) {
    auto args = Py_BuildValue("(is)", static_cast<int>(status.error_code()), status.error_message().c_str());
    if (args) {
        PyErr_SetObject(rpc_error, args);
        Py_DECREF(args);
    }
    return nullptr;
}

bool parse(const char* body, google::protobuf::Message* message) {
    auto result = google::protobuf::util::JsonStringToMessage(body, message);
    if (!result.ok()) PyErr_SetString(PyExc_ValueError, result.ToString().c_str());
    return result.ok();
}

PyObject* encode(const google::protobuf::Message& message) {
    std::string body;
    auto result = google::protobuf::util::MessageToJsonString(message, &body);
    if (!result.ok()) {
        PyErr_SetString(PyExc_RuntimeError, result.ToString().c_str());
        return nullptr;
    }
    return PyUnicode_FromStringAndSize(body.data(), static_cast<Py_ssize_t>(body.size()));
}

struct Call {
    Channel channel;
    std::string method;
    const char* body;
    Millis timeout;

    bool read(PyObject* args) {
        PyObject* handle;
        const char* name;
        double seconds;
        if (!PyArg_ParseTuple(args, "Ossd", &handle, &name, &body, &seconds)) return false;
        auto ptr = static_cast<Channel*>(PyCapsule_GetPointer(handle, channel_key));
        if (!ptr) return false;
        if (!std::isfinite(seconds) || seconds <= 0 || seconds > 86400) {
            PyErr_SetString(PyExc_ValueError, "RPC deadline must be between zero and one day");
            return false;
        }
        channel = *ptr;
        method = name;
        timeout = Millis(static_cast<long long>(std::ceil(seconds * 1000)));
        return true;
    }

    void prepare(grpc::ClientContext& context) const {
        // Original carbon-grpc wire metadata and credential rotation semantics.
        Metadata::ApplyToContext(context);
        context.set_deadline(std::chrono::system_clock::now() + timeout);
    }

    template<class Service, class Request, class Response>
    PyObject* unary(grpc::Status (Service::Stub::*invoke)(grpc::ClientContext*, const Request&, Response*)) {
        Request request;
        if (!parse(body, &request)) return nullptr;
        Response response;
        grpc::ClientContext context;
        prepare(context);
        auto stub = Service::NewStub(channel);
        grpc::Status status;
        {
            WithoutGil release;
            status = (stub.get()->*invoke)(&context, request, &response);
        }
        return status.ok() ? encode(response) : status_error(status);
    }
};

PyObject* unary(PyObject*, PyObject* args) {
    Call call;
    if (!call.read(args)) return nullptr;
    using M = api::MatchmakingService;
    if (call.method == "PlaceTogether") return call.unary<M>(&M::Stub::PlaceTogether);
    if (call.method == "ResolvePlacement") return call.unary<M>(&M::Stub::ResolvePlacement);
    if (call.method == "RelocateMatch") return call.unary<M>(&M::Stub::RelocateMatch);
    if (call.method == "RetireMatch") return call.unary<M>(&M::Stub::RetireMatch);
    if (call.method == "ApplyCommand") return call.unary<api::SimulationService>(&api::SimulationService::Stub::ApplyCommand);
    PyErr_SetString(PyExc_ValueError, "unknown unary method");
    return nullptr;
}

struct Stream {
    grpc::ClientContext context;
    virtual PyObject* next() = 0;
    virtual ~Stream() = default;
};

template<class Response>
struct Reader : Stream {
    std::unique_ptr<grpc::ClientReader<Response>> reader;
    bool ended = false;
    bool reading = false; // Accessed only under the GIL.
    ~Reader() override {
        if (reader && !ended) {
            context.TryCancel();
            WithoutGil release;
            reader->Finish();
        }
    }
    PyObject* next() override {
        if (ended) Py_RETURN_NONE;
        if (reading) {
            PyErr_SetString(PyExc_RuntimeError, "a stream supports one concurrent reader");
            return nullptr;
        }
        reading = true;
        Response response;
        grpc::Status status;
        bool received;
        {
            WithoutGil release;
            received = reader->Read(&response);
            if (!received) status = reader->Finish();
        }
        reading = false;
        if (received) return encode(response);
        ended = true;
        if (!status.ok()) return status_error(status);
        Py_RETURN_NONE;
    }
};

template<class Service, class Request, class Response>
PyObject* start_stream(const Call& call, std::unique_ptr<grpc::ClientReader<Response>>
        (Service::Stub::*invoke)(grpc::ClientContext*, const Request&)) {
    Request request;
    if (!parse(call.body, &request)) return nullptr;
    auto stream = std::make_unique<Reader<Response>>();
    call.prepare(stream->context);
    auto stub = Service::NewStub(call.channel);
    {
        WithoutGil release;
        stream->reader = (stub.get()->*invoke)(&stream->context, request);
    }
    return capsule<Stream, stream_key>(std::move(stream));
}

PyObject* stream(PyObject*, PyObject* args) {
    Call call;
    if (!call.read(args)) return nullptr;
    using S = api::SimulationService;
    using R = api::ReplicationService;
    if (call.method == "WatchBallpark") return start_stream<S>(call, &S::Stub::WatchBallpark);
    if (call.method == "WatchView") return start_stream<R>(call, &R::Stub::WatchView);
    PyErr_SetString(PyExc_ValueError, "unknown streaming method");
    return nullptr;
}

PyObject* next(PyObject*, PyObject* handle) {
    auto reader = static_cast<Stream*>(PyCapsule_GetPointer(handle, stream_key));
    return reader ? reader->next() : nullptr;
}

PyMethodDef methods[] = {
    {"configure", guarded<configure>, METH_VARARGS, "Set the Carbon process identity."},
    {"identity", guarded<identity>, METH_NOARGS, "Read the Carbon identity and token generation."},
    {"channel", guarded<open_channel>, METH_VARARGS, "Create a native gRPC channel."},
    {"unary", guarded<unary>, METH_VARARGS, "Invoke a Destiny unary RPC with Carbon metadata."},
    {"stream", guarded<stream>, METH_VARARGS, "Open a native Destiny server stream."},
    {"next_message", guarded<next>, METH_O, "Receive the next ProtoJSON stream message."},
    {nullptr, nullptr, 0, nullptr}
};
PyModuleDef module = {PyModuleDef_HEAD_INIT, "_destiny_carbon", nullptr, -1, methods};
} // namespace

PyMODINIT_FUNC PyInit__destiny_carbon() {
    PyObject* m = PyModule_Create(&module);
    if (!m) return nullptr;
    rpc_error = PyErr_NewException("destiny_carbon.NativeRpcError", PyExc_RuntimeError, nullptr);
    if (!rpc_error || PyModule_AddObject(m, "RpcError", rpc_error) < 0) {
        Py_XDECREF(rpc_error);
        Py_DECREF(m);
        return nullptr;
    }
    return m;
}
