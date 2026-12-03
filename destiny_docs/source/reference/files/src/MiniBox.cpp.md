# src/MiniBox.cpp

Source SHA-256: `52cb5e758e85c03c2db67dfc4122fa262f6eb7087b10260618c18a96704f9968`

[Catalog](../../index.md)

<a id="s-6308715e1ddc3f22c8add6d3"></a>

## "StdAfx.h"

**include** · `s-6308715e1ddc3f22c8add6d3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2014 CCP ehf.
```

<a id="s-0879b49edc597b5254d31997"></a>

## "MiniBox.h"

**include** · `s-0879b49edc597b5254d31997`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox.cpp#L4">Original source, line 4</a>

```cpp
#include "MiniBox.h"
```

<a id="s-eb8c5dc10191f432dc2883bd"></a>

## MiniBox::MiniBox

**constructor** · `s-eb8c5dc10191f432dc2883bd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox.cpp#L13">Original source, line 13</a>

```cpp
MiniBox::MiniBox(IRoot* lockobj) :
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

<a id="s-a4399e47c2d852b319ea7ae5"></a>

## lockobj

**parameter** · `s-a4399e47c2d852b319ea7ae5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox.cpp#L13">Original source, line 13</a>

Enclosing declaration: [MiniBox::MiniBox](MiniBox.cpp.md#s-eb8c5dc10191f432dc2883bd)

```cpp
IRoot* lockobj
```

```json
{
  "type": "IRoot"
}
```

<a id="s-6f080c9e2d965905b6fa63f0"></a>

## MiniBox::~MiniBox

**destructor** · `s-6f080c9e2d965905b6fa63f0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox.cpp#L22">Original source, line 22</a>

```cpp
MiniBox::~MiniBox()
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

<a id="s-b40686d3b41b799002c413e3"></a>

## MiniBox::Py\_\_init\_\_

**method** · `s-b40686d3b41b799002c413e3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox.cpp#L33">Original source, line 33</a>

```cpp
PyObject* MiniBox::Py__init__(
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

<a id="s-45f6988a1c4dcc163501b968"></a>

## args

**parameter** · `s-45f6988a1c4dcc163501b968`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox.cpp#L34">Original source, line 34</a>

Enclosing declaration: [MiniBox::Py\_\_init\_\_](MiniBox.cpp.md#s-b40686d3b41b799002c413e3)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-1e5598a3d370165d48ae950d"></a>

## Py\_INCREF

**macro\_use** · `s-1e5598a3d370165d48ae950d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox.cpp#L44">Original source, line 44</a>

Enclosing declaration: [MiniBox::Py\_\_init\_\_](MiniBox.cpp.md#s-b40686d3b41b799002c413e3)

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

<a id="s-1f15b6def2abf5ac66f9fcf9"></a>

## Py\_None

**macro\_use** · `s-1f15b6def2abf5ac66f9fcf9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox.cpp#L44">Original source, line 44</a>

Enclosing declaration: [Py\_INCREF](MiniBox.cpp.md#s-1e5598a3d370165d48ae950d)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-53d3b84d7d03d42590c776c3"></a>

## Py\_None

**macro\_use** · `s-53d3b84d7d03d42590c776c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox.cpp#L45">Original source, line 45</a>

Enclosing declaration: [MiniBox::Py\_\_init\_\_](MiniBox.cpp.md#s-b40686d3b41b799002c413e3)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```
