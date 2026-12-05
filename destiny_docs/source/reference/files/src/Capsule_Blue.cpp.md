# src/Capsule\_Blue.cpp

Source SHA-256: `945953e5b7e5d4ca9454a29b4cd72c95e49c2629b194e07bfb2897c3c6cab4a0`

[Catalog](../../index.md)

<a id="s-b703225c025c8ca3b4a55f9c"></a>

## "StdAfx.h"

**include** · `s-b703225c025c8ca3b4a55f9c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-5ec006a5d661676feb97d8cf"></a>

## "Capsule.h"

**include** · `s-5ec006a5d661676feb97d8cf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L4">Original source, line 4</a>

```cpp
#include "Capsule.h"
```

<a id="s-a3683499156c6220e9b18255"></a>

## BLUE\_DEFINE

**macro\_use** · `s-a3683499156c6220e9b18255`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L6">Original source, line 6</a>

```cpp
BLUE_DEFINE( Capsule )
```

```json
{
  "arguments": [
    "Capsule"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3ff8cb0f3b6e776acd252aa6"></a>

## Capsule::ExposeToBlue

**method** · `s-3ff8cb0f3b6e776acd252aa6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L8">Original source, line 8</a>

```cpp
const Be::ClassInfo* Capsule::ExposeToBlue()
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

<a id="s-319f2f8d414dbd89c529d909"></a>

## EXPOSURE\_BEGIN

**macro\_use** · `s-319f2f8d414dbd89c529d909`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L11">Original source, line 11</a>

Enclosing declaration: [Capsule::ExposeToBlue](Capsule_Blue.cpp.md#s-3ff8cb0f3b6e776acd252aa6)

```cpp
EXPOSURE_BEGIN( Capsule, "A capsule shaped collision object" )
```

```json
{
  "arguments": [
    "Capsule",
    "\"A capsule shaped collision object\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-c4e8558a94ab68e8b6297a1f"></a>

## MAP\_INTERFACE

**macro\_use** · `s-c4e8558a94ab68e8b6297a1f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L12">Original source, line 12</a>

Enclosing declaration: [Capsule::ExposeToBlue](Capsule_Blue.cpp.md#s-3ff8cb0f3b6e776acd252aa6)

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

<a id="s-8857bcf404a4df7333589542"></a>

## MAP\_INTERFACE

**macro\_use** · `s-8857bcf404a4df7333589542`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L13">Original source, line 13</a>

Enclosing declaration: [Capsule::ExposeToBlue](Capsule_Blue.cpp.md#s-3ff8cb0f3b6e776acd252aa6)

```cpp
MAP_INTERFACE( Capsule )
```

```json
{
  "arguments": [
    "Capsule"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a312bf43f73b4642fe7a5cea"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-a312bf43f73b4642fe7a5cea`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L15">Original source, line 15</a>

Enclosing declaration: [Capsule::ExposeToBlue](Capsule_Blue.cpp.md#s-3ff8cb0f3b6e776acd252aa6)

```cpp
MAP_ATTRIBUTE( "id", mId, "The ID of the capsule", Be::READWRITE )
```

```json
{
  "arguments": [
    "\"id\"",
    "mId",
    "\"The ID of the capsule\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bd844b7b407b95e17c860628"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-bd844b7b407b95e17c860628`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L16">Original source, line 16</a>

Enclosing declaration: [Capsule::ExposeToBlue](Capsule_Blue.cpp.md#s-3ff8cb0f3b6e776acd252aa6)

```cpp
MAP_ATTRIBUTE( "ax", mHemisphereA.x, "The x value of the location of the center of the sphere on side A of the capsule", Be::READWRITE )
```

```json
{
  "arguments": [
    "\"ax\"",
    "mHemisphereA.x",
    "\"The x value of the location of the center of the sphere on side A of the capsule\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-ab6fa6a48966d9656be1f8d0"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-ab6fa6a48966d9656be1f8d0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L17">Original source, line 17</a>

Enclosing declaration: [Capsule::ExposeToBlue](Capsule_Blue.cpp.md#s-3ff8cb0f3b6e776acd252aa6)

```cpp
MAP_ATTRIBUTE( "ay", mHemisphereA.y, "The y value of the location of the center of the sphere on side A of the capsule", Be::READWRITE )
```

```json
{
  "arguments": [
    "\"ay\"",
    "mHemisphereA.y",
    "\"The y value of the location of the center of the sphere on side A of the capsule\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6e2719e06e50e3cec958f099"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-6e2719e06e50e3cec958f099`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L18">Original source, line 18</a>

Enclosing declaration: [Capsule::ExposeToBlue](Capsule_Blue.cpp.md#s-3ff8cb0f3b6e776acd252aa6)

```cpp
MAP_ATTRIBUTE( "az", mHemisphereA.z, "The z value of the location of the center of the sphere on side A of the capsule", Be::READWRITE )
```

```json
{
  "arguments": [
    "\"az\"",
    "mHemisphereA.z",
    "\"The z value of the location of the center of the sphere on side A of the capsule\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-23d2fd872d32e1a561aa8564"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-23d2fd872d32e1a561aa8564`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L19">Original source, line 19</a>

Enclosing declaration: [Capsule::ExposeToBlue](Capsule_Blue.cpp.md#s-3ff8cb0f3b6e776acd252aa6)

```cpp
MAP_ATTRIBUTE( "bx", mHemisphereB.x, "The x value of the location of the center of the sphere on side B of the capsule", Be::READWRITE )
```

```json
{
  "arguments": [
    "\"bx\"",
    "mHemisphereB.x",
    "\"The x value of the location of the center of the sphere on side B of the capsule\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-588cbb6e4d3f05ba58caa4ef"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-588cbb6e4d3f05ba58caa4ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L20">Original source, line 20</a>

Enclosing declaration: [Capsule::ExposeToBlue](Capsule_Blue.cpp.md#s-3ff8cb0f3b6e776acd252aa6)

```cpp
MAP_ATTRIBUTE( "by", mHemisphereB.y, "The y value of the location of the center of the sphere on side B of the capsule", Be::READWRITE )
```

```json
{
  "arguments": [
    "\"by\"",
    "mHemisphereB.y",
    "\"The y value of the location of the center of the sphere on side B of the capsule\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-cdd16fc548d6090913a680c9"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-cdd16fc548d6090913a680c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L21">Original source, line 21</a>

Enclosing declaration: [Capsule::ExposeToBlue](Capsule_Blue.cpp.md#s-3ff8cb0f3b6e776acd252aa6)

```cpp
MAP_ATTRIBUTE( "bz", mHemisphereB.z, "The z value of the location of the center of the sphere on side B of the capsule", Be::READWRITE )
```

```json
{
  "arguments": [
    "\"bz\"",
    "mHemisphereB.z",
    "\"The z value of the location of the center of the sphere on side B of the capsule\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-d25be80edccec3cad121f4f9"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-d25be80edccec3cad121f4f9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L22">Original source, line 22</a>

Enclosing declaration: [Capsule::ExposeToBlue](Capsule_Blue.cpp.md#s-3ff8cb0f3b6e776acd252aa6)

```cpp
MAP_ATTRIBUTE( "radius", mRadius, "The radius of the capsule", Be::READWRITE )
```

```json
{
  "arguments": [
    "\"radius\"",
    "mRadius",
    "\"The radius of the capsule\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-99f9e248116d867af00d0153"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-99f9e248116d867af00d0153`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L23">Original source, line 23</a>

Enclosing declaration: [Capsule::ExposeToBlue](Capsule_Blue.cpp.md#s-3ff8cb0f3b6e776acd252aa6)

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

<a id="s-0ea93b85db027575087c9da1"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-0ea93b85db027575087c9da1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L25">Original source, line 25</a>

Enclosing declaration: [Capsule::ExposeToBlue](Capsule_Blue.cpp.md#s-3ff8cb0f3b6e776acd252aa6)

```cpp
MAP_ATTRIBUTE("isMoribund",isMoribund,"True if capsule is moribund",Be::READ)
```

```json
{
  "arguments": [
    "\"isMoribund\"",
    "isMoribund",
    "\"True if capsule is moribund\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7d311cfdc3d2bbb392897f33"></a>

## EXPOSURE\_END

**macro\_use** · `s-7d311cfdc3d2bbb392897f33`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule_Blue.cpp#L27">Original source, line 27</a>

Enclosing declaration: [Capsule::ExposeToBlue](Capsule_Blue.cpp.md#s-3ff8cb0f3b6e776acd252aa6)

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
