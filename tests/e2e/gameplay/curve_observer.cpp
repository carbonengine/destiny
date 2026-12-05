// Public Carbon curve consumer. The engine provides both interpolated values.
#include <CcpMath.h>
#define BLUE_OVERRIDE_VECTOR_TYPES 1
#include <BlueExposure.h>
#include <Blue.h>
#include <ITriFunction.h>
#include <Python.h>

const char* g_moduleName = "gameplay_curve_observer";
BLUE_DEFINE_INTERFACE( ITriVectorFunction );
BLUE_DEFINE_INTERFACE( ITriQuaternionFunction );

extern "C" PyObject* destiny_e2e_sample(PyObject* clientBall, long long timestamp)
{
    BluePtr<ITriVectorFunction> positionCurve(clientBall);
    BluePtr<ITriQuaternionFunction> rotationCurve(clientBall);
    if (!positionCurve || !rotationCurve)
    {
        PyErr_SetString(PyExc_TypeError, "ball must expose both client curve interfaces");
        return nullptr;
    }
    Vector3 position;
    Quaternion rotation;
    const auto time = static_cast<Be::Time>(timestamp);
    positionCurve->GetValueAt(&position, time);
    rotationCurve->GetValueAt(&rotation, time);
    return Py_BuildValue("((fff)(ffff))", position.x, position.y, position.z,
                         rotation.x, rotation.y, rotation.z, rotation.w);
}
