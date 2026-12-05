# src/AABB.cpp

Source SHA-256: `46a52de07c56060c49665918e74bfcb7ee59504ef0122a35a5467cb256369113`

[Catalog](../../index.md)

<a id="s-0ea32373f1d5a5444fcda1c9"></a>

## "StdAfx.h"

**include** · `s-0ea32373f1d5a5444fcda1c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-d493aaeecece285d668094b7"></a>

## "AABB.h"

**include** · `s-d493aaeecece285d668094b7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L4">Original source, line 4</a>

```cpp
#include "AABB.h"
```

<a id="s-79a51b10c050c328839296f4"></a>

## AABB::AABB

**constructor** · `s-79a51b10c050c328839296f4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L6">Original source, line 6</a>

```cpp
AABB::AABB()
```

```json
{
  "role": "definition"
}
```

<a id="s-aa5b2b43548d5f1fea47d360"></a>

## AABB

**macro\_use** · `s-aa5b2b43548d5f1fea47d360`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L6">Original source, line 6</a>

Enclosing declaration: [AABB::AABB](AABB.cpp.md#s-79a51b10c050c328839296f4)

```cpp
AABB()
```

```json
{
  "arguments": [
    ""
  ],
  "resolution": "external_candidate"
}
```

<a id="s-1bbc1a6f3ca3c37a5b080233"></a>

## AABB::AABB

**constructor** · `s-1bbc1a6f3ca3c37a5b080233`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L11">Original source, line 11</a>

```cpp
AABB::AABB(Vector3d low, Vector3d high)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "low",
      "spelling": "Vector3d low",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "high",
      "spelling": "Vector3d high",
      "type": "Vector3d"
    }
  ],
  "role": "definition"
}
```

<a id="s-1d3a5b04c2871944f037647e"></a>

## AABB

**macro\_use** · `s-1d3a5b04c2871944f037647e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L11">Original source, line 11</a>

Enclosing declaration: [AABB::AABB](AABB.cpp.md#s-1bbc1a6f3ca3c37a5b080233)

```cpp
AABB(Vector3d low, Vector3d high)
```

```json
{
  "arguments": [
    "Vector3d low",
    "Vector3d high"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-077163b3c1739f0c4606e441"></a>

## low

**parameter** · `s-077163b3c1739f0c4606e441`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L11">Original source, line 11</a>

Enclosing declaration: [AABB::AABB](AABB.cpp.md#s-1bbc1a6f3ca3c37a5b080233)

```cpp
Vector3d low
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-8ea0d373b9420db89c03c371"></a>

## high

**parameter** · `s-8ea0d373b9420db89c03c371`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L11">Original source, line 11</a>

Enclosing declaration: [AABB::AABB](AABB.cpp.md#s-1bbc1a6f3ca3c37a5b080233)

```cpp
Vector3d high
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-3fad1287a585e113e687f9be"></a>

## AABB::Update

**method** · `s-3fad1287a585e113e687f9be`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L17">Original source, line 17</a>

```cpp
void AABB::Update(const Vector3d& vertex)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "vertex",
      "spelling": "const Vector3d& vertex",
      "type": "const Vector3d&"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-529267b736cc5c8024d1d1ee"></a>

## vertex

**parameter** · `s-529267b736cc5c8024d1d1ee`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L17">Original source, line 17</a>

Enclosing declaration: [AABB::Update](AABB.cpp.md#s-3fad1287a585e113e687f9be)

```cpp
const Vector3d& vertex
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-2fc6c08786c54dac00afd6a6"></a>

## AABB::CanExcludeCollision

**method** · `s-2fc6c08786c54dac00afd6a6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L45">Original source, line 45</a>

```cpp
bool AABB::CanExcludeCollision(const Vector3d& p0, const Vector3d& p1, double radius)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "p0",
      "spelling": "const Vector3d& p0",
      "type": "const Vector3d&"
    },
    {
      "default": "",
      "name": "p1",
      "spelling": "const Vector3d& p1",
      "type": "const Vector3d&"
    },
    {
      "default": "",
      "name": "radius",
      "spelling": "double radius",
      "type": "double"
    }
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-586cd832226e34e7f268addd"></a>

## p0

**parameter** · `s-586cd832226e34e7f268addd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L45">Original source, line 45</a>

Enclosing declaration: [AABB::CanExcludeCollision](AABB.cpp.md#s-2fc6c08786c54dac00afd6a6)

```cpp
const Vector3d& p0
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-ae67d005f9fc4b562c5f2e73"></a>

## p1

**parameter** · `s-ae67d005f9fc4b562c5f2e73`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L45">Original source, line 45</a>

Enclosing declaration: [AABB::CanExcludeCollision](AABB.cpp.md#s-2fc6c08786c54dac00afd6a6)

```cpp
const Vector3d& p1
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-49888582bfbaff236ec593dd"></a>

## radius

**parameter** · `s-49888582bfbaff236ec593dd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L45">Original source, line 45</a>

Enclosing declaration: [AABB::CanExcludeCollision](AABB.cpp.md#s-2fc6c08786c54dac00afd6a6)

```cpp
double radius
```

```json
{
  "type": "double"
}
```

<a id="s-568e2818a7d26ba8140d3b2b"></a>

## AABB::GetLongestWidth

**method** · `s-568e2818a7d26ba8140d3b2b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L57">Original source, line 57</a>

```cpp
double AABB::GetLongestWidth()
```

```json
{
  "role": "definition",
  "type": "double"
}
```

<a id="s-ba2cde3a3e7c24bb9298b95a"></a>

## dx

**local** · `s-ba2cde3a3e7c24bb9298b95a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L59">Original source, line 59</a>

Enclosing declaration: [AABB::GetLongestWidth](AABB.cpp.md#s-568e2818a7d26ba8140d3b2b)

```cpp
double dx = mHighCorner.x - mLowCorner.x;
```

```json
{
  "initializer": "mHighCorner.x - mLowCorner.x",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-466b0f0b24319052aab3623a"></a>

## dy

**local** · `s-466b0f0b24319052aab3623a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L60">Original source, line 60</a>

Enclosing declaration: [AABB::GetLongestWidth](AABB.cpp.md#s-568e2818a7d26ba8140d3b2b)

```cpp
double dy = mHighCorner.y - mLowCorner.y;
```

```json
{
  "initializer": "mHighCorner.y - mLowCorner.y",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-45877e6ef1078944d2545358"></a>

## dz

**local** · `s-45877e6ef1078944d2545358`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.cpp#L61">Original source, line 61</a>

Enclosing declaration: [AABB::GetLongestWidth](AABB.cpp.md#s-568e2818a7d26ba8140d3b2b)

```cpp
double dz = mHighCorner.z - mLowCorner.z;
```

```json
{
  "initializer": "mHighCorner.z - mLowCorner.z",
  "role": "declaration",
  "type": "double"
}
```
