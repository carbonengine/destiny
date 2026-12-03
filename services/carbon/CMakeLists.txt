cmake_minimum_required(VERSION 3.22)
project(destiny_carbon LANGUAGES CXX)
if(POLICY CMP0135)
    cmake_policy(SET CMP0135 NEW)
endif()
include(FetchContent)
find_package(Python3 REQUIRED COMPONENTS Development.Module)
find_package(PkgConfig REQUIRED)
pkg_check_modules(GRPC REQUIRED IMPORTED_TARGET grpc++ protobuf)
find_program(PROTOC protoc REQUIRED)
find_program(GRPC_CPP_PLUGIN grpc_cpp_plugin REQUIRED)

# Build the same Carbon identity implementation used by its client. The
# standalone Blue wheel/module needs only this component of the upstream SDK.
FetchContent_Declare(carbon_grpc
    URL https://codeload.github.com/QuasarRay/carbon-grpc/tar.gz/9d9c3914e0aba0b6207540e4ae8a740512817dfe
    URL_HASH SHA256=402ee3c002eede6ece7b69290b64653b37b3add7a067c6004f272a61796f8fb2
    SOURCE_SUBDIR destiny-unused-subdirectory)
FetchContent_MakeAvailable(carbon_grpc)

set(schema_root "${CMAKE_CURRENT_SOURCE_DIR}/../../proto")
set(generated "${CMAKE_CURRENT_BINARY_DIR}/generated")
file(MAKE_DIRECTORY "${generated}")
set(inputs)
set(outputs)
foreach(name IN ITEMS ballpark matchmaking simulation replication)
    set(prefix "carbon/destiny/v1/${name}")
    list(APPEND inputs "${schema_root}/${prefix}.proto")
    foreach(ext IN ITEMS pb.cc pb.h grpc.pb.cc grpc.pb.h)
        list(APPEND outputs "${generated}/${prefix}.${ext}")
    endforeach()
endforeach()
add_custom_command(OUTPUT ${outputs}
    COMMAND "${PROTOC}" "-I${schema_root}" "--cpp_out=${generated}"
        "--grpc_out=${generated}" "--plugin=protoc-gen-grpc=${GRPC_CPP_PLUGIN}" ${inputs}
    DEPENDS ${inputs} VERBATIM)

Python3_add_library(_destiny_carbon MODULE bridge.cpp
    "${carbon_grpc_SOURCE_DIR}/src/client/metadata.cpp" ${outputs})
target_compile_features(_destiny_carbon PRIVATE cxx_std_17)
target_compile_definitions(_destiny_carbon PRIVATE Py_LIMITED_API=0x03080000)
target_include_directories(_destiny_carbon PRIVATE "${generated}" "${carbon_grpc_SOURCE_DIR}/include")
target_link_libraries(_destiny_carbon PRIVATE PkgConfig::GRPC)
set_target_properties(_destiny_carbon PROPERTIES CXX_VISIBILITY_PRESET hidden VISIBILITY_INLINES_HIDDEN YES)
install(TARGETS _destiny_carbon LIBRARY DESTINATION destiny_carbon RUNTIME DESTINATION destiny_carbon)
install(FILES __init__.py DESTINATION destiny_carbon)
install(FILES "${carbon_grpc_SOURCE_DIR}/LICENSE.md" DESTINATION destiny_carbon RENAME carbon-grpc-LICENSE.md)
