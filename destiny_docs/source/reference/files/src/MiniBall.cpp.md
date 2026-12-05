# src/MiniBall.cpp

Source SHA-256: `c8f961b90b1e96c2129e714727a77caf1f7056e221f44d16cbb66d07e3a4ed17`

[Catalog](../../index.md)

<a id="s-1bc0029c8c6e0ba46c3325c1"></a>

## "StdAfx.h"

**include** · `s-1bc0029c8c6e0ba46c3325c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBall.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2014 CCP ehf.
```

<a id="s-fa10a7d315c6feebc1c4b367"></a>

## "MiniBall.h"

**include** · `s-fa10a7d315c6feebc1c4b367`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBall.cpp#L4">Original source, line 4</a>

```cpp
#include "MiniBall.h"
```

<a id="s-1c8856b69cc10b6033de0ddb"></a>

## MiniBall::MiniBall

**constructor** · `s-1c8856b69cc10b6033de0ddb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBall.cpp#L13">Original source, line 13</a>

```cpp
MiniBall::MiniBall(IRoot* lockobj) :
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

<a id="s-97869a49e0c659367b087173"></a>

## lockobj

**parameter** · `s-97869a49e0c659367b087173`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBall.cpp#L13">Original source, line 13</a>

Enclosing declaration: [MiniBall::MiniBall](MiniBall.cpp.md#s-1c8856b69cc10b6033de0ddb)

```cpp
IRoot* lockobj
```

```json
{
  "type": "IRoot"
}
```

<a id="s-ab50ab31ff823a8371e135b4"></a>

## MiniBall::~MiniBall

**destructor** · `s-ab50ab31ff823a8371e135b4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBall.cpp#L23">Original source, line 23</a>

```cpp
MiniBall::~MiniBall()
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

<a id="s-02ae3808f7f136ac05e5f299"></a>

## MiniBall::Py\_\_init\_\_

**method** · `s-02ae3808f7f136ac05e5f299`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBall.cpp#L34">Original source, line 34</a>

```cpp
PyObject* MiniBall::Py__init__(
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

<a id="s-37a2373edd218f92b15a3cab"></a>

## args

**parameter** · `s-37a2373edd218f92b15a3cab`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBall.cpp#L35">Original source, line 35</a>

Enclosing declaration: [MiniBall::Py\_\_init\_\_](MiniBall.cpp.md#s-02ae3808f7f136ac05e5f299)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-0d33a209b7d0cb133eae8d80"></a>

## Py\_INCREF

**macro\_use** · `s-0d33a209b7d0cb133eae8d80`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBall.cpp#L41">Original source, line 41</a>

Enclosing declaration: [MiniBall::Py\_\_init\_\_](MiniBall.cpp.md#s-02ae3808f7f136ac05e5f299)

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

<a id="s-0f8a180c36aef485a22e0219"></a>

## Py\_None

**macro\_use** · `s-0f8a180c36aef485a22e0219`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBall.cpp#L41">Original source, line 41</a>

Enclosing declaration: [Py\_INCREF](MiniBall.cpp.md#s-0d33a209b7d0cb133eae8d80)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-73073a8233db5b9092d6bb3a"></a>

## Py\_None

**macro\_use** · `s-73073a8233db5b9092d6bb3a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBall.cpp#L42">Original source, line 42</a>

Enclosing declaration: [MiniBall::Py\_\_init\_\_](MiniBall.cpp.md#s-02ae3808f7f136ac05e5f299)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```
