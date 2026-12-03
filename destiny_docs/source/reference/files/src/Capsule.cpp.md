# src/Capsule.cpp

Source SHA-256: `9539900224c89599060dfdc3e8d5715d94cab8a380dc4075d49a0994aa2f7dac`

[Catalog](../../index.md)

<a id="s-f9415e2f5b9d01e08ef68e92"></a>

## "StdAfx.h"

**include** · `s-f9415e2f5b9d01e08ef68e92`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-c2a68208c2e79433ea1c1bea"></a>

## "Capsule.h"

**include** · `s-c2a68208c2e79433ea1c1bea`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L4">Original source, line 4</a>

```cpp
#include "Capsule.h"
```

<a id="s-48818f209c5d7e01a8a5a306"></a>

## "Collision.h"

**include** · `s-48818f209c5d7e01a8a5a306`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L5">Original source, line 5</a>

```cpp
#include "Collision.h"
```

<a id="s-67e47a342cdb7336e44ea3b1"></a>

## "Ball.h"

**include** · `s-67e47a342cdb7336e44ea3b1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L6">Original source, line 6</a>

```cpp
#include "Ball.h"
```

<a id="s-6e7c7f7c5cb2dc0cd2e90a5a"></a>

## "Ballpark.h"

**include** · `s-6e7c7f7c5cb2dc0cd2e90a5a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L7">Original source, line 7</a>

```cpp
#include "Ballpark.h"
```

<a id="s-1c1594608266ada3f9c769f6"></a>

## "Settings.h"

**include** · `s-1c1594608266ada3f9c769f6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L8">Original source, line 8</a>

```cpp
#include "Settings.h"
```

<a id="s-5eb0cb9d4a0f380c863a34a1"></a>

## Capsule::Initialize

**method** · `s-5eb0cb9d4a0f380c863a34a1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L11">Original source, line 11</a>

```cpp
void Capsule::Initialize(ID theID, ID parentObjectId, double ax, double ay, double az, double bx, double by, double bz, float radius)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "theID",
      "spelling": "ID theID",
      "type": "ID"
    },
    {
      "default": "",
      "name": "parentObjectId",
      "spelling": "ID parentObjectId",
      "type": "ID"
    },
    {
      "default": "",
      "name": "ax",
      "spelling": "double ax",
      "type": "double"
    },
    {
      "default": "",
      "name": "ay",
      "spelling": "double ay",
      "type": "double"
    },
    {
      "default": "",
      "name": "az",
      "spelling": "double az",
      "type": "double"
    },
    {
      "default": "",
      "name": "bx",
      "spelling": "double bx",
      "type": "double"
    },
    {
      "default": "",
      "name": "by",
      "spelling": "double by",
      "type": "double"
    },
    {
      "default": "",
      "name": "bz",
      "spelling": "double bz",
      "type": "double"
    },
    {
      "default": "",
      "name": "radius",
      "spelling": "float radius",
      "type": "float"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-1e497691e398361d644df0e6"></a>

## theID

**parameter** · `s-1e497691e398361d644df0e6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L11">Original source, line 11</a>

