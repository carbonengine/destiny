# src/BoxShape.cpp

Source SHA-256: `56355ed5b93e83e7c02137f3b4eb6d3e305c24451c684a692297cd4a48c19535`

[Catalog](../../index.md)

<a id="s-db1277883a24e1b5a014c6b4"></a>

## "StdAfx.h"

**include** · `s-db1277883a24e1b5a014c6b4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-2c0ee360afa4be53fb220429"></a>

## "BoxShape.h"

**include** · `s-2c0ee360afa4be53fb220429`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L4">Original source, line 4</a>

```cpp
#include "BoxShape.h"
```

<a id="s-ac914e7e31dd4e86917a13cf"></a>

## "Collision.h"

**include** · `s-ac914e7e31dd4e86917a13cf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L5">Original source, line 5</a>

```cpp
#include "Collision.h"
```

<a id="s-6f86fa038bd69f238a36d911"></a>

## \<array\>

**include** · `s-6f86fa038bd69f238a36d911`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L6">Original source, line 6</a>

```cpp
#include <array>
```

<a id="s-7e4a2975e344fd760a605a9a"></a>

## RectangleShape::RectangleShape

**constructor** · `s-7e4a2975e344fd760a605a9a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L8">Original source, line 8</a>

```cpp
RectangleShape::RectangleShape(Vector3d a, Vector3d b, Vector3d c, Vector3d d)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "a",
      "spelling": "Vector3d a",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "b",
      "spelling": "Vector3d b",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "c",
      "spelling": "Vector3d c",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "d",
      "spelling": "Vector3d d",
      "type": "Vector3d"
    }
  ],
  "role": "definition"
}
```

<a id="s-5ae1689380a0e9c0ff70faff"></a>

## a

**parameter** · `s-5ae1689380a0e9c0ff70faff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L8">Original source, line 8</a>

