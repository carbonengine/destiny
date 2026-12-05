# src/OrientedBox\_Blue.cpp

Source SHA-256: `788f52bb5a1c467fbacfe2761fc1b945015b1d12b0b2a2f789cb84383181e729`

[Catalog](../../index.md)

<a id="s-ac62149d97934fc4d9d3f60c"></a>

## "StdAfx.h"

**include** · `s-ac62149d97934fc4d9d3f60c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox_Blue.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-456f79748ffaa5ef240c6db9"></a>

## "OrientedBox.h"

**include** · `s-456f79748ffaa5ef240c6db9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox_Blue.cpp#L4">Original source, line 4</a>

```cpp
#include "OrientedBox.h"
```

<a id="s-2cf9b6f29bb3a93ec8d05161"></a>

## "StdAfx.h"

**include** · `s-2cf9b6f29bb3a93ec8d05161`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox_Blue.cpp#L6">Original source, line 6</a>

```cpp
#include "StdAfx.h"
```

<a id="s-1afbd45d99b7d6a41bce01fe"></a>

## "Capsule.h"

**include** · `s-1afbd45d99b7d6a41bce01fe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox_Blue.cpp#L7">Original source, line 7</a>

```cpp
#include "Capsule.h"
```

<a id="s-6ddadb1ebe5b12118755e369"></a>

## BLUE\_DEFINE

**macro\_use** · `s-6ddadb1ebe5b12118755e369`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox_Blue.cpp#L9">Original source, line 9</a>

```cpp
BLUE_DEFINE( OrientedBox )
```

```json
{
  "arguments": [
    "OrientedBox"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-ed316f571b8dbe187f5d0502"></a>

## OrientedBox::ExposeToBlue

**method** · `s-ed316f571b8dbe187f5d0502`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox_Blue.cpp#L11">Original source, line 11</a>

```cpp
const Be::ClassInfo* OrientedBox::ExposeToBlue()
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

<a id="s-862cc150736ec86485ef6a25"></a>

## EXPOSURE\_BEGIN

**macro\_use** · `s-862cc150736ec86485ef6a25`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox_Blue.cpp#L14">Original source, line 14</a>

Enclosing declaration: [OrientedBox::ExposeToBlue](OrientedBox_Blue.cpp.md#s-ed316f571b8dbe187f5d0502)

```cpp
EXPOSURE_BEGIN( OrientedBox, "A box shaped collision object" )
```

```json
{
  "arguments": [
    "OrientedBox",
    "\"A box shaped collision object\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-1a915fe771fddd50a0f4f938"></a>

## MAP\_INTERFACE

**macro\_use** · `s-1a915fe771fddd50a0f4f938`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox_Blue.cpp#L15">Original source, line 15</a>

Enclosing declaration: [OrientedBox::ExposeToBlue](OrientedBox_Blue.cpp.md#s-ed316f571b8dbe187f5d0502)

```cpp
MAP_INTERFACE( IRoot )
```

```json
{
  "arguments": [
    "IRoot"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-9d0a21738493850693bdd0a5"></a>

## MAP\_INTERFACE

**macro\_use** · `s-9d0a21738493850693bdd0a5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox_Blue.cpp#L16">Original source, line 16</a>

Enclosing declaration: [OrientedBox::ExposeToBlue](OrientedBox_Blue.cpp.md#s-ed316f571b8dbe187f5d0502)

```cpp
MAP_INTERFACE( OrientedBox )
```

```json
{
  "arguments": [
    "OrientedBox"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7b5468022dee5e6278cff05e"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-7b5468022dee5e6278cff05e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox_Blue.cpp#L18">Original source, line 18</a>

Enclosing declaration: [OrientedBox::ExposeToBlue](OrientedBox_Blue.cpp.md#s-ed316f571b8dbe187f5d0502)

```cpp
MAP_ATTRIBUTE( "id", mId, "The ID of the box", Be::READWRITE )
```

```json
{
  "arguments": [
    "\"id\"",
    "mId",
    "\"The ID of the box\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-fd6a0a71afb2b3ea930b3d2e"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-fd6a0a71afb2b3ea930b3d2e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox_Blue.cpp#L19">Original source, line 19</a>

Enclosing declaration: [OrientedBox::ExposeToBlue](OrientedBox_Blue.cpp.md#s-ed316f571b8dbe187f5d0502)

```cpp
MAP_ATTRIBUTE( "park", mPark, "The ballpark", Be::READ )
```

```json
{
  "arguments": [
    "\"park\"",
    "mPark",
    "\"The ballpark\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-27d8b68b47607d6ee0500f65"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-27d8b68b47607d6ee0500f65`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox_Blue.cpp#L20">Original source, line 20</a>

Enclosing declaration: [OrientedBox::ExposeToBlue](OrientedBox_Blue.cpp.md#s-ed316f571b8dbe187f5d0502)

```cpp
MAP_ATTRIBUTE
		(
			"corner_x",
			m_boxShape.m_corners[CORNER_A].x,
			"x position of the origin corner in global space",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"corner_x\"",
    "m_boxShape.m_corners[CORNER_A].x",
    "\"x position of the origin corner in global space\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-658f4b4b6c80beaa159fead6"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-658f4b4b6c80beaa159fead6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox_Blue.cpp#L27">Original source, line 27</a>

Enclosing declaration: [OrientedBox::ExposeToBlue](OrientedBox_Blue.cpp.md#s-ed316f571b8dbe187f5d0502)

```cpp
MAP_ATTRIBUTE("isMoribund",isMoribund,"True if box is moribund",Be::READ)
```

```json
{
  "arguments": [
    "\"isMoribund\"",
    "isMoribund",
    "\"True if box is moribund\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8ee9a61ec6c00f1d30034799"></a>

## EXPOSURE\_END

**macro\_use** · `s-8ee9a61ec6c00f1d30034799`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox_Blue.cpp#L29">Original source, line 29</a>

Enclosing declaration: [OrientedBox::ExposeToBlue](OrientedBox_Blue.cpp.md#s-ed316f571b8dbe187f5d0502)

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
