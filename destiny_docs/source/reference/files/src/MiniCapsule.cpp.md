# src/MiniCapsule.cpp

Source SHA-256: `6fa84bb53f117d1db10e4457ad0e21a3fef7ebce3200d28c4d079372c1a001cb`

[Catalog](../../index.md)

<a id="s-8482e134ad09e0286b5f09f1"></a>

## "StdAfx.h"

**include** · `s-8482e134ad09e0286b5f09f1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2014 CCP ehf.
```

<a id="s-c8c3b255e9fdc6774888448a"></a>

## "MiniCapsule.h"

**include** · `s-c8c3b255e9fdc6774888448a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.cpp#L4">Original source, line 4</a>

```cpp
#include "MiniCapsule.h"
```

<a id="s-777f9fcc82476cdfc88db007"></a>

## MiniCapsule::MiniCapsule

**constructor** · `s-777f9fcc82476cdfc88db007`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.cpp#L13">Original source, line 13</a>

```cpp
MiniCapsule::MiniCapsule(IRoot* lockobj) :
mRadius(0.0f),
	mId(0)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "lockobj",
      "spelling": "IRoot* lockobj",
      "type": "IRoot*"
    }
  ],
  "role": "definition"
}
```

```text
//////////////////////////////////////////////////////////////////////
```

```text
//
```

```text
// Public member functions
```

```text
//
```

```text
//////////////////////////////////////////////////////////////////////
```

<a id="s-8190b95b1128e4627a464472"></a>

## lockobj

**parameter** · `s-8190b95b1128e4627a464472`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.cpp#L13">Original source, line 13</a>

Enclosing declaration: [MiniCapsule::MiniCapsule](MiniCapsule.cpp.md#s-777f9fcc82476cdfc88db007)

```cpp
IRoot* lockobj
```

```json
{
  "type": "IRoot"
}
```

<a id="s-570d7337f297125f159396c8"></a>

## MiniCapsule::~MiniCapsule

**destructor** · `s-570d7337f297125f159396c8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.cpp#L23">Original source, line 23</a>

```cpp
MiniCapsule::~MiniCapsule()
```

```json
{
  "role": "definition"
}
```

```text
//--------------------------------------------------------------------
```

```text
// Destructor
```

```text
//--------------------------------------------------------------------
```

<a id="s-f2d12466aaaae4f30dff6ef3"></a>

## MiniCapsule::Py\_\_init\_\_

**method** · `s-f2d12466aaaae4f30dff6ef3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.cpp#L34">Original source, line 34</a>

```cpp
PyObject* MiniCapsule::Py__init__(
	PyObject* args
	)
```

```json
{
  "parameters": [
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

```text
//////////////////////////////////////////////////////////////////////
```

```text
//
```

```text
// Python thunkers
```

```text
//
```

```text
//////////////////////////////////////////////////////////////////////
```

<a id="s-c2e27349220411ef36770f4a"></a>

## args

**parameter** · `s-c2e27349220411ef36770f4a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.cpp#L35">Original source, line 35</a>

Enclosing declaration: [MiniCapsule::Py\_\_init\_\_](MiniCapsule.cpp.md#s-f2d12466aaaae4f30dff6ef3)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-693d05cbdcb6318b287e67d0"></a>

## Py\_INCREF

**macro\_use** · `s-693d05cbdcb6318b287e67d0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.cpp#L44">Original source, line 44</a>

Enclosing declaration: [MiniCapsule::Py\_\_init\_\_](MiniCapsule.cpp.md#s-f2d12466aaaae4f30dff6ef3)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-b7ff3ce037980d8db3f0a68f"></a>

## Py\_None

**macro\_use** · `s-b7ff3ce037980d8db3f0a68f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.cpp#L44">Original source, line 44</a>

Enclosing declaration: [Py\_INCREF](MiniCapsule.cpp.md#s-693d05cbdcb6318b287e67d0)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-d1efc72e080fcd3ba9108556"></a>

## Py\_None

**macro\_use** · `s-d1efc72e080fcd3ba9108556`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.cpp#L45">Original source, line 45</a>

Enclosing declaration: [MiniCapsule::Py\_\_init\_\_](MiniCapsule.cpp.md#s-f2d12466aaaae4f30dff6ef3)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```