Enclosing declaration: [RectangleShape::RectangleShape](BoxShape.cpp.md#s-7e4a2975e344fd760a605a9a)

```cpp
Vector3d a
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-cfc2ba1e8b3f9f25cc86e490"></a>

## b

**parameter** · `s-cfc2ba1e8b3f9f25cc86e490`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L8">Original source, line 8</a>

Enclosing declaration: [RectangleShape::RectangleShape](BoxShape.cpp.md#s-7e4a2975e344fd760a605a9a)

```cpp
Vector3d b
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-967887974abe8e2f6e5ab883"></a>

## c

**parameter** · `s-967887974abe8e2f6e5ab883`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L8">Original source, line 8</a>

Enclosing declaration: [RectangleShape::RectangleShape](BoxShape.cpp.md#s-7e4a2975e344fd760a605a9a)

```cpp
Vector3d c
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-9058c3e1a35b1bf13a3707cf"></a>

## d

**parameter** · `s-9058c3e1a35b1bf13a3707cf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L8">Original source, line 8</a>

Enclosing declaration: [RectangleShape::RectangleShape](BoxShape.cpp.md#s-7e4a2975e344fd760a605a9a)

```cpp
Vector3d d
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-ee9b7a7e51ed36e42f9cff0c"></a>

## ab

**local** · `s-ee9b7a7e51ed36e42f9cff0c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L15">Original source, line 15</a>

Enclosing declaration: [RectangleShape::RectangleShape](BoxShape.cpp.md#s-7e4a2975e344fd760a605a9a)

```cpp
Vector3d ab = b - a;
```

```json
{
  "initializer": "b - a",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-59fe3abae4430db5b96c090b"></a>

## ac

**local** · `s-59fe3abae4430db5b96c090b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L16">Original source, line 16</a>

Enclosing declaration: [RectangleShape::RectangleShape](BoxShape.cpp.md#s-7e4a2975e344fd760a605a9a)

```cpp
Vector3d ac = c - a;
```

```json
{
  "initializer": "c - a",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-6ac67b2b6c47f82772fc154c"></a>

## RectangleShape::CollideWithSphere

**method** · `s-6ac67b2b6c47f82772fc154c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L20">Original source, line 20</a>

```cpp
bool RectangleShape::CollideWithSphere(Vector3d spherePosition, double sphereRadius, Vector3d sphereVelocity, Vector3d & collisionPoint, double & collisionTime, Vector3d& normal)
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
      "spelling": "Vector3d& normal",
      "type": "Vector3d&"
    }
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-74a8722d6b292dceee46a0cf"></a>

## spherePosition

**parameter** · `s-74a8722d6b292dceee46a0cf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L20">Original source, line 20</a>

Enclosing declaration: [RectangleShape::CollideWithSphere](BoxShape.cpp.md#s-6ac67b2b6c47f82772fc154c)

```cpp
Vector3d spherePosition
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-96dd8a9f0813e4bc341fa239"></a>

## sphereRadius

**parameter** · `s-96dd8a9f0813e4bc341fa239`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L20">Original source, line 20</a>

Enclosing declaration: [RectangleShape::CollideWithSphere](BoxShape.cpp.md#s-6ac67b2b6c47f82772fc154c)

```cpp
double sphereRadius
```

```json
{
  "type": "double"
}
```

<a id="s-b5c380be908d06daf22fe4d6"></a>

## sphereVelocity

**parameter** · `s-b5c380be908d06daf22fe4d6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L20">Original source, line 20</a>

Enclosing declaration: [RectangleShape::CollideWithSphere](BoxShape.cpp.md#s-6ac67b2b6c47f82772fc154c)

```cpp
Vector3d sphereVelocity
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-f20a89df42eee1f85e62756e"></a>

## collisionPoint

**parameter** · `s-f20a89df42eee1f85e62756e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L20">Original source, line 20</a>

Enclosing declaration: [RectangleShape::CollideWithSphere](BoxShape.cpp.md#s-6ac67b2b6c47f82772fc154c)

```cpp
Vector3d & collisionPoint
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-44ed2243ba02d8de2f09d0bb"></a>

## collisionTime

**parameter** · `s-44ed2243ba02d8de2f09d0bb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L20">Original source, line 20</a>

Enclosing declaration: [RectangleShape::CollideWithSphere](BoxShape.cpp.md#s-6ac67b2b6c47f82772fc154c)

```cpp
double & collisionTime
```

```json
{
  "type": "double"
}
```

<a id="s-6b1b55cfbddb4f3302d2b5c3"></a>

## normal

**parameter** · `s-6b1b55cfbddb4f3302d2b5c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L20">Original source, line 20</a>

Enclosing declaration: [RectangleShape::CollideWithSphere](BoxShape.cpp.md#s-6ac67b2b6c47f82772fc154c)

```cpp
Vector3d& normal
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-74b73419ccc8c259c0b900ef"></a>

## pa

**local** · `s-74b73419ccc8c259c0b900ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L22">Original source, line 22</a>

Enclosing declaration: [RectangleShape::CollideWithSphere](BoxShape.cpp.md#s-6ac67b2b6c47f82772fc154c)

```cpp
Vector3d pa = m_a - spherePosition;
```

```json
{
  "initializer": "m_a - spherePosition",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-7bb47fd446d2a4e6addaa302"></a>

## pc

**local** · `s-7bb47fd446d2a4e6addaa302`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L23">Original source, line 23</a>

Enclosing declaration: [RectangleShape::CollideWithSphere](BoxShape.cpp.md#s-6ac67b2b6c47f82772fc154c)

```cpp
Vector3d pc = m_c - spherePosition;
```

```json
{
  "initializer": "m_c - spherePosition",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-4a441d97cb06b94fc2afcc32"></a>

## m

**local** · `s-4a441d97cb06b94fc2afcc32`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L24">Original source, line 24</a>

Enclosing declaration: [RectangleShape::CollideWithSphere](BoxShape.cpp.md#s-6ac67b2b6c47f82772fc154c)

```cpp
Vector3d m = pc.Cross(pa);
```

```json
{
  "initializer": "pc.Cross(pa)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-a832a31902a7905fec381df1"></a>

## v

**local** · `s-a832a31902a7905fec381df1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L25">Original source, line 25</a>

Enclosing declaration: [RectangleShape::CollideWithSphere](BoxShape.cpp.md#s-6ac67b2b6c47f82772fc154c)

```cpp
double v = sphereVelocity * m;
```

```json
{
  "initializer": "sphereVelocity * m",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-72d6fa0b663acd08da1a6694"></a>

## triangle

**ambiguous\_declaration** · `s-72d6fa0b663acd08da1a6694`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L26">Original source, line 26</a>

Enclosing declaration: [RectangleShape::CollideWithSphere](BoxShape.cpp.md#s-6ac67b2b6c47f82772fc154c)

```cpp
Triangle triangle(m_a, m_c, m_d);
```

```json
{
  "classification": "function_or_direct_initializer_unresolved",
  "parenthesized_spelling": "(m_a, m_c, m_d)",
  "role": "declaration",
  "type": "Triangle"
}
```

<a id="s-68406e547ade88e49bef79c9"></a>

## BoxShape::BoxShape

**constructor** · `s-68406e547ade88e49bef79c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L34">Original source, line 34</a>

```cpp
BoxShape::BoxShape(Vector3d corner, Vector3d localX, Vector3d localY, Vector3d localZ)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "corner",
      "spelling": "Vector3d corner",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "localX",
      "spelling": "Vector3d localX",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "localY",
      "spelling": "Vector3d localY",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "localZ",
      "spelling": "Vector3d localZ",
      "type": "Vector3d"
    }
  ],
  "role": "definition"
}
```

<a id="s-1e4f00710e5e075bdacf97ee"></a>

## corner

**parameter** · `s-1e4f00710e5e075bdacf97ee`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L34">Original source, line 34</a>

Enclosing declaration: [BoxShape::BoxShape](BoxShape.cpp.md#s-68406e547ade88e49bef79c9)

```cpp
Vector3d corner
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-210f536aa09d56e452a557e5"></a>

## localX

**parameter** · `s-210f536aa09d56e452a557e5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L34">Original source, line 34</a>

Enclosing declaration: [BoxShape::BoxShape](BoxShape.cpp.md#s-68406e547ade88e49bef79c9)

```cpp
Vector3d localX
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-9e7493afa9800bbde43ee0e5"></a>

## localY

**parameter** · `s-9e7493afa9800bbde43ee0e5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L34">Original source, line 34</a>

Enclosing declaration: [BoxShape::BoxShape](BoxShape.cpp.md#s-68406e547ade88e49bef79c9)

```cpp
Vector3d localY
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-67f2d3e91606d99c2bf6754f"></a>

## localZ

**parameter** · `s-67f2d3e91606d99c2bf6754f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L34">Original source, line 34</a>

Enclosing declaration: [BoxShape::BoxShape](BoxShape.cpp.md#s-68406e547ade88e49bef79c9)

```cpp
Vector3d localZ
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-9c42d1abe5fb94762d8e0010"></a>

## BoxShape::GetClosestCornerToPoint

**method** · `s-9c42d1abe5fb94762d8e0010`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L58">Original source, line 58</a>

```cpp
BoxCorner BoxShape::GetClosestCornerToPoint(Vector3d p)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "p",
      "spelling": "Vector3d p",
      "type": "Vector3d"
    }
  ],
  "role": "definition",
  "type": "BoxCorner"
}
```

<a id="s-e86e97a2117358e2c73ec128"></a>

## p

**parameter** · `s-e86e97a2117358e2c73ec128`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L58">Original source, line 58</a>

Enclosing declaration: [BoxShape::GetClosestCornerToPoint](BoxShape.cpp.md#s-9c42d1abe5fb94762d8e0010)

```cpp
Vector3d p
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-4bd51d12184e2d48b7ababeb"></a>

## closestCorner

**local** · `s-4bd51d12184e2d48b7ababeb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L60">Original source, line 60</a>

Enclosing declaration: [BoxShape::GetClosestCornerToPoint](BoxShape.cpp.md#s-9c42d1abe5fb94762d8e0010)

```cpp
BoxCorner closestCorner = CORNER_A;
```

```json
{
  "initializer": "CORNER_A",
  "role": "declaration",
  "type": "BoxCorner"
}
```

<a id="s-dc9b8748881eb36ddd090aa6"></a>

## distSq

**local** · `s-dc9b8748881eb36ddd090aa6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L61">Original source, line 61</a>

Enclosing declaration: [BoxShape::GetClosestCornerToPoint](BoxShape.cpp.md#s-9c42d1abe5fb94762d8e0010)

```cpp
double distSq;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-017149ec6355256e498bd886"></a>

## minDistSq

**local** · `s-017149ec6355256e498bd886`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L62">Original source, line 62</a>

Enclosing declaration: [BoxShape::GetClosestCornerToPoint](BoxShape.cpp.md#s-9c42d1abe5fb94762d8e0010)

```cpp
double minDistSq;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-1d389977ae0956611630224b"></a>

## i

**local** · `s-1d389977ae0956611630224b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L64">Original source, line 64</a>

Enclosing declaration: [BoxShape::GetClosestCornerToPoint](BoxShape.cpp.md#s-9c42d1abe5fb94762d8e0010)

```cpp
int i = CORNER_B;
```

```json
{
  "initializer": "CORNER_B",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-6bb6449edafdc522fe64b216"></a>

## BoxShape::GetClosestPointOnBox

**method** · `s-6bb6449edafdc522fe64b216`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L77">Original source, line 77</a>

```cpp
Vector3d BoxShape::GetClosestPointOnBox(Vector3d p)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "p",
      "spelling": "Vector3d p",
      "type": "Vector3d"
    }
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-04c459118ecbb39dfca97d6b"></a>

## p

**parameter** · `s-04c459118ecbb39dfca97d6b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L77">Original source, line 77</a>

Enclosing declaration: [BoxShape::GetClosestPointOnBox](BoxShape.cpp.md#s-6bb6449edafdc522fe64b216)

```cpp
Vector3d p
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-2b8c8d885f7652f04f5b6927"></a>

## q

**local** · `s-2b8c8d885f7652f04f5b6927`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L79">Original source, line 79</a>

Enclosing declaration: [BoxShape::GetClosestPointOnBox](BoxShape.cpp.md#s-6bb6449edafdc522fe64b216)

```cpp
Vector3d q = GetCenter();
```

```json
{
  "initializer": "GetCenter()",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-ca060856c5617cec9aee3a35"></a>

## d

**local** · `s-ca060856c5617cec9aee3a35`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L80">Original source, line 80</a>

Enclosing declaration: [BoxShape::GetClosestPointOnBox](BoxShape.cpp.md#s-6bb6449edafdc522fe64b216)

```cpp
Vector3d d = p - q;
```

```json
{
  "initializer": "p - q",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f280693c1731f42c84713a87"></a>

## xHalfLength

**local** · `s-f280693c1731f42c84713a87`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L82">Original source, line 82</a>

Enclosing declaration: [BoxShape::GetClosestPointOnBox](BoxShape.cpp.md#s-6bb6449edafdc522fe64b216)

```cpp
double xHalfLength = m_localX.Length() / 2.0;
```

```json
{
  "initializer": "m_localX.Length() / 2.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-486fe3f5b21d3b9f318d2900"></a>

## yHalfLength

**local** · `s-486fe3f5b21d3b9f318d2900`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L83">Original source, line 83</a>

Enclosing declaration: [BoxShape::GetClosestPointOnBox](BoxShape.cpp.md#s-6bb6449edafdc522fe64b216)

```cpp
double yHalfLength = m_localY.Length() / 2.0;
```

```json
{
  "initializer": "m_localY.Length() / 2.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-847b0ba8158079de378c8ba8"></a>

## zHalfLength

**local** · `s-847b0ba8158079de378c8ba8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L84">Original source, line 84</a>

Enclosing declaration: [BoxShape::GetClosestPointOnBox](BoxShape.cpp.md#s-6bb6449edafdc522fe64b216)

```cpp
double zHalfLength = m_localZ.Length() / 2.0;
```

```json
{
  "initializer": "m_localZ.Length() / 2.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-d746896581e19b6d6f0954ff"></a>

## x

**local** · `s-d746896581e19b6d6f0954ff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L86">Original source, line 86</a>

Enclosing declaration: [BoxShape::GetClosestPointOnBox](BoxShape.cpp.md#s-6bb6449edafdc522fe64b216)

```cpp
Vector3d x = m_localX;
```

```json
{
  "initializer": "m_localX",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f5347665a32da8cb7650227c"></a>

## y

**local** · `s-f5347665a32da8cb7650227c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L87">Original source, line 87</a>

Enclosing declaration: [BoxShape::GetClosestPointOnBox](BoxShape.cpp.md#s-6bb6449edafdc522fe64b216)

```cpp
Vector3d y = m_localY;
```

```json
{
  "initializer": "m_localY",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-775eacbc480832c1c52feb8c"></a>

## z

**local** · `s-775eacbc480832c1c52feb8c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L88">Original source, line 88</a>

Enclosing declaration: [BoxShape::GetClosestPointOnBox](BoxShape.cpp.md#s-6bb6449edafdc522fe64b216)

```cpp
Vector3d z = m_localZ;
```

```json
{
  "initializer": "m_localZ",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-1f54d15c93fe1359ed52beea"></a>

## dist

**local** · `s-1f54d15c93fe1359ed52beea`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L93">Original source, line 93</a>

Enclosing declaration: [BoxShape::GetClosestPointOnBox](BoxShape.cpp.md#s-6bb6449edafdc522fe64b216)

```cpp
double dist = d * x;
```

```json
{
  "initializer": "d * x",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-d829d132e09b5268bdc13c86"></a>

## BoxShape::RayIntersect

**method** · `s-d829d132e09b5268bdc13c86`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L128">Original source, line 128</a>

```cpp
bool BoxShape::RayIntersect(const Vector3d origin, const Vector3d ray, BoxSide& side1, double& d1, BoxSide& side2, double& d2)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "origin",
      "spelling": "const Vector3d origin",
      "type": "const Vector3d"
    },
    {
      "default": "",
      "name": "ray",
      "spelling": "const Vector3d ray",
      "type": "const Vector3d"
    },
    {
      "default": "",
      "name": "side1",
      "spelling": "BoxSide& side1",
      "type": "BoxSide&"
    },
    {
      "default": "",
      "name": "d1",
      "spelling": "double& d1",
      "type": "double&"
    },
    {
      "default": "",
      "name": "side2",
      "spelling": "BoxSide& side2",
      "type": "BoxSide&"
    },
    {
      "default": "",
      "name": "d2",
      "spelling": "double& d2",
      "type": "double&"
    }
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-082a817a2781872301e682d4"></a>

## origin

**parameter** · `s-082a817a2781872301e682d4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L128">Original source, line 128</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
const Vector3d origin
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-057ff1a075086916badc83c8"></a>

## ray

**parameter** · `s-057ff1a075086916badc83c8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L128">Original source, line 128</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
const Vector3d ray
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-134b1d7ad70735ff522435c9"></a>

## side1

**parameter** · `s-134b1d7ad70735ff522435c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L128">Original source, line 128</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
BoxSide& side1
```

```json
{
  "type": "BoxSide"
}
```

<a id="s-47660dd3128cff54945667c3"></a>

## d1

**parameter** · `s-47660dd3128cff54945667c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L128">Original source, line 128</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
double& d1
```

```json
{
  "type": "double"
}
```

<a id="s-e0afd906f39648bfc82f10f9"></a>

## side2

**parameter** · `s-e0afd906f39648bfc82f10f9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L128">Original source, line 128</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
BoxSide& side2
```

```json
{
  "type": "BoxSide"
}
```

<a id="s-c5a52294fb5799e4b15c5026"></a>

## d2

**parameter** · `s-c5a52294fb5799e4b15c5026`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L128">Original source, line 128</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
double& d2
```

```json
{
  "type": "double"
}
```

<a id="s-3fb3ac14c88d0c0d93a407d8"></a>

## boxVectors

**local** · `s-3fb3ac14c88d0c0d93a407d8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L135">Original source, line 135</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
const std::array<const Vector3d, 3> boxVectors = { m_localX, m_localY, m_localZ };
```

```json
{
  "initializer": "{ m_localX, m_localY, m_localZ }",
  "qualifiers": [
    "const",
    "const"
  ],
  "role": "declaration",
  "type": "std::array<const Vector3d, 3>"
}
```

```text
//Use the three slabs method of Kay and Kajiya (1986)
```

```text
//http://what-when-how.com/advanced-methods-in-computer-graphics/collision-detection-advanced-methods-in-computer-graphics-part-3/
```

```text
//Basically find the "times" the ray is between the 6 planes defining the box, making sure they intersect
```

```text
//Use some vectors to simplify the algorithm
```

<a id="s-50d0e113f31b32e899366662"></a>

## tmin

**local** · `s-50d0e113f31b32e899366662`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L136">Original source, line 136</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
std::array<double, 3> tmin;
```

```json
{
  "role": "declaration",
  "type": "std::array<double, 3>"
}
```

<a id="s-8cccd8faa2130fdf3a3c9db7"></a>

## tmax

**local** · `s-8cccd8faa2130fdf3a3c9db7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L137">Original source, line 137</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
std::array<double, 3> tmax;
```

```json
{
  "role": "declaration",
  "type": "std::array<double, 3>"
}
```

<a id="s-0936d08f121198d0e4cfc301"></a>

## revert

**local** · `s-0936d08f121198d0e4cfc301`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L138">Original source, line 138</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
std::array<char, 3> revert;
```

```json
{
  "role": "declaration",
  "type": "std::array<char, 3>"
}
```

<a id="s-277acd22a53c6cb661cccc0d"></a>

## sideMapping

**local** · `s-277acd22a53c6cb661cccc0d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L139">Original source, line 139</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
static const std::array<std::array<BoxSide, 2>, 3> sideMapping = {
		std::array<BoxSide, 2>({ SIDE_LEFT, SIDE_RIGHT }),
		std::array<BoxSide, 2>({ SIDE_BOTTOM, SIDE_TOP }),
		std::array<BoxSide, 2>({ SIDE_BACK, SIDE_FRONT })
	};
```

```json
{
  "initializer": "{\n\t\tstd::array<BoxSide, 2>({ SIDE_LEFT, SIDE_RIGHT }),\n\t\tstd::array<BoxSide, 2>({ SIDE_BOTTOM, SIDE_TOP }),\n\t\tstd::array<BoxSide, 2>({ SIDE_BACK, SIDE_FRONT })\n\t}",
  "qualifiers": [
    "static",
    "const"
  ],
  "role": "declaration",
  "type": "std::array<std::array<BoxSide, 2>, 3>"
}
```

<a id="s-350e873905b5c4bda791060b"></a>

## originInBoxFrame

**local** · `s-350e873905b5c4bda791060b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L146">Original source, line 146</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
const Vector3d originInBoxFrame = origin - GetCenter();
```

```json
{
  "initializer": "origin - GetCenter()",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
//Transform origin to box center
```

<a id="s-e40ec4c543d167c535c217aa"></a>

## i

**local** · `s-e40ec4c543d167c535c217aa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L148">Original source, line 148</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
size_t i = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-76048d8a9a004ff00065165c"></a>

## armLengthSq

**local** · `s-76048d8a9a004ff00065165c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L151">Original source, line 151</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
const auto armLengthSq = boxVectors[i].LengthSq();
```

```json
{
  "initializer": "boxVectors[i].LengthSq()",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-c0b5b055e1cf0e20ab2f4461"></a>

## armOrigin

**local** · `s-c0b5b055e1cf0e20ab2f4461`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L152">Original source, line 152</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
const auto armOrigin = boxVectors[i] * originInBoxFrame;
```

```json
{
  "initializer": "boxVectors[i] * originInBoxFrame",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-e2210214fb47b83164218d9b"></a>

## armRay

**local** · `s-e2210214fb47b83164218d9b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L153">Original source, line 153</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
const auto armRay = boxVectors[i] * ray;
```

```json
{
  "initializer": "boxVectors[i] * ray",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-21243f4cc80c641ca1fa6dc1"></a>

## indexMin

**local** · `s-21243f4cc80c641ca1fa6dc1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L173">Original source, line 173</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
size_t indexMin = std::max_element(tmin.begin(), tmin.end()) - tmin.begin();
```

```json
{
  "initializer": "std::max_element(tmin.begin(), tmin.end()) - tmin.begin()",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-d3911dec27cb8c989ab66fe8"></a>

## indexMax

**local** · `s-d3911dec27cb8c989ab66fe8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L174">Original source, line 174</a>

Enclosing declaration: [BoxShape::RayIntersect](BoxShape.cpp.md#s-d829d132e09b5268bdc13c86)

```cpp
size_t indexMax = std::min_element(tmax.begin(), tmax.end()) - tmax.begin();
```

```json
{
  "initializer": "std::min_element(tmax.begin(), tmax.end()) - tmax.begin()",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-67c83c6ab0aef98730fe8e43"></a>

## CONNECTED\_SIDES

**variable** · `s-67c83c6ab0aef98730fe8e43`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L189">Original source, line 189</a>

```cpp
static BoxSide CONNECTED_SIDES[8][3] = {
	{SIDE_BACK, SIDE_LEFT, SIDE_BOTTOM}, // A
	{SIDE_BACK, SIDE_RIGHT, SIDE_BOTTOM}, // B
	{SIDE_BACK, SIDE_LEFT, SIDE_TOP}, // C
	{SIDE_FRONT, SIDE_LEFT, SIDE_BOTTOM}, // D
	{SIDE_BACK, SIDE_RIGHT, SIDE_TOP}, // E
	{SIDE_FRONT, SIDE_LEFT, SIDE_TOP}, // F
	{SIDE_FRONT, SIDE_RIGHT, SIDE_BOTTOM}, // G
	{SIDE_FRONT, SIDE_RIGHT, SIDE_TOP}, // H
};
```

```json
{
  "initializer": "{\n\t{SIDE_BACK, SIDE_LEFT, SIDE_BOTTOM}, // A\n\t{SIDE_BACK, SIDE_RIGHT, SIDE_BOTTOM}, // B\n\t{SIDE_BACK, SIDE_LEFT, SIDE_TOP}, // C\n\t{SIDE_FRONT, SIDE_LEFT, SIDE_BOTTOM}, // D\n\t{SIDE_BACK, SIDE_RIGHT, SIDE_TOP}, // E\n\t{SIDE_FRONT, SIDE_LEFT, SIDE_TOP}, // F\n\t{SIDE_FRONT, SIDE_RIGHT, SIDE_BOTTOM}, // G\n\t{SIDE_FRONT, SIDE_RIGHT, SIDE_TOP}, // H\n}",
  "qualifiers": [
    "static"
  ],
  "role": "declaration",
  "type": "BoxSide"
}
```

<a id="s-93063b0ad78dc209e20acf56"></a>

## BoxShape::CollideWithSphere

**method** · `s-93063b0ad78dc209e20acf56`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L200">Original source, line 200</a>

```cpp
bool BoxShape::CollideWithSphere(Vector3d spherePosition, double sphereRadius, Vector3d sphereVelocity, Vector3d & collisionPoint, double & collisionTime, Vector3d& normal)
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
      "spelling": "Vector3d& normal",
      "type": "Vector3d&"
    }
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-6cd58133423f2c07fdc730f7"></a>

## spherePosition

**parameter** · `s-6cd58133423f2c07fdc730f7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L200">Original source, line 200</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
Vector3d spherePosition
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-136b798fdcc81a9a4356b094"></a>

## sphereRadius

**parameter** · `s-136b798fdcc81a9a4356b094`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L200">Original source, line 200</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
double sphereRadius
```

```json
{
  "type": "double"
}
```

<a id="s-b22d05f159c6d2f17c107ab3"></a>

## sphereVelocity

**parameter** · `s-b22d05f159c6d2f17c107ab3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L200">Original source, line 200</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
Vector3d sphereVelocity
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-451dd1837490e96d3deb6848"></a>

## collisionPoint

**parameter** · `s-451dd1837490e96d3deb6848`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L200">Original source, line 200</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
Vector3d & collisionPoint
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-e283c3804a338ba43baf7365"></a>

## collisionTime

**parameter** · `s-e283c3804a338ba43baf7365`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L200">Original source, line 200</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
double & collisionTime
```

```json
{
  "type": "double"
}
```

<a id="s-a72df07d5a898884673a4e86"></a>

## normal

**parameter** · `s-a72df07d5a898884673a4e86`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L200">Original source, line 200</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
Vector3d& normal
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-03665adae6e590ccb56e264f"></a>

## closestCorner

**local** · `s-03665adae6e590ccb56e264f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L202">Original source, line 202</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
BoxCorner closestCorner = GetClosestCornerToPoint( spherePosition );
```

```json
{
  "initializer": "GetClosestCornerToPoint( spherePosition )",
  "role": "declaration",
  "type": "BoxCorner"
}
```

<a id="s-05a462cedafe117102efae1c"></a>

## collisionSide

**local** · `s-05a462cedafe117102efae1c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L203">Original source, line 203</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
BoxSide collisionSide;
```

```json
{
  "role": "declaration",
  "type": "BoxSide"
}
```

<a id="s-c8ffe148ae305979442eb1ef"></a>

## couldAlreadyBeInCollision

**local** · `s-c8ffe148ae305979442eb1ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L204">Original source, line 204</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
bool couldAlreadyBeInCollision = true;
```

```json
{
  "initializer": "true",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-90b338ad9d92f3510ef373bb"></a>

## shortestDistance

**local** · `s-90b338ad9d92f3510ef373bb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L205">Original source, line 205</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
double shortestDistance = -1.0;
```

```json
{
  "initializer": "-1.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-15c7cce9277eab6384d55fb8"></a>

## closestHalfspace

**local** · `s-15c7cce9277eab6384d55fb8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L206">Original source, line 206</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
int closestHalfspace;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-7ad99b0d03cac53211391f8e"></a>

## i

**local** · `s-7ad99b0d03cac53211391f8e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L208">Original source, line 208</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
int i = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-8f9ec6904bdb30fd4fd5b477"></a>

## collidingPointOnSphere

**local** · `s-8f9ec6904bdb30fd4fd5b477`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L214">Original source, line 214</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
Vector3d collidingPointOnSphere = GetPointOnBallThatFirstIntersectsPlane( spherePosition, sphereRadius, m_sides[collisionSide].m_normal );
```

```json
{
  "initializer": "GetPointOnBallThatFirstIntersectsPlane( spherePosition, sphereRadius, m_sides[collisionSide].m_normal )",
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// Check which sides of the plane we are on to see if we might already be inside the box
```

```text
// Note that even if we intersect all three planes we might still be at a corner and still not be in collision.
```

<a id="s-5484d39dc69d5ba22935b82c"></a>

## fromSphere

**local** · `s-5484d39dc69d5ba22935b82c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L215">Original source, line 215</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
Vector3d fromSphere = m_sides[collisionSide].m_a - collidingPointOnSphere;
```

```json
{
  "initializer": "m_sides[collisionSide].m_a - collidingPointOnSphere",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-6ec02193aa759f42ea34795e"></a>

## halfspaceDistance

**local** · `s-6ec02193aa759f42ea34795e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L216">Original source, line 216</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
double halfspaceDistance = (m_sides[collisionSide].m_normal * fromSphere);
```

```json
{
  "initializer": "(m_sides[collisionSide].m_normal * fromSphere)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-48fc21460f05205427f37ca4"></a>

## cp

**local** · `s-48fc21460f05205427f37ca4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L234">Original source, line 234</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
Vector3d cp = GetClosestPointOnBox(spherePosition);
```

```json
{
  "initializer": "GetClosestPointOnBox(spherePosition)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-58257eda764f34fe83dcb770"></a>

## normalLen

**local** · `s-58257eda764f34fe83dcb770`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L236">Original source, line 236</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
double normalLen = normal.Length();
```

```json
{
  "initializer": "normal.Length()",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-5327dbce638b4e629314a729"></a>

## sphereSpeed

**local** · `s-5327dbce638b4e629314a729`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L243">Original source, line 243</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
const auto sphereSpeed = sphereVelocity.Length();
```

```json
{
  "initializer": "sphereVelocity.Length()",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// Our center is inside the box, we want it to go out the same way it entered, if possible
```

<a id="s-d2d50525fe67d2bc990508ff"></a>

## d1

**local** · `s-d2d50525fe67d2bc990508ff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L252">Original source, line 252</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
double d1, d2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

```text
// Find the closest side along the ray
```

<a id="s-149dfb3f0803eeebe4a7fb10"></a>

## d2

**local** · `s-149dfb3f0803eeebe4a7fb10`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L252">Original source, line 252</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
double d1, d2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

```text
// Find the closest side along the ray
```

<a id="s-d9ccb410cd354d1e76344e5e"></a>

## side1

**local** · `s-d9ccb410cd354d1e76344e5e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L253">Original source, line 253</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
BoxSide side1, side2;
```

```json
{
  "role": "declaration",
  "type": "BoxSide"
}
```

<a id="s-daab3e9c14500a2e97c86a38"></a>

## side2

**local** · `s-daab3e9c14500a2e97c86a38`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L253">Original source, line 253</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
BoxSide side1, side2;
```

```json
{
  "role": "declaration",
  "type": "BoxSide"
}
```

<a id="s-ba846a39b85eb3baf26c9a5b"></a>

## extricationDistance

**local** · `s-ba846a39b85eb3baf26c9a5b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L275">Original source, line 275</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
double extricationDistance = std::abs(sphereRadius - normalLen);
```

```json
{
  "initializer": "std::abs(sphereRadius - normalLen)",
  "role": "declaration",
  "type": "double"
}
```

```text
// Our center must be outside the box
```

<a id="s-beb9e1260ac038c7b23e41f7"></a>

## i

**local** · `s-beb9e1260ac038c7b23e41f7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L285">Original source, line 285</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
int i = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-c781409f054de61a037feda0"></a>

## collisionExists

**local** · `s-c781409f054de61a037feda0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L288">Original source, line 288</a>

Enclosing declaration: [BoxShape::CollideWithSphere](BoxShape.cpp.md#s-93063b0ad78dc209e20acf56)

```cpp
bool collisionExists = m_sides[collisionSide].CollideWithSphere(spherePosition, sphereRadius, sphereVelocity, collisionPoint, collisionTime, normal);
```

```json
{
  "initializer": "m_sides[collisionSide].CollideWithSphere(spherePosition, sphereRadius, sphereVelocity, collisionPoint, collisionTime, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-a6b5f1c1838fed275b039a12"></a>

## BoxShape::GetCenter

**method** · `s-a6b5f1c1838fed275b039a12`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L297">Original source, line 297</a>

```cpp
Vector3d BoxShape::GetCenter()
```

```json
{
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-2571f93cf9a45ec18bff26cc"></a>

## x

**local** · `s-2571f93cf9a45ec18bff26cc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L299">Original source, line 299</a>

Enclosing declaration: [BoxShape::GetCenter](BoxShape.cpp.md#s-a6b5f1c1838fed275b039a12)

```cpp
Vector3d x = m_corners[CORNER_H] - m_corners[CORNER_A];
```

```json
{
  "initializer": "m_corners[CORNER_H] - m_corners[CORNER_A]",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-3e90ace741e2a54b9bb4547a"></a>

## BoxShape::GetBoundingRadius

**method** · `s-3e90ace741e2a54b9bb4547a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/BoxShape.cpp#L303">Original source, line 303</a>

```cpp
double BoxShape::GetBoundingRadius()
```

```json
{
  "role": "definition",
  "type": "double"
}
```
