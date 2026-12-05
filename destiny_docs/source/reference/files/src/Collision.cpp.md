# src/Collision.cpp

Source SHA-256: `0c10833be7e92783d04ba7e74873dcca06637c178a7139c80c6695c76dc774fb`

[Catalog](../../index.md)

<a id="s-1790239233fdd626003f2119"></a>

## "StdAfx.h"

**include** · `s-1790239233fdd626003f2119`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-b5e320e99cdaa9a67b419334"></a>

## "Collision.h"

**include** · `s-b5e320e99cdaa9a67b419334`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L4">Original source, line 4</a>

```cpp
#include "Collision.h"
```

<a id="s-6479e05faefea64cf98c587f"></a>

## GetPointOnBallThatFirstIntersectsPlane

**function** · `s-6479e05faefea64cf98c587f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L6">Original source, line 6</a>

```cpp
Vector3d GetPointOnBallThatFirstIntersectsPlane(Vector3d ballPos, double ballRadius, Vector3d planeNormal)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "ballPos",
      "spelling": "Vector3d ballPos",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "ballRadius",
      "spelling": "double ballRadius",
      "type": "double"
    },
    {
      "default": "",
      "name": "planeNormal",
      "spelling": "Vector3d planeNormal",
      "type": "Vector3d"
    }
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-77b8cb1accf0f78e916ce55a"></a>

## ballPos

**parameter** · `s-77b8cb1accf0f78e916ce55a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L6">Original source, line 6</a>

Enclosing declaration: [GetPointOnBallThatFirstIntersectsPlane](Collision.cpp.md#s-6479e05faefea64cf98c587f)

```cpp
Vector3d ballPos
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-a568434ad0ed94c700daaf9f"></a>

## ballRadius

**parameter** · `s-a568434ad0ed94c700daaf9f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L6">Original source, line 6</a>

Enclosing declaration: [GetPointOnBallThatFirstIntersectsPlane](Collision.cpp.md#s-6479e05faefea64cf98c587f)

```cpp
double ballRadius
```

```json
{
  "type": "double"
}
```

<a id="s-ef4498f1efb1f9f8099def76"></a>

## planeNormal

**parameter** · `s-ef4498f1efb1f9f8099def76`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L6">Original source, line 6</a>

Enclosing declaration: [GetPointOnBallThatFirstIntersectsPlane](Collision.cpp.md#s-6479e05faefea64cf98c587f)

```cpp
Vector3d planeNormal
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-ccbbdb8d8225f99f02678e36"></a>

## IntersectSegmentPlane

**function** · `s-ccbbdb8d8225f99f02678e36`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L11">Original source, line 11</a>

```cpp
bool IntersectSegmentPlane(Vector3d p0, Vector3d p1, Planed plane, Vector3d & collisionPoint, double & collisionTime)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "p0",
      "spelling": "Vector3d p0",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "p1",
      "spelling": "Vector3d p1",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "plane",
      "spelling": "Planed plane",
      "type": "Planed"
    },
    {
      "default": "",
      "name": "collisionPoint",
      "spelling": "Vector3d & collisionPoint",
      "type": "Vector3d &"
    },
    {
      "default": "",
      "name": "collisionTime",
      "spelling": "double & collisionTime",
      "type": "double &"
    }
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-ebc4250e2e98600b38373857"></a>

## p0

**parameter** · `s-ebc4250e2e98600b38373857`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L11">Original source, line 11</a>

Enclosing declaration: [IntersectSegmentPlane](Collision.cpp.md#s-ccbbdb8d8225f99f02678e36)

```cpp
Vector3d p0
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-6071380546bfbaab6304e8a2"></a>

## p1

**parameter** · `s-6071380546bfbaab6304e8a2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L11">Original source, line 11</a>

Enclosing declaration: [IntersectSegmentPlane](Collision.cpp.md#s-ccbbdb8d8225f99f02678e36)

```cpp
Vector3d p1
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-75d3f26c7c267fd487109a88"></a>

## plane

**parameter** · `s-75d3f26c7c267fd487109a88`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L11">Original source, line 11</a>

