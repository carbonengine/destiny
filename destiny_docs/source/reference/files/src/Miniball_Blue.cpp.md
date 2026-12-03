# src/Miniball\_Blue.cpp

Source SHA-256: `6b7b495b1197e6152b01ad55188f97a199a213e4c86426f24fef9706534251fd`

[Catalog](../../index.md)

<a id="s-94d34064891aa9e541dbc304"></a>

## "StdAfx.h"

**include** · `s-94d34064891aa9e541dbc304`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Miniball_Blue.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2012 CCP ehf.
```

<a id="s-d9c23182f3dec4d5fd060d96"></a>

## "MiniBall.h"

**include** · `s-d9c23182f3dec4d5fd060d96`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Miniball_Blue.cpp#L4">Original source, line 4</a>

```cpp
#include "MiniBall.h"
```

<a id="s-8a99eefe4fa39ec8a6c4201c"></a>

## MiniBall::ExposeToBlue

**method** · `s-8a99eefe4fa39ec8a6c4201c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Miniball_Blue.cpp#L6">Original source, line 6</a>

```cpp
const Be::ClassInfo* MiniBall::ExposeToBlue()
```

```json
{
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "Be::ClassInfo"
}
```

<a id="s-27aa0ea030eeb3df7b26c561"></a>

## EXPOSURE\_BEGIN

**macro\_use** · `s-27aa0ea030eeb3df7b26c561`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Miniball_Blue.cpp#L9">Original source, line 9</a>

Enclosing declaration: [MiniBall::ExposeToBlue](Miniball_Blue.cpp.md#s-8a99eefe4fa39ec8a6c4201c)

```cpp
EXPOSURE_BEGIN(MiniBall, "")
```

```json
{
  "arguments": [
    "MiniBall",
    "\"\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-369c00dba314110d5956e2e4"></a>

## MAP\_INTERFACE

**macro\_use** · `s-369c00dba314110d5956e2e4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Miniball_Blue.cpp#L10">Original source, line 10</a>

Enclosing declaration: [MiniBall::ExposeToBlue](Miniball_Blue.cpp.md#s-8a99eefe4fa39ec8a6c4201c)

```cpp
MAP_INTERFACE(IRoot)
```

```json
{
  "arguments": [
    "IRoot"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4ebb1378fd306f1d8b07407e"></a>

## MAP\_INTERFACE

**macro\_use** · `s-4ebb1378fd306f1d8b07407e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Miniball_Blue.cpp#L11">Original source, line 11</a>

Enclosing declaration: [MiniBall::ExposeToBlue](Miniball_Blue.cpp.md#s-8a99eefe4fa39ec8a6c4201c)

```cpp
MAP_INTERFACE(MiniBall)
```

```json
{
  "arguments": [
    "MiniBall"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-01d3b1c67f1207d9107848b0"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-01d3b1c67f1207d9107848b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Miniball_Blue.cpp#L15">Original source, line 15</a>

Enclosing declaration: [MiniBall::ExposeToBlue](Miniball_Blue.cpp.md#s-8a99eefe4fa39ec8a6c4201c)

```cpp
MAP_ATTRIBUTE
		(
			"id",
			mId,
			"ID of object",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"id\"",
    "mId",
    "\"ID of object\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b8f6c9824f8572aafcc156ed"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-b8f6c9824f8572aafcc156ed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Miniball_Blue.cpp#L25">Original source, line 25</a>

Enclosing declaration: [MiniBall::ExposeToBlue](Miniball_Blue.cpp.md#s-8a99eefe4fa39ec8a6c4201c)

```cpp
MAP_ATTRIBUTE
		(
			"radius",
			mRadius,
			"Radius of ball (m)",
			Be::READWRITE | Be::NOTIFY| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"radius\"",
    "mRadius",
    "\"Radius of ball (m)\"",
    "Be::READWRITE | Be::NOTIFY| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6e2d9e20e7f042278b16a0e3"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-6e2d9e20e7f042278b16a0e3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Miniball_Blue.cpp#L35">Original source, line 35</a>

Enclosing declaration: [MiniBall::ExposeToBlue](Miniball_Blue.cpp.md#s-8a99eefe4fa39ec8a6c4201c)

```cpp
MAP_ATTRIBUTE
		(
			"x",
			mPos.x,
			"x position of ball (m)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"x\"",
    "mPos.x",
    "\"x position of ball (m)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-787cfeb57501e8e50ec2f4d3"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-787cfeb57501e8e50ec2f4d3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Miniball_Blue.cpp#L45">Original source, line 45</a>

Enclosing declaration: [MiniBall::ExposeToBlue](Miniball_Blue.cpp.md#s-8a99eefe4fa39ec8a6c4201c)

```cpp
MAP_ATTRIBUTE
		(
			"y",
			mPos.y,
			"y position of ball (m)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"y\"",
    "mPos.y",
    "\"y position of ball (m)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b7de21caa208f2bad1c875ac"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-b7de21caa208f2bad1c875ac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Miniball_Blue.cpp#L55">Original source, line 55</a>

Enclosing declaration: [MiniBall::ExposeToBlue](Miniball_Blue.cpp.md#s-8a99eefe4fa39ec8a6c4201c)

```cpp
MAP_ATTRIBUTE
		(
			"z",
			mPos.z,
			"z position of ball (m)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"z\"",
    "mPos.z",
    "\"z position of ball (m)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4fbed3ce6e47f6d2fc403f0d"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-4fbed3ce6e47f6d2fc403f0d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Miniball_Blue.cpp#L65">Original source, line 65</a>

Enclosing declaration: [MiniBall::ExposeToBlue](Miniball_Blue.cpp.md#s-8a99eefe4fa39ec8a6c4201c)

```cpp
MAP_METHOD_AS_METHOD
		(
			"__init__",
			Py__init__,
			"Constructor arguments"
		)
```

```json
{
  "arguments": [
    "\"__init__\"",
    "Py__init__",
    "\"Constructor arguments\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-9172a2f758dbca605a99eea0"></a>

## EXPOSURE\_END

**macro\_use** · `s-9172a2f758dbca605a99eea0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Miniball_Blue.cpp#L71">Original source, line 71</a>

Enclosing declaration: [MiniBall::ExposeToBlue](Miniball_Blue.cpp.md#s-8a99eefe4fa39ec8a6c4201c)

```cpp
EXPOSURE_END()
```

```json
{
  "arguments": [
    ""
  ],
  "resolution": "recognized_source_form"
}
```
