# src/MiniCapsule\_Blue.cpp

Source SHA-256: `9c2161372d4839767a5e17ae7fb239666d6989577bcb4b503897ee2327d6db7c`

[Catalog](../../index.md)

<a id="s-a128411d2a66df53ef53719e"></a>

## "StdAfx.h"

**include** · `s-a128411d2a66df53ef53719e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-e6fe9ab69b1e680344e0526b"></a>

## "MiniCapsule.h"

**include** · `s-e6fe9ab69b1e680344e0526b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L4">Original source, line 4</a>

```cpp
#include "MiniCapsule.h"
```

<a id="s-e3dd9dba73f4a21355cf4a95"></a>

## MiniCapsule::ExposeToBlue

**method** · `s-e3dd9dba73f4a21355cf4a95`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L6">Original source, line 6</a>

```cpp
const Be::ClassInfo* MiniCapsule::ExposeToBlue()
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

<a id="s-17b29d75bbd5d84368abd431"></a>

## EXPOSURE\_BEGIN

**macro\_use** · `s-17b29d75bbd5d84368abd431`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L9">Original source, line 9</a>

Enclosing declaration: [MiniCapsule::ExposeToBlue](MiniCapsule_Blue.cpp.md#s-e3dd9dba73f4a21355cf4a95)

```cpp
EXPOSURE_BEGIN(MiniCapsule, "")
```

```json
{
  "arguments": [
    "MiniCapsule",
    "\"\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4aff6cc32816ce95295b5672"></a>

## MAP\_INTERFACE

**macro\_use** · `s-4aff6cc32816ce95295b5672`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L10">Original source, line 10</a>

Enclosing declaration: [MiniCapsule::ExposeToBlue](MiniCapsule_Blue.cpp.md#s-e3dd9dba73f4a21355cf4a95)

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

<a id="s-5b8acf30727b49a09a88bc8c"></a>

## MAP\_INTERFACE

**macro\_use** · `s-5b8acf30727b49a09a88bc8c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L11">Original source, line 11</a>

Enclosing declaration: [MiniCapsule::ExposeToBlue](MiniCapsule_Blue.cpp.md#s-e3dd9dba73f4a21355cf4a95)

```cpp
MAP_INTERFACE(MiniCapsule)
```

```json
{
  "arguments": [
    "MiniCapsule"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7f05ee1d342cc6beb5cab3b4"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-7f05ee1d342cc6beb5cab3b4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L15">Original source, line 15</a>

Enclosing declaration: [MiniCapsule::ExposeToBlue](MiniCapsule_Blue.cpp.md#s-e3dd9dba73f4a21355cf4a95)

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

<a id="s-965da1f3790bb44eb56dea46"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-965da1f3790bb44eb56dea46`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L25">Original source, line 25</a>

Enclosing declaration: [MiniCapsule::ExposeToBlue](MiniCapsule_Blue.cpp.md#s-e3dd9dba73f4a21355cf4a95)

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

<a id="s-d613870843e4e30eaa9a0331"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-d613870843e4e30eaa9a0331`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L35">Original source, line 35</a>

Enclosing declaration: [MiniCapsule::ExposeToBlue](MiniCapsule_Blue.cpp.md#s-e3dd9dba73f4a21355cf4a95)

```cpp
MAP_ATTRIBUTE
		(
		"ax",
		mHemisphereA.x,
		"x position of capsule hemisphere A",
		Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"ax\"",
    "mHemisphereA.x",
    "\"x position of capsule hemisphere A\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a4005e3d287e061e04e11043"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-a4005e3d287e061e04e11043`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L45">Original source, line 45</a>

Enclosing declaration: [MiniCapsule::ExposeToBlue](MiniCapsule_Blue.cpp.md#s-e3dd9dba73f4a21355cf4a95)

```cpp
MAP_ATTRIBUTE
		(
		"ay",
		mHemisphereA.y,
		"y position of capsule hemisphere A",
		Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"ay\"",
    "mHemisphereA.y",
    "\"y position of capsule hemisphere A\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e46b1a76edf1fd9c221b3372"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-e46b1a76edf1fd9c221b3372`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L55">Original source, line 55</a>

Enclosing declaration: [MiniCapsule::ExposeToBlue](MiniCapsule_Blue.cpp.md#s-e3dd9dba73f4a21355cf4a95)

```cpp
MAP_ATTRIBUTE
		(
		"az",
		mHemisphereA.z,
		"z position of capsule hemisphere A",
		Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"az\"",
    "mHemisphereA.z",
    "\"z position of capsule hemisphere A\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-ac2300d690f8fac6a61091bb"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-ac2300d690f8fac6a61091bb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L65">Original source, line 65</a>

Enclosing declaration: [MiniCapsule::ExposeToBlue](MiniCapsule_Blue.cpp.md#s-e3dd9dba73f4a21355cf4a95)

```cpp
MAP_ATTRIBUTE
		(
		"bx",
		mHemisphereB.x,
		"x position of capsule hemisphere B",
		Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"bx\"",
    "mHemisphereB.x",
    "\"x position of capsule hemisphere B\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3e6df70e8b7239cbd18ba0b3"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-3e6df70e8b7239cbd18ba0b3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L75">Original source, line 75</a>

Enclosing declaration: [MiniCapsule::ExposeToBlue](MiniCapsule_Blue.cpp.md#s-e3dd9dba73f4a21355cf4a95)

```cpp
MAP_ATTRIBUTE
		(
		"by",
		mHemisphereB.y,
		"y position of capsule hemisphere B",
		Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"by\"",
    "mHemisphereB.y",
    "\"y position of capsule hemisphere B\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6c9a98b90d97dbf80b2ecc8f"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-6c9a98b90d97dbf80b2ecc8f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L85">Original source, line 85</a>

Enclosing declaration: [MiniCapsule::ExposeToBlue](MiniCapsule_Blue.cpp.md#s-e3dd9dba73f4a21355cf4a95)

```cpp
MAP_ATTRIBUTE
		(
		"bz",
		mHemisphereB.z,
		"z position of capsule hemisphere B (m)",
		Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"bz\"",
    "mHemisphereB.z",
    "\"z position of capsule hemisphere B (m)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-1fedbd01a5473b826694a90b"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-1fedbd01a5473b826694a90b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L95">Original source, line 95</a>

Enclosing declaration: [MiniCapsule::ExposeToBlue](MiniCapsule_Blue.cpp.md#s-e3dd9dba73f4a21355cf4a95)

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

<a id="s-4ba035a00ad9dbb75924ddcd"></a>

## EXPOSURE\_END

**macro\_use** · `s-4ba035a00ad9dbb75924ddcd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule_Blue.cpp#L101">Original source, line 101</a>

Enclosing declaration: [MiniCapsule::ExposeToBlue](MiniCapsule_Blue.cpp.md#s-e3dd9dba73f4a21355cf4a95)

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