Enclosing declaration: [IntersectSegmentPlane](Collision.cpp.md#s-ccbbdb8d8225f99f02678e36)

```cpp
Planed plane
```

```json
{
  "type": "Planed"
}
```

<a id="s-a236eeacdd7a2d13cbced2d5"></a>

## collisionPoint

**parameter** · `s-a236eeacdd7a2d13cbced2d5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L11">Original source, line 11</a>

Enclosing declaration: [IntersectSegmentPlane](Collision.cpp.md#s-ccbbdb8d8225f99f02678e36)

```cpp
Vector3d & collisionPoint
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-481ecc1829b9cd6e958ac42d"></a>

## collisionTime

**parameter** · `s-481ecc1829b9cd6e958ac42d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L11">Original source, line 11</a>

Enclosing declaration: [IntersectSegmentPlane](Collision.cpp.md#s-ccbbdb8d8225f99f02678e36)

```cpp
double & collisionTime
```

```json
{
  "type": "double"
}
```

<a id="s-bc23cf5e2509ff8ac169fc48"></a>

## p0p1

**local** · `s-bc23cf5e2509ff8ac169fc48`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L13">Original source, line 13</a>

Enclosing declaration: [IntersectSegmentPlane](Collision.cpp.md#s-ccbbdb8d8225f99f02678e36)

```cpp
Vector3d p0p1 = p1 - p0;
```

```json
{
  "initializer": "p1 - p0",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-ebb2245fc572c67f86dabff0"></a>

## planeNormalDotAB

**local** · `s-ebb2245fc572c67f86dabff0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L14">Original source, line 14</a>

Enclosing declaration: [IntersectSegmentPlane](Collision.cpp.md#s-ccbbdb8d8225f99f02678e36)

```cpp
double planeNormalDotAB = plane.normal * p0p1;
```

```json
{
  "initializer": "plane.normal * p0p1",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-7ebf02ed61d58bf53fe592d8"></a>

## IntersectSegmentSphere

**function** · `s-7ebf02ed61d58bf53fe592d8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L29">Original source, line 29</a>

```cpp
bool IntersectSegmentSphere(Vector3d p0, Vector3d p1, Vector3d spherePos, double sphereRad, Vector3d & collisionPoint, double & collisionTime)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "p0",
      "spelling": "Vector3d p0",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "p1",
      "spelling": "Vector3d p1",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "spherePos",
      "spelling": "Vector3d spherePos",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "sphereRad",
      "spelling": "double sphereRad",
      "type": "double"
    },
    {
      "default": "",
      "name": "collisionPoint",
      "spelling": "Vector3d & collisionPoint",
      "type": "Vector3d &"
    },
    {
      "default": "",
      "name": "collisionTime",
      "spelling": "double & collisionTime",
      "type": "double &"
    }
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-6f2ace10747838c8e268fcd5"></a>

## p0

**parameter** · `s-6f2ace10747838c8e268fcd5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L29">Original source, line 29</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.cpp.md#s-7ebf02ed61d58bf53fe592d8)

```cpp
Vector3d p0
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-431a754c59ad5c56e872affa"></a>

## p1

**parameter** · `s-431a754c59ad5c56e872affa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L29">Original source, line 29</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.cpp.md#s-7ebf02ed61d58bf53fe592d8)

```cpp
Vector3d p1
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-b215820351b3d0e57151e1f4"></a>

## spherePos

**parameter** · `s-b215820351b3d0e57151e1f4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L29">Original source, line 29</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.cpp.md#s-7ebf02ed61d58bf53fe592d8)

```cpp
Vector3d spherePos
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-d8727f837f5485ff9f342047"></a>

## sphereRad

**parameter** · `s-d8727f837f5485ff9f342047`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L29">Original source, line 29</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.cpp.md#s-7ebf02ed61d58bf53fe592d8)

```cpp
double sphereRad
```

```json
{
  "type": "double"
}
```

<a id="s-d52abcc1c145a166f60eff74"></a>

## collisionPoint

**parameter** · `s-d52abcc1c145a166f60eff74`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L29">Original source, line 29</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.cpp.md#s-7ebf02ed61d58bf53fe592d8)

```cpp
Vector3d & collisionPoint
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-78017cd5466de71d9035399d"></a>

## collisionTime

**parameter** · `s-78017cd5466de71d9035399d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L29">Original source, line 29</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.cpp.md#s-7ebf02ed61d58bf53fe592d8)

```cpp
double & collisionTime
```

```json
{
  "type": "double"
}
```

<a id="s-cddf7db0157b73474195df8c"></a>

## direction

**local** · `s-cddf7db0157b73474195df8c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L31">Original source, line 31</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.cpp.md#s-7ebf02ed61d58bf53fe592d8)

```cpp
Vector3d direction = p1 - p0;
```

```json
{
  "initializer": "p1 - p0",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-413b015bd6d5e549d3c98f9e"></a>

## normalizedDirection

**local** · `s-413b015bd6d5e549d3c98f9e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L32">Original source, line 32</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.cpp.md#s-7ebf02ed61d58bf53fe592d8)

```cpp
Vector3d normalizedDirection = direction;
```

```json
{
  "initializer": "direction",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f8f0f2a4eab71349ef399b1c"></a>

## m

**local** · `s-f8f0f2a4eab71349ef399b1c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L35">Original source, line 35</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.cpp.md#s-7ebf02ed61d58bf53fe592d8)

```cpp
Vector3d m = p0 - spherePos;
```

```json
{
  "initializer": "p0 - spherePos",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-7c718a9bbb5ab38f7a3c2b39"></a>

## b

**local** · `s-7c718a9bbb5ab38f7a3c2b39`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L36">Original source, line 36</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.cpp.md#s-7ebf02ed61d58bf53fe592d8)

```cpp
double b = m * normalizedDirection;
```

```json
{
  "initializer": "m * normalizedDirection",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-7a0b09a2e26e2309a6eb7bad"></a>

## c

**local** · `s-7a0b09a2e26e2309a6eb7bad`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L37">Original source, line 37</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.cpp.md#s-7ebf02ed61d58bf53fe592d8)

```cpp
double c = m * m - sphereRad * sphereRad;
```

```json
{
  "initializer": "m * m - sphereRad * sphereRad",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-78fa9238fce84bc737c5fa0a"></a>

## discriminant

**local** · `s-78fa9238fce84bc737c5fa0a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L44">Original source, line 44</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.cpp.md#s-7ebf02ed61d58bf53fe592d8)

```cpp
double discriminant = b*b - c;
```

```json
{
  "initializer": "b*b - c",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-de59655c3393c9c30963ccc9"></a>

## IntersectSphereTriangle

**function** · `s-de59655c3393c9c30963ccc9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L67">Original source, line 67</a>

```cpp
bool IntersectSphereTriangle(Vector3d spherePosition, double sphereRadius, Vector3d sphereVelocity, Triangle triangle, Vector3d & collisionPoint, double & collisionTime, Vector3d&normal)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "spherePosition",
      "spelling": "Vector3d spherePosition",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "sphereRadius",
      "spelling": "double sphereRadius",
      "type": "double"
    },
    {
      "default": "",
      "name": "sphereVelocity",
      "spelling": "Vector3d sphereVelocity",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "triangle",
      "spelling": "Triangle triangle",
      "type": "Triangle"
    },
    {
      "default": "",
      "name": "collisionPoint",
      "spelling": "Vector3d & collisionPoint",
      "type": "Vector3d &"
    },
    {
      "default": "",
      "name": "collisionTime",
      "spelling": "double & collisionTime",
      "type": "double &"
    },
    {
      "default": "",
      "name": "normal",
      "spelling": "Vector3d&normal",
      "type": "Vector3d&"
    }
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-317eff4cc5db8e19616f7ce7"></a>

## spherePosition

**parameter** · `s-317eff4cc5db8e19616f7ce7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L67">Original source, line 67</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.cpp.md#s-de59655c3393c9c30963ccc9)

```cpp
Vector3d spherePosition
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-87facc04753da5ec5df48905"></a>

## sphereRadius

**parameter** · `s-87facc04753da5ec5df48905`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L67">Original source, line 67</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.cpp.md#s-de59655c3393c9c30963ccc9)

```cpp
double sphereRadius
```

```json
{
  "type": "double"
}
```

<a id="s-fbff4ccab35a73d3648fb1dc"></a>

## sphereVelocity

**parameter** · `s-fbff4ccab35a73d3648fb1dc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L67">Original source, line 67</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.cpp.md#s-de59655c3393c9c30963ccc9)

```cpp
Vector3d sphereVelocity
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-bcbe58a38b3a2e01ee9b01eb"></a>

## triangle

**parameter** · `s-bcbe58a38b3a2e01ee9b01eb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L67">Original source, line 67</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.cpp.md#s-de59655c3393c9c30963ccc9)

```cpp
Triangle triangle
```

```json
{
  "type": "Triangle"
}
```

<a id="s-cccef43a54ce99151025f2fa"></a>

## collisionPoint

**parameter** · `s-cccef43a54ce99151025f2fa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L67">Original source, line 67</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.cpp.md#s-de59655c3393c9c30963ccc9)

```cpp
Vector3d & collisionPoint
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-b388ba321e064eadd8f90ef2"></a>

## collisionTime

**parameter** · `s-b388ba321e064eadd8f90ef2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L67">Original source, line 67</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.cpp.md#s-de59655c3393c9c30963ccc9)

```cpp
double & collisionTime
```

```json
{
  "type": "double"
}
```

<a id="s-397d1f0e5bfeba15d850c6ad"></a>

## normal

**parameter** · `s-397d1f0e5bfeba15d850c6ad`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L67">Original source, line 67</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.cpp.md#s-de59655c3393c9c30963ccc9)

```cpp
Vector3d&normal
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-d741e4b2277f1975adf4c1c1"></a>

## triangleNormal

**local** · `s-d741e4b2277f1975adf4c1c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L69">Original source, line 69</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.cpp.md#s-de59655c3393c9c30963ccc9)

```cpp
Vector3d triangleNormal = triangle.GetNormal();
```

```json
{
  "initializer": "triangle.GetNormal()",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-2b3ff7576865a9edb82e3b77"></a>

## p0

**local** · `s-2b3ff7576865a9edb82e3b77`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L70">Original source, line 70</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.cpp.md#s-de59655c3393c9c30963ccc9)

```cpp
Vector3d p0 = GetPointOnBallThatFirstIntersectsPlane(spherePosition, sphereRadius, triangleNormal);
```

```json
{
  "initializer": "GetPointOnBallThatFirstIntersectsPlane(spherePosition, sphereRadius, triangleNormal)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-6f0dffa09b3e6a6181fe66c2"></a>

## p1

**local** · `s-6f0dffa09b3e6a6181fe66c2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L71">Original source, line 71</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.cpp.md#s-de59655c3393c9c30963ccc9)

```cpp
Vector3d p1 = p0 + sphereVelocity;
```

```json
{
  "initializer": "p0 + sphereVelocity",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-5d36ee4037ee56436d66c20c"></a>

## plane

**local** · `s-5d36ee4037ee56436d66c20c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L72">Original source, line 72</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.cpp.md#s-de59655c3393c9c30963ccc9)

```cpp
Planed plane(triangle.a, triangleNormal);
```

```json
{
  "initializer": "(triangle.a, triangleNormal)",
  "role": "declaration",
  "type": "Planed"
}
```

<a id="s-8008c180fcc1f1332f987a95"></a>

## collisionExists

**local** · `s-8008c180fcc1f1332f987a95`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L74">Original source, line 74</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.cpp.md#s-de59655c3393c9c30963ccc9)

```cpp
bool collisionExists = IntersectSegmentPlane(p0, p1, plane, collisionPoint, collisionTime);
```

```json
{
  "initializer": "IntersectSegmentPlane(p0, p1, plane, collisionPoint, collisionTime)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-1469a7b2aed5e5630186b1cb"></a>

## impactPointOnSphere

**local** · `s-1469a7b2aed5e5630186b1cb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L96">Original source, line 96</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.cpp.md#s-de59655c3393c9c30963ccc9)

```cpp
Vector3d impactPointOnSphere;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-84152888e202ab0276220294"></a>

## CollideTwoSpheres

**function** · `s-84152888e202ab0276220294`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L108">Original source, line 108</a>

```cpp
double CollideTwoSpheres(const Vector3d& p0, const Vector3d& p1, const Vector3d& q0, const Vector3d& q1, const double collRadius)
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
      "name": "q0",
      "spelling": "const Vector3d& q0",
      "type": "const Vector3d&"
    },
    {
      "default": "",
      "name": "q1",
      "spelling": "const Vector3d& q1",
      "type": "const Vector3d&"
    },
    {
      "default": "",
      "name": "collRadius",
      "spelling": "const double collRadius",
      "type": "const double"
    }
  ],
  "role": "definition",
  "type": "double"
}
```

<a id="s-2545c8efe13d47ba6b337c4b"></a>

## p0

**parameter** · `s-2545c8efe13d47ba6b337c4b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L108">Original source, line 108</a>

Enclosing declaration: [CollideTwoSpheres](Collision.cpp.md#s-84152888e202ab0276220294)

```cpp
const Vector3d& p0
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-bf8e05d3b9994a5eaa491e60"></a>

## p1

**parameter** · `s-bf8e05d3b9994a5eaa491e60`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L108">Original source, line 108</a>

Enclosing declaration: [CollideTwoSpheres](Collision.cpp.md#s-84152888e202ab0276220294)

```cpp
const Vector3d& p1
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-f039d75167ecea3172566184"></a>

## q0

**parameter** · `s-f039d75167ecea3172566184`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L108">Original source, line 108</a>

Enclosing declaration: [CollideTwoSpheres](Collision.cpp.md#s-84152888e202ab0276220294)

```cpp
const Vector3d& q0
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-462b0655b4222769a84fbfa9"></a>

## q1

**parameter** · `s-462b0655b4222769a84fbfa9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L108">Original source, line 108</a>

Enclosing declaration: [CollideTwoSpheres](Collision.cpp.md#s-84152888e202ab0276220294)

```cpp
const Vector3d& q1
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-c218bfb43c4da0e20c128a1c"></a>

## collRadius

**parameter** · `s-c218bfb43c4da0e20c128a1c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L108">Original source, line 108</a>

Enclosing declaration: [CollideTwoSpheres](Collision.cpp.md#s-84152888e202ab0276220294)

```cpp
const double collRadius
```

```json
{
  "type": "double"
}
```

<a id="s-c33c5b72aee363e7ef8985a7"></a>

## p0q0

**local** · `s-c33c5b72aee363e7ef8985a7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L110">Original source, line 110</a>

Enclosing declaration: [CollideTwoSpheres](Collision.cpp.md#s-84152888e202ab0276220294)

```cpp
Vector3d p0q0 = p0 - q0;
```

```json
{
  "initializer": "p0 - q0",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-ad8e009bc928040930057deb"></a>

## p0q0\_2

**local** · `s-ad8e009bc928040930057deb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L112">Original source, line 112</a>

Enclosing declaration: [CollideTwoSpheres](Collision.cpp.md#s-84152888e202ab0276220294)

```cpp
double p0q0_2 = p0q0 * p0q0;
```

```json
{
  "initializer": "p0q0 * p0q0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-5b86925d1c316a250e3662ae"></a>

## dpq

**local** · `s-5b86925d1c316a250e3662ae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L118">Original source, line 118</a>

Enclosing declaration: [CollideTwoSpheres](Collision.cpp.md#s-84152888e202ab0276220294)

```cpp
Vector3d dpq = (p1 - p0) - (q1 - q0);
```

```json
{
  "initializer": "(p1 - p0) - (q1 - q0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-dce15bc4141b3d88cc2955cc"></a>

## dpq\_2

**local** · `s-dce15bc4141b3d88cc2955cc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L119">Original source, line 119</a>

Enclosing declaration: [CollideTwoSpheres](Collision.cpp.md#s-84152888e202ab0276220294)

```cpp
double dpq_2 = dpq * dpq;
```

```json
{
  "initializer": "dpq * dpq",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-867e5d7fc12fdeaa55a4db4c"></a>

## p0q0dpq

**local** · `s-867e5d7fc12fdeaa55a4db4c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L120">Original source, line 120</a>

Enclosing declaration: [CollideTwoSpheres](Collision.cpp.md#s-84152888e202ab0276220294)

```cpp
double p0q0dpq = p0q0 * dpq;
```

```json
{
  "initializer": "p0q0 * dpq",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-dd229e0c645f42c9ac83613e"></a>

## s1

**local** · `s-dd229e0c645f42c9ac83613e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L121">Original source, line 121</a>

Enclosing declaration: [CollideTwoSpheres](Collision.cpp.md#s-84152888e202ab0276220294)

```cpp
double s1, s2 = -1.0;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-b07965e1b4fbc62307a73ccf"></a>

## s2

**local** · `s-b07965e1b4fbc62307a73ccf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L121">Original source, line 121</a>

Enclosing declaration: [CollideTwoSpheres](Collision.cpp.md#s-84152888e202ab0276220294)

```cpp
double s1, s2 = -1.0;
```

```json
{
  "initializer": "-1.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-5a3141038a47c500646309da"></a>

## Quadratic

**function** · `s-5a3141038a47c500646309da`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L137">Original source, line 137</a>

```cpp
bool Quadratic(double& v1, double& v2, double a, double b, double c)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "v1",
      "spelling": "double& v1",
      "type": "double&"
    },
    {
      "default": "",
      "name": "v2",
      "spelling": "double& v2",
      "type": "double&"
    },
    {
      "default": "",
      "name": "a",
      "spelling": "double a",
      "type": "double"
    },
    {
      "default": "",
      "name": "b",
      "spelling": "double b",
      "type": "double"
    },
    {
      "default": "",
      "name": "c",
      "spelling": "double c",
      "type": "double"
    }
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-ea7a6a5401e7979097b78ca6"></a>

## v1

**parameter** · `s-ea7a6a5401e7979097b78ca6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L137">Original source, line 137</a>

Enclosing declaration: [Quadratic](Collision.cpp.md#s-5a3141038a47c500646309da)

```cpp
double& v1
```

```json
{
  "type": "double"
}
```

<a id="s-7753d88b812661f3812dd1cb"></a>

## v2

**parameter** · `s-7753d88b812661f3812dd1cb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L137">Original source, line 137</a>

Enclosing declaration: [Quadratic](Collision.cpp.md#s-5a3141038a47c500646309da)

```cpp
double& v2
```

```json
{
  "type": "double"
}
```

<a id="s-1084be94ab02f261408baeec"></a>

## a

**parameter** · `s-1084be94ab02f261408baeec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L137">Original source, line 137</a>

Enclosing declaration: [Quadratic](Collision.cpp.md#s-5a3141038a47c500646309da)

```cpp
double a
```

```json
{
  "type": "double"
}
```

<a id="s-ce0d52797e7c0183f71eb3c7"></a>

## b

**parameter** · `s-ce0d52797e7c0183f71eb3c7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L137">Original source, line 137</a>

Enclosing declaration: [Quadratic](Collision.cpp.md#s-5a3141038a47c500646309da)

```cpp
double b
```

```json
{
  "type": "double"
}
```

<a id="s-416a03a5188c8a77294201f0"></a>

## c

**parameter** · `s-416a03a5188c8a77294201f0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L137">Original source, line 137</a>

Enclosing declaration: [Quadratic](Collision.cpp.md#s-5a3141038a47c500646309da)

```cpp
double c
```

```json
{
  "type": "double"
}
```

<a id="s-b404fd328404a3d2e6c2b52c"></a>

## det

**local** · `s-b404fd328404a3d2e6c2b52c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.cpp#L150">Original source, line 150</a>

Enclosing declaration: [Quadratic](Collision.cpp.md#s-5a3141038a47c500646309da)

```cpp
double det = b * b - 4.0 * a * c;
```

```json
{
  "initializer": "b * b - 4.0 * a * c",
  "role": "declaration",
  "type": "double"
}
```