Enclosing declaration: [Capsule::Initialize](Capsule.cpp.md#s-5eb0cb9d4a0f380c863a34a1)

```cpp
ID theID
```

```json
{
  "type": "ID"
}
```

<a id="s-1602ce1aa14aec597675d70a"></a>

## parentObjectId

**parameter** · `s-1602ce1aa14aec597675d70a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L11">Original source, line 11</a>

Enclosing declaration: [Capsule::Initialize](Capsule.cpp.md#s-5eb0cb9d4a0f380c863a34a1)

```cpp
ID parentObjectId
```

```json
{
  "type": "ID"
}
```

<a id="s-9253d558176102d5a23aded3"></a>

## ax

**parameter** · `s-9253d558176102d5a23aded3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L11">Original source, line 11</a>

Enclosing declaration: [Capsule::Initialize](Capsule.cpp.md#s-5eb0cb9d4a0f380c863a34a1)

```cpp
double ax
```

```json
{
  "type": "double"
}
```

<a id="s-95befaccb5d01c8751c3d438"></a>

## ay

**parameter** · `s-95befaccb5d01c8751c3d438`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L11">Original source, line 11</a>

Enclosing declaration: [Capsule::Initialize](Capsule.cpp.md#s-5eb0cb9d4a0f380c863a34a1)

```cpp
double ay
```

```json
{
  "type": "double"
}
```

<a id="s-d26f07d85cde5e2949c843be"></a>

## az

**parameter** · `s-d26f07d85cde5e2949c843be`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L11">Original source, line 11</a>

Enclosing declaration: [Capsule::Initialize](Capsule.cpp.md#s-5eb0cb9d4a0f380c863a34a1)

```cpp
double az
```

```json
{
  "type": "double"
}
```

<a id="s-b437899afc12082be1d9b2e0"></a>

## bx

**parameter** · `s-b437899afc12082be1d9b2e0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L11">Original source, line 11</a>

Enclosing declaration: [Capsule::Initialize](Capsule.cpp.md#s-5eb0cb9d4a0f380c863a34a1)

```cpp
double bx
```

```json
{
  "type": "double"
}
```

<a id="s-206113130ecd76d96a27a17a"></a>

## by

**parameter** · `s-206113130ecd76d96a27a17a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L11">Original source, line 11</a>

Enclosing declaration: [Capsule::Initialize](Capsule.cpp.md#s-5eb0cb9d4a0f380c863a34a1)

```cpp
double by
```

```json
{
  "type": "double"
}
```

<a id="s-cb8d824a205abc97fe71f7ca"></a>

## bz

**parameter** · `s-cb8d824a205abc97fe71f7ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L11">Original source, line 11</a>

Enclosing declaration: [Capsule::Initialize](Capsule.cpp.md#s-5eb0cb9d4a0f380c863a34a1)

```cpp
double bz
```

```json
{
  "type": "double"
}
```

<a id="s-94148bb6d2394e5589cf58f8"></a>

## radius

**parameter** · `s-94148bb6d2394e5589cf58f8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L11">Original source, line 11</a>

Enclosing declaration: [Capsule::Initialize](Capsule.cpp.md#s-5eb0cb9d4a0f380c863a34a1)

```cpp
float radius
```

```json
{
  "type": "float"
}
```

<a id="s-e9bffee3f30fe636127ae3ad"></a>

## Capsule::GetBoundingRadius

**method** · `s-e9bffee3f30fe636127ae3ad`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L26">Original source, line 26</a>

```cpp
float Capsule::GetBoundingRadius()
```

```json
{
  "role": "definition",
  "type": "float"
}
```

<a id="s-972ff05299446285319ca248"></a>

## Capsule::GetCenter

**method** · `s-972ff05299446285319ca248`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L31">Original source, line 31</a>

```cpp
Vector3d Capsule::GetCenter()
```

```json
{
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-f310a42b1aaa5582dad85172"></a>

## Capsule::CheckCollision

**method** · `s-f310a42b1aaa5582dad85172`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L37">Original source, line 37</a>

```cpp
bool Capsule::CheckCollision(const Vector3d& p0, const Vector3d& p1, float radius, Vector3d& normal, double& timeOfImpact)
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
      "spelling": "float radius",
      "type": "float"
    },
    {
      "default": "",
      "name": "normal",
      "spelling": "Vector3d& normal",
      "type": "Vector3d&"
    },
    {
      "default": "",
      "name": "timeOfImpact",
      "spelling": "double& timeOfImpact",
      "type": "double&"
    }
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-8748f2617a23cc6bdaf349fe"></a>

## p0

**parameter** · `s-8748f2617a23cc6bdaf349fe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L37">Original source, line 37</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const Vector3d& p0
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-c4222a1a075bcdbb01857ab8"></a>

## p1

**parameter** · `s-c4222a1a075bcdbb01857ab8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L37">Original source, line 37</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const Vector3d& p1
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-ef5ae11e6d80032e99b405cd"></a>

## radius

**parameter** · `s-ef5ae11e6d80032e99b405cd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L37">Original source, line 37</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
float radius
```

```json
{
  "type": "float"
}
```

<a id="s-cbc04e95b57c5bde0cfa61f6"></a>

## normal

**parameter** · `s-cbc04e95b57c5bde0cfa61f6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L37">Original source, line 37</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
Vector3d& normal
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-0377683a02ca9728503c5d99"></a>

## timeOfImpact

**parameter** · `s-0377683a02ca9728503c5d99`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L37">Original source, line 37</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
double& timeOfImpact
```

```json
{
  "type": "double"
}
```

<a id="s-e0782a896609d894f0a175db"></a>

## boundingRadius

**local** · `s-e0782a896609d894f0a175db`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L40">Original source, line 40</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const double boundingRadius = static_cast<double>(GetBoundingRadius()) + static_cast<double>(radius);
```

```json
{
  "initializer": "static_cast<double>(GetBoundingRadius()) + static_cast<double>(radius)",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "double"
}
```

```text
// The bounding radius + sphere radius
```

<a id="s-e94c72937b2711dd702bb973"></a>

## path

**local** · `s-e94c72937b2711dd702bb973`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L43">Original source, line 43</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto path = p1 - p0;
```

```json
{
  "initializer": "p1 - p0",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// Make a cheap check for intersection of path and bounding sphere
```

<a id="s-6336ec1f4384655c16effe19"></a>

## pathsq

**local** · `s-6336ec1f4384655c16effe19`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L44">Original source, line 44</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const double pathsq = path * path;
```

```json
{
  "initializer": "path * path",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-c7576130b0e79eb9b8ec7794"></a>

## separation

**local** · `s-c7576130b0e79eb9b8ec7794`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L45">Original source, line 45</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto separation = mNewPos - p0;
```

```json
{
  "initializer": "mNewPos - p0",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-80a017910ecd5373575fbed1"></a>

## separationEnd

**local** · `s-80a017910ecd5373575fbed1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L46">Original source, line 46</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto separationEnd = mNewPos - p1;
```

```json
{
  "initializer": "mNewPos - p1",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-95b7d285ef88b787dff39b40"></a>

## distanceToClosest

**local** · `s-95b7d285ef88b787dff39b40`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L47">Original source, line 47</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const double distanceToClosest = separation * path;
```

```json
{
  "initializer": "separation * path",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-ce7372705cb1a1006a57e117"></a>

## distsq

**local** · `s-ce7372705cb1a1006a57e117`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L58">Original source, line 58</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto distsq = pathsq * separation.LengthSq() - distanceToClosest * distanceToClosest;
```

```json
{
  "initializer": "pathsq * separation.LengthSq() - distanceToClosest * distanceToClosest",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// This is the closest point squared, there is a hit if it is smaller than radius squared
```

```text
// All the distances here are multiplied with pathsq to avoid divisions
```

<a id="s-6518f0a3a9003011bee02cf6"></a>

## sqLengthAB

**local** · `s-6518f0a3a9003011bee02cf6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L64">Original source, line 64</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const double sqLengthAB = mAB.LengthSq();
```

```json
{
  "initializer": "mAB.LengthSq()",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "double"
}
```

```text
// Now check for the actual capsule
```

```text
// First we make sure there is a cylinder.
```

<a id="s-d628ada1c7b6347a4d6c6440"></a>

## s

**local** · `s-d628ada1c7b6347a4d6c6440`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L69">Original source, line 69</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
double s = CollideTwoSpheres(p0, p1, mNewPos, mNewPos, boundingRadius);
```

```json
{
  "initializer": "CollideTwoSpheres(p0, p1, mNewPos, mNewPos, boundingRadius)",
  "role": "declaration",
  "type": "double"
}
```

```text
// We are colliding two spheres, bounding radius is the actual radius
```

<a id="s-a195286fe92a83d9130cfc72"></a>

## normalLength

**local** · `s-a195286fe92a83d9130cfc72`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L78">Original source, line 78</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto normalLength = normal.Length();
```

```json
{
  "initializer": "normal.Length()",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// Normalize, making sure we have a valid normal
```

<a id="s-1175196ac6e0bbcf1c555ce2"></a>

## comparisonRadius

**local** · `s-1175196ac6e0bbcf1c555ce2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L94">Original source, line 94</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const double comparisonRadius = static_cast<double>(radius) + static_cast<double>(mRadius);
```

```json
{
  "initializer": "static_cast<double>(radius) + static_cast<double>(mRadius)",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-8f90d4511dbdcdf4f9c12efb"></a>

## invSqLengthAB

**local** · `s-8f90d4511dbdcdf4f9c12efb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L96">Original source, line 96</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto invSqLengthAB = 1. / sqLengthAB;
```

```json
{
  "initializer": "1. / sqLengthAB",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-b91671349107453d7e2bf9ca"></a>

## lengthAB

**local** · `s-b91671349107453d7e2bf9ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L97">Original source, line 97</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto lengthAB = std::sqrt(sqLengthAB);
```

```json
{
  "initializer": "std::sqrt(sqLengthAB)",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-88a242168d7080e60fe8846e"></a>

## ao

**local** · `s-88a242168d7080e60fe8846e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L99">Original source, line 99</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto ao = p0 - mHemisphereA;
```

```json
{
  "initializer": "p0 - mHemisphereA",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// From A to center of ball at the beginning.
```

<a id="s-ad95ddcc87e2f666f0fd6803"></a>

## paraAO

**local** · `s-ad95ddcc87e2f666f0fd6803`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L100">Original source, line 100</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto paraAO = ao * mAB / lengthAB;
```

```json
{
  "initializer": "ao * mAB / lengthAB",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// The parallel part of the distance in the beginning
```

<a id="s-9131bf9e2bdbe7eeb011860c"></a>

## perpPath

**local** · `s-9131bf9e2bdbe7eeb011860c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L101">Original source, line 101</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto perpPath = path - (path * mAB) * mAB * invSqLengthAB;
```

```json
{
  "initializer": "path - (path * mAB) * mAB * invSqLengthAB",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// The component of the path perpendicular to the cylinder.
```

<a id="s-6adfdc668a5d2c5b040e5fc4"></a>

## perpAO

**local** · `s-6adfdc668a5d2c5b040e5fc4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L102">Original source, line 102</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto perpAO = ao - (ao * mAB) * mAB * invSqLengthAB;
```

```json
{
  "initializer": "ao - (ao * mAB) * mAB * invSqLengthAB",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// The perpendicular part of the start
```

<a id="s-a5e9c5d66e83017f9e989108"></a>

## c

**local** · `s-a5e9c5d66e83017f9e989108`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L105">Original source, line 105</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const double c = perpAO * perpAO - comparisonRadius * comparisonRadius;
```

```json
{
  "initializer": "perpAO * perpAO - comparisonRadius * comparisonRadius",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "double"
}
```

```text
// Start by checking for a start within the cylinder
```

<a id="s-3b0cd458e885bfcf75796244"></a>

## center

**local** · `s-3b0cd458e885bfcf75796244`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L122">Original source, line 122</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
Vector3d center = paraAO < 0.0 ? mHemisphereA : mHemisphereB;
```

```json
{
  "initializer": "paraAO < 0.0 ? mHemisphereA : mHemisphereB",
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// Find which hemisphere we are possibly colliding with
```

<a id="s-74d41969cc8663da61d3c588"></a>

## s

**local** · `s-74d41969cc8663da61d3c588`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L124">Original source, line 124</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto s = CollideTwoSpheres(p0, p1, center, center, comparisonRadius);
```

```json
{
  "initializer": "CollideTwoSpheres(p0, p1, center, center, comparisonRadius)",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-d34bd7b7083d93e9589b51bd"></a>

## a

**local** · `s-d34bd7b7083d93e9589b51bd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L143">Original source, line 143</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const double a = perpPath * perpPath;
```

```json
{
  "initializer": "perpPath * perpPath",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "double"
}
```

```text
// Find if the path intersects
```

<a id="s-01a6e72a125442371dfe8867"></a>

## b

**local** · `s-01a6e72a125442371dfe8867`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L153">Original source, line 153</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto b = 2.0 * (perpPath * perpAO);
```

```json
{
  "initializer": "2.0 * (perpPath * perpAO)",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// Check for collision with the cylinder
```

<a id="s-ccfcb184a108e385e25eade4"></a>

## s1

**local** · `s-ccfcb184a108e385e25eade4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L155">Original source, line 155</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
double s1, s2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-d93401cb22c6bbf4303aaa31"></a>

## s2

**local** · `s-d93401cb22c6bbf4303aaa31`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L155">Original source, line 155</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
double s1, s2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-fd0b7552ce2824b905b8d366"></a>

## pc

**local** · `s-fd0b7552ce2824b905b8d366`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L168">Original source, line 168</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto pc = p0 + s2 * path - mHemisphereA;
```

```json
{
  "initializer": "p0 + s2 * path - mHemisphereA",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// Find the vector from A to the point of collision
```

<a id="s-c6a63a6505756059d41e7b81"></a>

## pcHeight

**local** · `s-c6a63a6505756059d41e7b81`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L171">Original source, line 171</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto pcHeight = pc * mAB / lengthAB;
```

```json
{
  "initializer": "pc * mAB / lengthAB",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// Make sure we hit the cylinder between top and bottom
```

<a id="s-67e12130010c5481384efa18"></a>

## center

**local** · `s-67e12130010c5481384efa18`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L186">Original source, line 186</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
Vector3d center = pcHeight < 0 ? mHemisphereA : mHemisphereB;
```

```json
{
  "initializer": "pcHeight < 0 ? mHemisphereA : mHemisphereB",
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// Check for collision with the closer sphere
```

<a id="s-983ce477174ad3f349937a5c"></a>

## s

**local** · `s-983ce477174ad3f349937a5c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L188">Original source, line 188</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.cpp.md#s-f310a42b1aaa5582dad85172)

```cpp
const auto s = CollideTwoSpheres(p0, p1, center, center, comparisonRadius);
```

```json
{
  "initializer": "CollideTwoSpheres(p0, p1, center, center, comparisonRadius)",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-c9d0a4b6aa612ead0782c4b4"></a>

## Capsule::HandleCollisionNonIteratively

**method** · `s-c9d0a4b6aa612ead0782c4b4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L206">Original source, line 206</a>

```cpp
void Capsule::HandleCollisionNonIteratively(Ball* ball, Vector3d p0, Vector3d p1, double m1, Vector3d vp1)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "ball",
      "spelling": "Ball* ball",
      "type": "Ball*"
    },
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
      "name": "m1",
      "spelling": "double m1",
      "type": "double"
    },
    {
      "default": "",
      "name": "vp1",
      "spelling": "Vector3d vp1",
      "type": "Vector3d"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-8ab8ffc030714f7887bf199b"></a>

## ball

**parameter** · `s-8ab8ffc030714f7887bf199b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L206">Original source, line 206</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
Ball* ball
```

```json
{
  "type": "Ball"
}
```

<a id="s-a6f5262cd28ff549ceba0b13"></a>

## p0

**parameter** · `s-a6f5262cd28ff549ceba0b13`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L206">Original source, line 206</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
Vector3d p0
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-adc726b542b769b572e181f4"></a>

## p1

**parameter** · `s-adc726b542b769b572e181f4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L206">Original source, line 206</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
Vector3d p1
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-5d259794b8ff530506664a41"></a>

## m1

**parameter** · `s-5d259794b8ff530506664a41`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L206">Original source, line 206</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double m1
```

```json
{
  "type": "double"
}
```

<a id="s-99674b2e52af95ad2cc9f483"></a>

## vp1

**parameter** · `s-99674b2e52af95ad2cc9f483`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L206">Original source, line 206</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
Vector3d vp1
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-b377cf4ed46402c9a908a679"></a>

## rad

**local** · `s-b377cf4ed46402c9a908a679`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L208">Original source, line 208</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double rad = (double)ball->mRadius + (double)mRadius;
```

```json
{
  "initializer": "(double)ball->mRadius + (double)mRadius",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-80178d9603b23c719b1cbc54"></a>

## d

**local** · `s-80178d9603b23c719b1cbc54`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L209">Original source, line 209</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
Vector3d d = vp1;
```

```json
{
  "initializer": "vp1",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-3b9a03c81676a9da19d164c9"></a>

## AO

**local** · `s-3b9a03c81676a9da19d164c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L210">Original source, line 210</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
Vector3d AO = p0 - mHemisphereA;
```

```json
{
  "initializer": "p0 - mHemisphereA",
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// From A to the center of the ball
```

<a id="s-de8732585368a0a15409cbd2"></a>

## m

**local** · `s-de8732585368a0a15409cbd2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L211">Original source, line 211</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double m = mAB * d / (mAB * mAB);
```

```json
{
  "initializer": "mAB * d / (mAB * mAB)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-5d7bb144a92fa5a622608479"></a>

## n

**local** · `s-5d7bb144a92fa5a622608479`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L212">Original source, line 212</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double n = mAB * AO / (mAB * mAB);
```

```json
{
  "initializer": "mAB * AO / (mAB * mAB)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-5e352c75ab21c6cb3d0423fa"></a>

## Q

**local** · `s-5e352c75ab21c6cb3d0423fa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L213">Original source, line 213</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
Vector3d Q = d - (mAB * m);
```

```json
{
  "initializer": "d - (mAB * m)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f62f213e0317ab0667350857"></a>

## R

**local** · `s-f62f213e0317ab0667350857`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L214">Original source, line 214</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
Vector3d R = AO - (mAB * n);
```

```json
{
  "initializer": "AO - (mAB * n)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-1ac37bfa8a788c5da5d362ac"></a>

## a

**local** · `s-1ac37bfa8a788c5da5d362ac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L216">Original source, line 216</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double a = Q * Q;
```

```json
{
  "initializer": "Q * Q",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-507d1f24bb2d7d5ff7455543"></a>

## b

**local** · `s-507d1f24bb2d7d5ff7455543`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L217">Original source, line 217</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double b = 2.0 * (Q * R);
```

```json
{
  "initializer": "2.0 * (Q * R)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-536eb2531026859d8e689146"></a>

## c

**local** · `s-536eb2531026859d8e689146`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L218">Original source, line 218</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double c = R * R - rad * rad;
```

```json
{
  "initializer": "R * R - rad * rad",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-b990c238edc2f79540037853"></a>

## normal

**local** · `s-b990c238edc2f79540037853`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L219">Original source, line 219</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-933eab15f8bb4b59dd3ad96f"></a>

## radSq

**local** · `s-933eab15f8bb4b59dd3ad96f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L221">Original source, line 221</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double radSq = rad * rad;
```

```json
{
  "initializer": "rad * rad",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-ae4c898ca5fb8c310ed2207b"></a>

## s1

**local** · `s-ae4c898ca5fb8c310ed2207b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L223">Original source, line 223</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double s1, s2, s, timeOfImpact;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-75f7658f449e5c54aa93d2d8"></a>

## s2

**local** · `s-75f7658f449e5c54aa93d2d8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L223">Original source, line 223</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double s1, s2, s, timeOfImpact;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-d5c5af8c3229f51f25e2a317"></a>

## s

**local** · `s-d5c5af8c3229f51f25e2a317`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L223">Original source, line 223</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double s1, s2, s, timeOfImpact;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-b172511f85d084616ba92c28"></a>

## timeOfImpact

**local** · `s-b172511f85d084616ba92c28`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L223">Original source, line 223</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double s1, s2, s, timeOfImpact;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-94ab07b2a1b843fb09573a50"></a>

## s

**local** · `s-94ab07b2a1b843fb09573a50`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L231">Original source, line 231</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double s = CollideTwoSpheres( p0, p1, mHemisphereA, mHemisphereA, rad );
```

```json
{
  "initializer": "CollideTwoSpheres( p0, p1, mHemisphereA, mHemisphereA, rad )",
  "role": "declaration",
  "type": "double"
}
```

```text
// If a is zero, the ray is parallel to the cylinder axis (AB).
```

```text
// Check for collision with the A side cap.
```

<a id="s-7e83a517decc6365b43cdbdf"></a>

## abSq

**local** · `s-7e83a517decc6365b43cdbdf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L266">Original source, line 266</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double abSq = mAB.LengthSq();
```

```json
{
  "initializer": "mAB.LengthSq()",
  "role": "declaration",
  "type": "double"
}
```

```text
// We don't collide with the cylinder
```

<a id="s-7c421cdca6ddf32fe45fad64"></a>

## t

**local** · `s-7c421cdca6ddf32fe45fad64`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L269">Original source, line 269</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
const double t = ( p0 - mHemisphereA ) * mAB / abSq;
```

```json
{
  "initializer": "( p0 - mHemisphereA ) * mAB / abSq",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "double"
}
```

```text
// Are we already inside  the cylinder ? Sphere checks already determine if we are already inside the spheres.
```

<a id="s-61393b4a646aa84c58ac92fc"></a>

## proj

**local** · `s-61393b4a646aa84c58ac92fc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L272">Original source, line 272</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
const Vector3d proj = mHemisphereA + t * mAB;
```

```json
{
  "initializer": "mHemisphereA + t * mAB",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-1a3a20f09e1fdae38c2b8c30"></a>

## dist

**local** · `s-1a3a20f09e1fdae38c2b8c30`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L273">Original source, line 273</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
Vector3d dist = p0 - proj;
```

```json
{
  "initializer": "p0 - proj",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-6278665019710db6b6c9bb80"></a>

## tK1

**local** · `s-6278665019710db6b6c9bb80`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L286">Original source, line 286</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double tK1 = (s1 * m) + n;
```

```json
{
  "initializer": "(s1 * m) + n",
  "role": "declaration",
  "type": "double"
}
```

```text
// Where on the scale from 0 to 1 does the first collision occur on the cylinder from A to B
```

<a id="s-ac1d2fc6575b7be53e49af69"></a>

## tK2

**local** · `s-ac1d2fc6575b7be53e49af69`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L287">Original source, line 287</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double tK2 = (s2 * m) + n;
```

```json
{
  "initializer": "(s2 * m) + n",
  "role": "declaration",
  "type": "double"
}
```

```text
// Same for the second collision
```

<a id="s-6f71f9faa92e9b3873b434ba"></a>

## s

**local** · `s-6f71f9faa92e9b3873b434ba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L292">Original source, line 292</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double s = CollideTwoSpheres( p0, p1, mHemisphereA, mHemisphereA, rad );
```

```json
{
  "initializer": "CollideTwoSpheres( p0, p1, mHemisphereA, mHemisphereA, rad )",
  "role": "declaration",
  "type": "double"
}
```

```text
// Check for collision with the A side cap.
```

<a id="s-edb6310c228b662b4683ccb9"></a>

## s

**local** · `s-edb6310c228b662b4683ccb9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L302">Original source, line 302</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double s = CollideTwoSpheres( p0, p1, mHemisphereB, mHemisphereB, rad );
```

```json
{
  "initializer": "CollideTwoSpheres( p0, p1, mHemisphereB, mHemisphereB, rad )",
  "role": "declaration",
  "type": "double"
}
```

```text
// Check for collision with the B side cap.
```

<a id="s-0664e7871fa9e8c456e11ba8"></a>

## projAbAo

**local** · `s-0664e7871fa9e8c456e11ba8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L314">Original source, line 314</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
Vector3d projAbAo = (AO * mAB / (mAB.LengthSq())) * mAB;
```

```json
{
  "initializer": "(AO * mAB / (mAB.LengthSq())) * mAB",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-7fe2ed4c6de3cad2bce9e328"></a>

## s

**local** · `s-7fe2ed4c6de3cad2bce9e328`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L327">Original source, line 327</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double s = CollideTwoSpheres( p0, p1, mHemisphereA, mHemisphereA, rad );
```

```json
{
  "initializer": "CollideTwoSpheres( p0, p1, mHemisphereA, mHemisphereA, rad )",
  "role": "declaration",
  "type": "double"
}
```

```text
// Check for collision with the A side cap.
```

<a id="s-5d025e18b7c536d3e28130cd"></a>

## s

**local** · `s-5d025e18b7c536d3e28130cd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L338">Original source, line 338</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
double s = CollideTwoSpheres( p0, p1, mHemisphereB, mHemisphereB, rad );
```

```json
{
  "initializer": "CollideTwoSpheres( p0, p1, mHemisphereB, mHemisphereB, rad )",
  "role": "declaration",
  "type": "double"
}
```

```text
// Check for collision with the B side cap.
```

<a id="s-05beb3dd7d7db54627dc752a"></a>

## projAbAo

**local** · `s-05beb3dd7d7db54627dc752a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L350">Original source, line 350</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.cpp.md#s-c9d0a4b6aa612ead0782c4b4)

```cpp
Vector3d projAbAo = (AO * mAB / (mAB.LengthSq())) * mAB;
```

```json
{
  "initializer": "(AO * mAB / (mAB.LengthSq())) * mAB",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-82014a56335dd58e03dfb872"></a>

## Capsule::CollideWithBall

**method** · `s-82014a56335dd58e03dfb872`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L365">Original source, line 365</a>

```cpp
void Capsule::CollideWithBall(Ball* ball)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "ball",
      "spelling": "Ball* ball",
      "type": "Ball*"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-83e0f3f1d624e6990aed6bcc"></a>

## ball

**parameter** · `s-83e0f3f1d624e6990aed6bcc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L365">Original source, line 365</a>

Enclosing declaration: [Capsule::CollideWithBall](Capsule.cpp.md#s-82014a56335dd58e03dfb872)

```cpp
Ball* ball
```

```json
{
  "type": "Ball"
}
```

<a id="s-44f734e1905f04e82f996653"></a>

## p0

**local** · `s-44f734e1905f04e82f996653`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L371">Original source, line 371</a>

Enclosing declaration: [Capsule::CollideWithBall](Capsule.cpp.md#s-82014a56335dd58e03dfb872)

```cpp
Vector3d p0, p1, vp1;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-31e03473becb391222300a3a"></a>

## p1

**local** · `s-31e03473becb391222300a3a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L371">Original source, line 371</a>

Enclosing declaration: [Capsule::CollideWithBall](Capsule.cpp.md#s-82014a56335dd58e03dfb872)

```cpp
Vector3d p0, p1, vp1;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-352d4bbb5dc9ce2147dc8d86"></a>

## vp1

**local** · `s-352d4bbb5dc9ce2147dc8d86`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L371">Original source, line 371</a>

Enclosing declaration: [Capsule::CollideWithBall](Capsule.cpp.md#s-82014a56335dd58e03dfb872)

```cpp
Vector3d p0, p1, vp1;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-5d66334db42f9a6234b5fa79"></a>

## m1

**local** · `s-5d66334db42f9a6234b5fa79`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L372">Original source, line 372</a>

Enclosing declaration: [Capsule::CollideWithBall](Capsule.cpp.md#s-82014a56335dd58e03dfb872)

```cpp
double m1 = ball->mMass * ball->mAgility;
```

```json
{
  "initializer": "ball->mMass * ball->mAgility",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-dd5a6a3ac4f20420eacd1195"></a>

## normal

**local** · `s-dd5a6a3ac4f20420eacd1195`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L383">Original source, line 383</a>

Enclosing declaration: [Capsule::CollideWithBall](Capsule.cpp.md#s-82014a56335dd58e03dfb872)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// Calculate the normal
```

<a id="s-8e6b4f71dff131b4f8716ebf"></a>

## timeOfImpact

**local** · `s-8e6b4f71dff131b4f8716ebf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L384">Original source, line 384</a>

Enclosing declaration: [Capsule::CollideWithBall](Capsule.cpp.md#s-82014a56335dd58e03dfb872)

```cpp
double timeOfImpact;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-6ee0ff0cd1e9bafb15c88d66"></a>

## Capsule::ReactToCollision

**method** · `s-6ee0ff0cd1e9bafb15c88d66`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L395">Original source, line 395</a>

```cpp
void Capsule::ReactToCollision(Ball* ball, Vector3d& ballPosition, Vector3d& ballVelocity, double m1, Vector3d& normal, double timeOfImpact)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "ball",
      "spelling": "Ball* ball",
      "type": "Ball*"
    },
    {
      "default": "",
      "name": "ballPosition",
      "spelling": "Vector3d& ballPosition",
      "type": "Vector3d&"
    },
    {
      "default": "",
      "name": "ballVelocity",
      "spelling": "Vector3d& ballVelocity",
      "type": "Vector3d&"
    },
    {
      "default": "",
      "name": "m1",
      "spelling": "double m1",
      "type": "double"
    },
    {
      "default": "",
      "name": "normal",
      "spelling": "Vector3d& normal",
      "type": "Vector3d&"
    },
    {
      "default": "",
      "name": "timeOfImpact",
      "spelling": "double timeOfImpact",
      "type": "double"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-2adcfbb327edbe8f20c38563"></a>

## ball

**parameter** · `s-2adcfbb327edbe8f20c38563`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L395">Original source, line 395</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.cpp.md#s-6ee0ff0cd1e9bafb15c88d66)

```cpp
Ball* ball
```

```json
{
  "type": "Ball"
}
```

<a id="s-36ded613f78c96a617076e5d"></a>

## ballPosition

**parameter** · `s-36ded613f78c96a617076e5d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L395">Original source, line 395</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.cpp.md#s-6ee0ff0cd1e9bafb15c88d66)

```cpp
Vector3d& ballPosition
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-57c1489fc06b79611a4337e4"></a>

## ballVelocity

**parameter** · `s-57c1489fc06b79611a4337e4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L395">Original source, line 395</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.cpp.md#s-6ee0ff0cd1e9bafb15c88d66)

```cpp
Vector3d& ballVelocity
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-0a44ea93eae38c85569a7ce4"></a>

## m1

**parameter** · `s-0a44ea93eae38c85569a7ce4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L395">Original source, line 395</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.cpp.md#s-6ee0ff0cd1e9bafb15c88d66)

```cpp
double m1
```

```json
{
  "type": "double"
}
```

<a id="s-43a7c9e2049aa7801631056d"></a>

## normal

**parameter** · `s-43a7c9e2049aa7801631056d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L395">Original source, line 395</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.cpp.md#s-6ee0ff0cd1e9bafb15c88d66)

```cpp
Vector3d& normal
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-bdfad3f5c01291031691e56a"></a>

## timeOfImpact

**parameter** · `s-bdfad3f5c01291031691e56a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L395">Original source, line 395</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.cpp.md#s-6ee0ff0cd1e9bafb15c88d66)

```cpp
double timeOfImpact
```

```json
{
  "type": "double"
}
```

<a id="s-537cc0452bf79f279b726957"></a>

## centerDistance

**local** · `s-537cc0452bf79f279b726957`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L401">Original source, line 401</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.cpp.md#s-6ee0ff0cd1e9bafb15c88d66)

```cpp
double centerDistance = normal.Length();
```

```json
{
  "initializer": "normal.Length()",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-e377b62baa988f7cab0ff377"></a>

## acceleration

**local** · `s-e377b62baa988f7cab0ff377`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L403">Original source, line 403</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.cpp.md#s-6ee0ff0cd1e9bafb15c88d66)

```cpp
Vector3d acceleration;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f00f9c870d3ef8b56d979f38"></a>

## normalComp

**local** · `s-f00f9c870d3ef8b56d979f38`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L404">Original source, line 404</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.cpp.md#s-6ee0ff0cd1e9bafb15c88d66)

```cpp
double normalComp = ball->mLastG*normal;
```

```json
{
  "initializer": "ball->mLastG*normal",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-8994d34081aa2a7b03bb11e9"></a>

## v1

**local** · `s-8994d34081aa2a7b03bb11e9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L415">Original source, line 415</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.cpp.md#s-6ee0ff0cd1e9bafb15c88d66)

```cpp
double v1 = ballVelocity * normal;
```

```json
{
  "initializer": "ballVelocity * normal",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-098e7e1acbd787ba7eaf3970"></a>

## k

**local** · `s-098e7e1acbd787ba7eaf3970`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L420">Original source, line 420</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.cpp.md#s-6ee0ff0cd1e9bafb15c88d66)

```cpp
double k = mPark->mFriction;
```

```json
{
  "initializer": "mPark->mFriction",
  "role": "declaration",
  "type": "double"
}
```

```text
// In order to get there, my acceleration needs to be:
```

<a id="s-6f2bdd06a5a56f4ab825bf42"></a>

## tmp

**local** · `s-6f2bdd06a5a56f4ab825bf42`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L426">Original source, line 426</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.cpp.md#s-6ee0ff0cd1e9bafb15c88d66)

```cpp
double tmp = 1.0 / (m1 + mPark->dt*mPark->mFriction);
```

```json
{
  "initializer": "1.0 / (m1 + mPark->dt*mPark->mFriction)",
  "role": "declaration",
  "type": "double"
}
```

```text
// Calculate the acceleration
```

<a id="s-1d6bc54c6c0912ffbc3123c7"></a>

## dist

**local** · `s-1d6bc54c6c0912ffbc3123c7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L427">Original source, line 427</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.cpp.md#s-6ee0ff0cd1e9bafb15c88d66)

```cpp
double dist = (double)mRadius + (double)ball->mRadius - centerDistance + 1.0;
```

```json
{
  "initializer": "(double)mRadius + (double)ball->mRadius - centerDistance + 1.0",
  "role": "declaration",
  "type": "double"
}
```

```text
// The distance that we need to move the ball to get it out.
```

<a id="s-dfa61675bd52e02188cfc679"></a>

## lastC

**local** · `s-dfa61675bd52e02188cfc679`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L430">Original source, line 430</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.cpp.md#s-6ee0ff0cd1e9bafb15c88d66)

```cpp
Vector3d lastC = 0.85 * acceleration;
```

```json
{
  "initializer": "0.85 * acceleration",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-38407f5cda0ae8a9ccab158b"></a>

## Capsule::InsertInBoxes

**method** · `s-38407f5cda0ae8a9ccab158b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L449">Original source, line 449</a>

```cpp
void Capsule::InsertInBoxes(Box* box1, Box* top, long newBubbleId)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "box1",
      "spelling": "Box* box1",
      "type": "Box*"
    },
    {
      "default": "",
      "name": "top",
      "spelling": "Box* top",
      "type": "Box*"
    },
    {
      "default": "",
      "name": "newBubbleId",
      "spelling": "long newBubbleId",
      "type": "long"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-c2f51ea4f2cb0ca69ac86520"></a>

## box1

**parameter** · `s-c2f51ea4f2cb0ca69ac86520`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L449">Original source, line 449</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.cpp.md#s-38407f5cda0ae8a9ccab158b)

```cpp
Box* box1
```

```json
{
  "type": "Box"
}
```

<a id="s-b4ad6a7c4acf8fdae652dbbd"></a>

## top

**parameter** · `s-b4ad6a7c4acf8fdae652dbbd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L449">Original source, line 449</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.cpp.md#s-38407f5cda0ae8a9ccab158b)

```cpp
Box* top
```

```json
{
  "type": "Box"
}
```

<a id="s-55a5df9db25c387493b3783f"></a>

## newBubbleId

**parameter** · `s-55a5df9db25c387493b3783f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L449">Original source, line 449</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.cpp.md#s-38407f5cda0ae8a9ccab158b)

```cpp
long newBubbleId
```

```json
{
  "type": "long"
}
```

<a id="s-a49081b8168048f07d066de5"></a>

## box2

**local** · `s-a49081b8168048f07d066de5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L451">Original source, line 451</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.cpp.md#s-38407f5cda0ae8a9ccab158b)

```cpp
Box *box2;
```

```json
{
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-7fb379ec3758b5e67cc27f5f"></a>

## boxA

**local** · `s-7fb379ec3758b5e67cc27f5f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L476">Original source, line 476</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.cpp.md#s-38407f5cda0ae8a9ccab158b)

```cpp
Box* boxA = mPark->mPartition->GetBox(mRadius, mHemisphereA);
```

```json
{
  "initializer": "mPark->mPartition->GetBox(mRadius, mHemisphereA)",
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-6c6d28de77391673ff049f8f"></a>

## ix

**local** · `s-6c6d28de77391673ff049f8f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L478">Original source, line 478</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.cpp.md#s-38407f5cda0ae8a9ccab158b)

```cpp
int64_t ix, iy, iz;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-a054034dcd08df3202dc0501"></a>

## iy

**local** · `s-a054034dcd08df3202dc0501`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L478">Original source, line 478</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.cpp.md#s-38407f5cda0ae8a9ccab158b)

```cpp
int64_t ix, iy, iz;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-6f4fe07ac91b01f920098584"></a>

## iz

**local** · `s-6f4fe07ac91b01f920098584`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L478">Original source, line 478</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.cpp.md#s-38407f5cda0ae8a9ccab158b)

```cpp
int64_t ix, iy, iz;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-096b46f483f38d4cb900868e"></a>

## level

**local** · `s-096b46f483f38d4cb900868e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L481">Original source, line 481</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.cpp.md#s-38407f5cda0ae8a9ccab158b)

```cpp
long level = boxA->mLevel;
```

```json
{
  "initializer": "boxA->mLevel",
  "role": "declaration",
  "type": "long"
}
```

<a id="s-b4c60059f0f589d7c892ae8a"></a>

## q

**local** · `s-b4c60059f0f589d7c892ae8a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L493">Original source, line 493</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.cpp.md#s-38407f5cda0ae8a9ccab158b)

```cpp
int q;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

```text
// Here we determine which neighbouring boxes the ball might overlap, and insert accordingly
```

<a id="s-1f7a001a9153d394e147a32f"></a>

## mod

**local** · `s-1f7a001a9153d394e147a32f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L494">Original source, line 494</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.cpp.md#s-38407f5cda0ae8a9ccab158b)

```cpp
short mod[3];
```

```json
{
  "role": "declaration",
  "type": "short"
}
```

<a id="s-d72a44d542a2cb98ca936c1c"></a>

## interpolatedPos

**local** · `s-d72a44d542a2cb98ca936c1c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L495">Original source, line 495</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.cpp.md#s-38407f5cda0ae8a9ccab158b)

```cpp
Vector3d interpolatedPos = mHemisphereA;
```

```json
{
  "initializer": "mHemisphereA",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-5ae0ce4bbc9de2c9850bbd81"></a>

## direction

**local** · `s-5ae0ce4bbc9de2c9850bbd81`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L496">Original source, line 496</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.cpp.md#s-38407f5cda0ae8a9ccab158b)

```cpp
Vector3d direction = mHemisphereB - mHemisphereA;
```

```json
{
  "initializer": "mHemisphereB - mHemisphereA",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-36685d982ff3a1450a907176"></a>

## length

**local** · `s-36685d982ff3a1450a907176`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.cpp#L497">Original source, line 497</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.cpp.md#s-38407f5cda0ae8a9ccab158b)

```cpp
float length = (float)direction.Length();
```

```json
{
  "initializer": "(float)direction.Length()",
  "role": "declaration",
  "type": "float"
}
```
