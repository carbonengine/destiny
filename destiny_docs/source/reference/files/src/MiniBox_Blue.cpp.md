# src/MiniBox\_Blue.cpp

Source SHA-256: `e95856942d0a01b145e638ce6a0b95de455a504e1d9ff601f46a48c0665890e2`

[Catalog](../../index.md)

<a id="s-c81795428ced1e4122eb39a2"></a>

## "StdAfx.h"

**include** · `s-c81795428ced1e4122eb39a2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-81e7ce1380a9c8b155e5d61c"></a>

## "MiniBox.h"

**include** · `s-81e7ce1380a9c8b155e5d61c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L4">Original source, line 4</a>

```cpp
#include "MiniBox.h"
```

<a id="s-e3e79c4f7dc63e41de3ed52d"></a>

## MiniBox::ExposeToBlue

**method** · `s-e3e79c4f7dc63e41de3ed52d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L6">Original source, line 6</a>

```cpp
const Be::ClassInfo* MiniBox::ExposeToBlue()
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

<a id="s-98d7453c55b9eef4203d1960"></a>

## EXPOSURE\_BEGIN

**macro\_use** · `s-98d7453c55b9eef4203d1960`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L9">Original source, line 9</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

```cpp
EXPOSURE_BEGIN(MiniBox, "")
```

```json
{
  "arguments": [
    "MiniBox",
    "\"\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4da9aa62015ca947a34afb01"></a>

## MAP\_INTERFACE

**macro\_use** · `s-4da9aa62015ca947a34afb01`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L10">Original source, line 10</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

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

<a id="s-067a35dfc13486db2d367d17"></a>

## MAP\_INTERFACE

**macro\_use** · `s-067a35dfc13486db2d367d17`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L11">Original source, line 11</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

```cpp
MAP_INTERFACE(MiniBox)
```

```json
{
  "arguments": [
    "MiniBox"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bd173b1777492f590ccbc976"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-bd173b1777492f590ccbc976`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L15">Original source, line 15</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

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

<a id="s-ade464d7e37cb3ac343d2d26"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-ade464d7e37cb3ac343d2d26`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L25">Original source, line 25</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

```cpp
MAP_ATTRIBUTE
		(
			"c0",
			mCorner.x,
			"The first element in the corner vector",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"c0\"",
    "mCorner.x",
    "\"The first element in the corner vector\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-aebda258825fc0c85f444ca3"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-aebda258825fc0c85f444ca3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L33">Original source, line 33</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

```cpp
MAP_ATTRIBUTE
		(
			"c1",
			mCorner.y,
			"The second element in the corner vector",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"c1\"",
    "mCorner.y",
    "\"The second element in the corner vector\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-01affe65c1cca30585a1b8bd"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-01affe65c1cca30585a1b8bd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L41">Original source, line 41</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

```cpp
MAP_ATTRIBUTE
		(
			"c2",
			mCorner.z,
			"The first element in the corner vector",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"c2\"",
    "mCorner.z",
    "\"The first element in the corner vector\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-d3ecadee13b049485711d9c6"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-d3ecadee13b049485711d9c6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L51">Original source, line 51</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

```cpp
MAP_ATTRIBUTE
		(
			"x0",
			mLocalX.x,
			"The first element in the local X axis vector",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"x0\"",
    "mLocalX.x",
    "\"The first element in the local X axis vector\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-80847ffedbd75ee1801ece73"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-80847ffedbd75ee1801ece73`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L59">Original source, line 59</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

```cpp
MAP_ATTRIBUTE
		(
			"x1",
			mLocalX.y,
			"The second element in the local X axis vector",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"x1\"",
    "mLocalX.y",
    "\"The second element in the local X axis vector\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-9f60f4d74a1d81e2692fdd83"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-9f60f4d74a1d81e2692fdd83`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L67">Original source, line 67</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

```cpp
MAP_ATTRIBUTE
		(
			"x2",
			mLocalX.z,
			"The third element in the local X axis vector",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"x2\"",
    "mLocalX.z",
    "\"The third element in the local X axis vector\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-2c2ee936a9371134ce7332ca"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-2c2ee936a9371134ce7332ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L77">Original source, line 77</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

```cpp
MAP_ATTRIBUTE
		(
			"y0",
			mLocalY.x,
			"The first element in the local Y axis vector",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"y0\"",
    "mLocalY.x",
    "\"The first element in the local Y axis vector\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a7261103244a0cb140a0423f"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-a7261103244a0cb140a0423f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L85">Original source, line 85</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

```cpp
MAP_ATTRIBUTE
		(
			"y1",
			mLocalY.y,
			"The second element in the local Y axis vector",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"y1\"",
    "mLocalY.y",
    "\"The second element in the local Y axis vector\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-78f98d7f7673f0bc72d4bf33"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-78f98d7f7673f0bc72d4bf33`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L93">Original source, line 93</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

```cpp
MAP_ATTRIBUTE
		(
			"y2",
			mLocalY.z,
			"The third element in the local Y axis vector",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"y2\"",
    "mLocalY.z",
    "\"The third element in the local Y axis vector\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-430ac63a2b6180123654c8c5"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-430ac63a2b6180123654c8c5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L103">Original source, line 103</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

```cpp
MAP_ATTRIBUTE
		(
			"z0",
			mLocalZ.x,
			"The first element in the local Z axis vector",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"z0\"",
    "mLocalZ.x",
    "\"The first element in the local Z axis vector\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8a0b7bbb9344a7fd7f81720a"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-8a0b7bbb9344a7fd7f81720a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L111">Original source, line 111</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

```cpp
MAP_ATTRIBUTE
		(
			"z1",
			mLocalZ.y,
			"The second element in the local Z axis vector",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"z1\"",
    "mLocalZ.y",
    "\"The second element in the local Z axis vector\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4e91a3f8ff0ffd0a7e9289f2"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-4e91a3f8ff0ffd0a7e9289f2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L119">Original source, line 119</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

```cpp
MAP_ATTRIBUTE
		(
			"z2",
			mLocalZ.z,
			"The third element in the local Z axis vector",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"z2\"",
    "mLocalZ.z",
    "\"The third element in the local Z axis vector\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-590c868fbca09e3fbdc7bdf3"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-590c868fbca09e3fbdc7bdf3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L129">Original source, line 129</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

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

<a id="s-c27e8d49d9a8c6eb42612f8e"></a>

## EXPOSURE\_END

**macro\_use** · `s-c27e8d49d9a8c6eb42612f8e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniBox_Blue.cpp#L135">Original source, line 135</a>

Enclosing declaration: [MiniBox::ExposeToBlue](MiniBox_Blue.cpp.md#s-e3e79c4f7dc63e41de3ed52d)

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
