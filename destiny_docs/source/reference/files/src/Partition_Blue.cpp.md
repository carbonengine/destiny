# src/Partition\_Blue.cpp

Source SHA-256: `54cea2bb98ba95d4fa2ccdd516e081ba2feded233b0f3b58d14daeb7bf01c8c1`

[Catalog](../../index.md)

<a id="s-1805c4ca38673ac3b16e1a11"></a>

## "StdAfx.h"

**include** · `s-1805c4ca38673ac3b16e1a11`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition_Blue.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2023 CCP ehf.
```

<a id="s-277513165997367a49c23637"></a>

## "Partition.h"

**include** · `s-277513165997367a49c23637`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition_Blue.cpp#L4">Original source, line 4</a>

```cpp
#include "Partition.h"
```

<a id="s-871b7e15571bb4716b8cced1"></a>

## "Vector3d.h"

**include** · `s-871b7e15571bb4716b8cced1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition_Blue.cpp#L5">Original source, line 5</a>

```cpp
#include "Vector3d.h"
```

<a id="s-ec4ef3f68f3c46b4c6db6ca3"></a>

## PyGetBoxCenter

**function** · `s-ec4ef3f68f3c46b4c6db6ca3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition_Blue.cpp#L7">Original source, line 7</a>

```cpp
PyObject* PyGetBoxCenter(
	PyObject* module,
	PyObject* args )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "module",
      "spelling": "PyObject* module",
      "type": "PyObject*"
    },
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-bd1ca0e8178ee34d56354da4"></a>

## module

**parameter** · `s-bd1ca0e8178ee34d56354da4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition_Blue.cpp#L8">Original source, line 8</a>

Enclosing declaration: [PyGetBoxCenter](Partition_Blue.cpp.md#s-ec4ef3f68f3c46b4c6db6ca3)

```cpp
PyObject* module
```

```json
{
  "type": "PyObject"
}
```

<a id="s-e929fd8be3f9f74be6859712"></a>

## args

**parameter** · `s-e929fd8be3f9f74be6859712`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition_Blue.cpp#L9">Original source, line 9</a>

Enclosing declaration: [PyGetBoxCenter](Partition_Blue.cpp.md#s-ec4ef3f68f3c46b4c6db6ca3)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-64b4596be0226ebc52b12bfd"></a>

## pos

**local** · `s-64b4596be0226ebc52b12bfd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition_Blue.cpp#L11">Original source, line 11</a>

Enclosing declaration: [PyGetBoxCenter](Partition_Blue.cpp.md#s-ec4ef3f68f3c46b4c6db6ca3)

```cpp
Vector3d pos;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-b2c458072ecf1d7a11d4f41a"></a>

## level

**local** · `s-b2c458072ecf1d7a11d4f41a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition_Blue.cpp#L12">Original source, line 12</a>

Enclosing declaration: [PyGetBoxCenter](Partition_Blue.cpp.md#s-ec4ef3f68f3c46b4c6db6ca3)

```cpp
int level;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-34f7d537db62f6e95dba7482"></a>

## partition

**local** · `s-34f7d537db62f6e95dba7482`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition_Blue.cpp#L17">Original source, line 17</a>

Enclosing declaration: [PyGetBoxCenter](Partition_Blue.cpp.md#s-ec4ef3f68f3c46b4c6db6ca3)

```cpp
Partition partition;
```

```json
{
  "role": "declaration",
  "type": "Partition"
}
```

<a id="s-2f631a070e62cb96d1b5b527"></a>

## ret

**local** · `s-2f631a070e62cb96d1b5b527`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition_Blue.cpp#L26">Original source, line 26</a>

Enclosing declaration: [PyGetBoxCenter](Partition_Blue.cpp.md#s-ec4ef3f68f3c46b4c6db6ca3)

```cpp
PyObject* ret = PyTuple_New( 3 );
```

```json
{
  "initializer": "PyTuple_New( 3 )",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-66b4d4da134a689a96bc0e98"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-66b4d4da134a689a96bc0e98`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition_Blue.cpp#L27">Original source, line 27</a>

Enclosing declaration: [PyGetBoxCenter](Partition_Blue.cpp.md#s-ec4ef3f68f3c46b4c6db6ca3)

```cpp
PyTuple_SET_ITEM( ret, 0, PyFloat_FromDouble( pos.x ) )
```

```json
{
  "arguments": [
    "ret",
    "0",
    "PyFloat_FromDouble( pos.x )"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-2a4a0830ef06e3a0af95712b"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-2a4a0830ef06e3a0af95712b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition_Blue.cpp#L28">Original source, line 28</a>

Enclosing declaration: [PyGetBoxCenter](Partition_Blue.cpp.md#s-ec4ef3f68f3c46b4c6db6ca3)

```cpp
PyTuple_SET_ITEM( ret, 1, PyFloat_FromDouble( pos.y ) )
```

```json
{
  "arguments": [
    "ret",
    "1",
    "PyFloat_FromDouble( pos.y )"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-1d0bbbb1708fc5331f3d8c56"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-1d0bbbb1708fc5331f3d8c56`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition_Blue.cpp#L29">Original source, line 29</a>

Enclosing declaration: [PyGetBoxCenter](Partition_Blue.cpp.md#s-ec4ef3f68f3c46b4c6db6ca3)

```cpp
PyTuple_SET_ITEM( ret, 2, PyFloat_FromDouble( pos.z ) )
```

```json
{
  "arguments": [
    "ret",
    "2",
    "PyFloat_FromDouble( pos.z )"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-5d5dbacef81981541702949d"></a>

## MAP\_FUNCTION

**macro\_use** · `s-5d5dbacef81981541702949d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition_Blue.cpp#L34">Original source, line 34</a>

```cpp
MAP_FUNCTION( "GetBoxCenter", PyGetBoxCenter, "Gives you back a partition centered coordinate" )
```

```json
{
  "arguments": [
    "\"GetBoxCenter\"",
    "PyGetBoxCenter",
    "\"Gives you back a partition centered coordinate\""
  ],
  "resolution": "recognized_source_form"
}
```
