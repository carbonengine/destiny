# src/OrientedBox.cpp

Source SHA-256: `09e5ddfa96b8056279cb1cdbd6f4f1ad28d2e2dc06fa6a148b6869da46b12933`

[Catalog](../../index.md)

<a id="s-8d07796f61e5a751aaa193fa"></a>

## "StdAfx.h"

**include** · `s-8d07796f61e5a751aaa193fa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-5a7b2b9919bb5c0dfc06a578"></a>

## "OrientedBox.h"

**include** · `s-5a7b2b9919bb5c0dfc06a578`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L4">Original source, line 4</a>

```cpp
#include "OrientedBox.h"
```

<a id="s-da1ad907d3eb3fcb3fa9ed92"></a>

## OrientedBox::Initialize

**method** · `s-da1ad907d3eb3fcb3fa9ed92`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L6">Original source, line 6</a>

```cpp
void OrientedBox::Initialize(
	ID theID,
	ID parentObjectId,
	double c0, double c1, double c2,
	double x0, double x1, double x2,
	double y0, double y1, double y2,
	double z0, double z1, double z2 )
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
      "name": "c0",
      "spelling": "double c0",
      "type": "double"
    },
    {
      "default": "",
      "name": "c1",
      "spelling": "double c1",
      "type": "double"
    },
    {
      "default": "",
      "name": "c2",
      "spelling": "double c2",
      "type": "double"
    },
    {
      "default": "",
      "name": "x0",
      "spelling": "double x0",
      "type": "double"
    },
    {
      "default": "",
      "name": "x1",
      "spelling": "double x1",
      "type": "double"
    },
    {
      "default": "",
      "name": "x2",
      "spelling": "double x2",
      "type": "double"
    },
    {
      "default": "",
      "name": "y0",
      "spelling": "double y0",
      "type": "double"
    },
    {
      "default": "",
      "name": "y1",
      "spelling": "double y1",
      "type": "double"
    },
    {
      "default": "",
      "name": "y2",
      "spelling": "double y2",
      "type": "double"
    },
    {
      "default": "",
      "name": "z0",
      "spelling": "double z0",
      "type": "double"
    },
    {
      "default": "",
      "name": "z1",
      "spelling": "double z1",
      "type": "double"
    },
    {
      "default": "",
      "name": "z2",
      "spelling": "double z2",
      "type": "double"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-e3e7a55fe079c34d798a2645"></a>

## theID

**parameter** · `s-e3e7a55fe079c34d798a2645`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L7">Original source, line 7</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
ID theID
```

```json
{
  "type": "ID"
}
```

<a id="s-4d2cfe46191c1b450ce09c7c"></a>

## parentObjectId

**parameter** · `s-4d2cfe46191c1b450ce09c7c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L8">Original source, line 8</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
ID parentObjectId
```

```json
{
  "type": "ID"
}
```

<a id="s-62f4f0b7fb1a17d8843f2bf7"></a>

## c0

**parameter** · `s-62f4f0b7fb1a17d8843f2bf7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L9">Original source, line 9</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
double c0
```

```json
{
  "type": "double"
}
```

<a id="s-f475988ba87f31e59a7f4529"></a>

## c1

**parameter** · `s-f475988ba87f31e59a7f4529`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L9">Original source, line 9</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
double c1
```

```json
{
  "type": "double"
}
```

<a id="s-0d84df4d7da36c74c6059d55"></a>

## c2

**parameter** · `s-0d84df4d7da36c74c6059d55`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L9">Original source, line 9</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
double c2
```

```json
{
  "type": "double"
}
```

<a id="s-4671afaf3fbe7693b370112b"></a>

## x0

**parameter** · `s-4671afaf3fbe7693b370112b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L10">Original source, line 10</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
double x0
```

```json
{
  "type": "double"
}
```

<a id="s-a65493fe379fcbf6ebed2104"></a>

## x1

**parameter** · `s-a65493fe379fcbf6ebed2104`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L10">Original source, line 10</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
double x1
```

```json
{
  "type": "double"
}
```

<a id="s-f90eb7ce12d86ae56468f127"></a>

## x2

**parameter** · `s-f90eb7ce12d86ae56468f127`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L10">Original source, line 10</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
double x2
```

```json
{
  "type": "double"
}
```

<a id="s-8eae79e62039674835fd913d"></a>

## y0

**parameter** · `s-8eae79e62039674835fd913d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L11">Original source, line 11</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
double y0
```

```json
{
  "type": "double"
}
```

<a id="s-51e7d3f1100ccef29f507518"></a>

## y1

**parameter** · `s-51e7d3f1100ccef29f507518`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L11">Original source, line 11</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
double y1
```

```json
{
  "type": "double"
}
```

<a id="s-9da17ca80e1edc1568ac0a0e"></a>

## y2

**parameter** · `s-9da17ca80e1edc1568ac0a0e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L11">Original source, line 11</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
double y2
```

```json
{
  "type": "double"
}
```

<a id="s-228170abc1982299e3a392f3"></a>

## z0

**parameter** · `s-228170abc1982299e3a392f3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L12">Original source, line 12</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
double z0
```

```json
{
  "type": "double"
}
```

<a id="s-de0d7c79b6da4e1f39a40c85"></a>

## z1

**parameter** · `s-de0d7c79b6da4e1f39a40c85`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L12">Original source, line 12</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
double z1
```

```json
{
  "type": "double"
}
```

<a id="s-706a942e216e599a9e702d11"></a>

## z2

**parameter** · `s-706a942e216e599a9e702d11`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L12">Original source, line 12</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
double z2
```

```json
{
  "type": "double"
}
```

<a id="s-ed89a1486d9b338fb6847332"></a>

## corner

**local** · `s-ed89a1486d9b338fb6847332`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L16">Original source, line 16</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
Vector3d corner(c0, c1, c2);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(c0, c1, c2)",
  "parenthesized_spelling": "(c0, c1, c2)",
  "role": "declaration",
  "type": "Vector3d",
  "value_declaration_evidence": [
    "s-62f4f0b7fb1a17d8843f2bf7",
    "s-f475988ba87f31e59a7f4529",
    "s-0d84df4d7da36c74c6059d55"
  ]
}
```

<a id="s-30746559d79e400eb1c5b2d1"></a>

## localX

**local** · `s-30746559d79e400eb1c5b2d1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L17">Original source, line 17</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
Vector3d localX(x0, x1, x2);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(x0, x1, x2)",
  "parenthesized_spelling": "(x0, x1, x2)",
  "role": "declaration",
  "type": "Vector3d",
  "value_declaration_evidence": [
    "s-4671afaf3fbe7693b370112b",
    "s-a65493fe379fcbf6ebed2104",
    "s-f90eb7ce12d86ae56468f127"
  ]
}
```

<a id="s-e56f4adf9127b5796a5b9308"></a>

## localY

**local** · `s-e56f4adf9127b5796a5b9308`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L18">Original source, line 18</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
Vector3d localY(y0, y1, y2);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(y0, y1, y2)",
  "parenthesized_spelling": "(y0, y1, y2)",
  "role": "declaration",
  "type": "Vector3d",
  "value_declaration_evidence": [
    "s-8eae79e62039674835fd913d",
    "s-51e7d3f1100ccef29f507518",
    "s-9da17ca80e1edc1568ac0a0e"
  ]
}
```

<a id="s-1069a824abfd5b493dcfc10d"></a>

## localZ

**local** · `s-1069a824abfd5b493dcfc10d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L19">Original source, line 19</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
Vector3d localZ(z0, z1, z2);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(z0, z1, z2)",
  "parenthesized_spelling": "(z0, z1, z2)",
  "role": "declaration",
  "type": "Vector3d",
  "value_declaration_evidence": [
    "s-228170abc1982299e3a392f3",
    "s-de0d7c79b6da4e1f39a40c85",
    "s-706a942e216e599a9e702d11"
  ]
}
```

<a id="s-76070b3ec70a6a986bfd9cfb"></a>

## AABB

**macro\_use** · `s-76070b3ec70a6a986bfd9cfb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L25">Original source, line 25</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

```cpp
AABB(m_boxShape.m_corners[CORNER_A], m_boxShape.m_corners[CORNER_A])
```

```json
{
  "arguments": [
    "m_boxShape.m_corners[CORNER_A]",
    "m_boxShape.m_corners[CORNER_A]"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-6ba2f1ab8382c5448d61c36c"></a>

## i

**local** · `s-6ba2f1ab8382c5448d61c36c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L27">Original source, line 27</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.cpp.md#s-da1ad907d3eb3fcb3fa9ed92)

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

<a id="s-c309c7acdb851ebfbd03ee0c"></a>

## OrientedBox::GetBoundingRadius

**method** · `s-c309c7acdb851ebfbd03ee0c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L34">Original source, line 34</a>

```cpp
float OrientedBox::GetBoundingRadius()
```

```json
{
  "role": "definition",
  "type": "float"
}
```

```text
//StaticCollidable abstract functions
```

<a id="s-179efe08a4bed1a10704e591"></a>

## OrientedBox::GetCenter

**method** · `s-179efe08a4bed1a10704e591`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L39">Original source, line 39</a>

```cpp
Vector3d OrientedBox::GetCenter()
```

```json
{
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-16ab4f36023a4a6d0acd69e1"></a>

## OrientedBox::CollideWithBall

**method** · `s-16ab4f36023a4a6d0acd69e1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L44">Original source, line 44</a>

```cpp
void OrientedBox::CollideWithBall(Ball* ball)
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

<a id="s-c247e83880d3817c5b29fb7e"></a>

## ball

**parameter** · `s-c247e83880d3817c5b29fb7e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L44">Original source, line 44</a>

Enclosing declaration: [OrientedBox::CollideWithBall](OrientedBox.cpp.md#s-16ab4f36023a4a6d0acd69e1)

```cpp
Ball* ball
```

```json
{
  "type": "Ball"
}
```

<a id="s-9f8342ccf9f1f8d741583e4e"></a>

## p0

**local** · `s-9f8342ccf9f1f8d741583e4e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L50">Original source, line 50</a>

Enclosing declaration: [OrientedBox::CollideWithBall](OrientedBox.cpp.md#s-16ab4f36023a4a6d0acd69e1)

```cpp
Vector3d p0, p1, vp1;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-df5129a0a9859cca9a4883ce"></a>

## p1

**local** · `s-df5129a0a9859cca9a4883ce`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L50">Original source, line 50</a>

Enclosing declaration: [OrientedBox::CollideWithBall](OrientedBox.cpp.md#s-16ab4f36023a4a6d0acd69e1)

```cpp
Vector3d p0, p1, vp1;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-7c4aab5e92474bfbd559b31d"></a>

## vp1

**local** · `s-7c4aab5e92474bfbd559b31d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L50">Original source, line 50</a>

Enclosing declaration: [OrientedBox::CollideWithBall](OrientedBox.cpp.md#s-16ab4f36023a4a6d0acd69e1)

```cpp
Vector3d p0, p1, vp1;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f37811e6ba3eadf80517e297"></a>

## m1

**local** · `s-f37811e6ba3eadf80517e297`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L51">Original source, line 51</a>

Enclosing declaration: [OrientedBox::CollideWithBall](OrientedBox.cpp.md#s-16ab4f36023a4a6d0acd69e1)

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

<a id="s-fc41233fbae48595c0b2dceb"></a>

## collisionPoint

**local** · `s-fc41233fbae48595c0b2dceb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L64">Original source, line 64</a>

Enclosing declaration: [OrientedBox::CollideWithBall](OrientedBox.cpp.md#s-16ab4f36023a4a6d0acd69e1)

```cpp
Vector3d collisionPoint;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-ca6658ea475ef2334cd5ac59"></a>

## collisionTime

**local** · `s-ca6658ea475ef2334cd5ac59`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L65">Original source, line 65</a>

Enclosing declaration: [OrientedBox::CollideWithBall](OrientedBox.cpp.md#s-16ab4f36023a4a6d0acd69e1)

```cpp
double collisionTime;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4f98a76928ace75ef3db0f6c"></a>

## normal

**local** · `s-4f98a76928ace75ef3db0f6c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L66">Original source, line 66</a>

Enclosing declaration: [OrientedBox::CollideWithBall](OrientedBox.cpp.md#s-16ab4f36023a4a6d0acd69e1)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-6f80914941c98c8d45368731"></a>

## collisionExists

**local** · `s-6f80914941c98c8d45368731`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L67">Original source, line 67</a>

Enclosing declaration: [OrientedBox::CollideWithBall](OrientedBox.cpp.md#s-16ab4f36023a4a6d0acd69e1)

```cpp
bool collisionExists = m_boxShape.CollideWithSphere(p0, ball->mRadius, p1 - p0, collisionPoint, collisionTime, normal);
```

```json
{
  "initializer": "m_boxShape.CollideWithSphere(p0, ball->mRadius, p1 - p0, collisionPoint, collisionTime, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-6228db90e0e4d2779f1e7937"></a>

## OrientedBox::ReactToCollision

**method** · `s-6228db90e0e4d2779f1e7937`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L76">Original source, line 76</a>

```cpp
void OrientedBox::ReactToCollision(Ball* ball, Vector3d& ballPosition, Vector3d& ballVelocity, double m1, Vector3d& normal, double timeOfImpact)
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

<a id="s-d6be9e53ae0f7a77262b0e7a"></a>

## ball

**parameter** · `s-d6be9e53ae0f7a77262b0e7a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L76">Original source, line 76</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.cpp.md#s-6228db90e0e4d2779f1e7937)

```cpp
Ball* ball
```

```json
{
  "type": "Ball"
}
```

<a id="s-fdfb87f379fe464d49583a7b"></a>

## ballPosition

**parameter** · `s-fdfb87f379fe464d49583a7b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L76">Original source, line 76</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.cpp.md#s-6228db90e0e4d2779f1e7937)

```cpp
Vector3d& ballPosition
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-7eb1e153815120704134bab0"></a>

## ballVelocity

**parameter** · `s-7eb1e153815120704134bab0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L76">Original source, line 76</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.cpp.md#s-6228db90e0e4d2779f1e7937)

```cpp
Vector3d& ballVelocity
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-1bd1e2541fc3506dd34567f2"></a>

## m1

**parameter** · `s-1bd1e2541fc3506dd34567f2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L76">Original source, line 76</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.cpp.md#s-6228db90e0e4d2779f1e7937)

```cpp
double m1
```

```json
{
  "type": "double"
}
```

<a id="s-c858cc595dace85f482c1efc"></a>

## normal

**parameter** · `s-c858cc595dace85f482c1efc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L76">Original source, line 76</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.cpp.md#s-6228db90e0e4d2779f1e7937)

```cpp
Vector3d& normal
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-f378a9da14a09a9e2559525e"></a>

## timeOfImpact

**parameter** · `s-f378a9da14a09a9e2559525e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L76">Original source, line 76</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.cpp.md#s-6228db90e0e4d2779f1e7937)

```cpp
double timeOfImpact
```

```json
{
  "type": "double"
}
```

<a id="s-b3fd3f0713d17a44fc0c329d"></a>

## collisionDepth

**local** · `s-b3fd3f0713d17a44fc0c329d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L83">Original source, line 83</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.cpp.md#s-6228db90e0e4d2779f1e7937)

```cpp
double collisionDepth = normal.Length();
```

```json
{
  "initializer": "normal.Length()",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-ed11786352e729bd6c19bbbd"></a>

## acceleration

**local** · `s-ed11786352e729bd6c19bbbd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L85">Original source, line 85</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.cpp.md#s-6228db90e0e4d2779f1e7937)

```cpp
Vector3d acceleration;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-47b8bf98b2ae5b9aa8391d1d"></a>

## v1

**local** · `s-47b8bf98b2ae5b9aa8391d1d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L92">Original source, line 92</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.cpp.md#s-6228db90e0e4d2779f1e7937)

```cpp
double v1 = ballVelocity*normal;
```

```json
{
  "initializer": "ballVelocity*normal",
  "role": "declaration",
  "type": "double"
}
```

```text
// This is the simple case of someone hitting a fixed object. Speed is thus inverted along the radial direction
```

```text
// Now given that. I would be situated at:
```

<a id="s-f55b6abf770c592bbcb072b3"></a>

## k

**local** · `s-f55b6abf770c592bbcb072b3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L97">Original source, line 97</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.cpp.md#s-6228db90e0e4d2779f1e7937)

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

<a id="s-a7d0a68d3cd7ed33a9c3be25"></a>

## normalComp

**local** · `s-a7d0a68d3cd7ed33a9c3be25`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L103">Original source, line 103</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.cpp.md#s-6228db90e0e4d2779f1e7937)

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

```text
// We are inside the box. Eject!
```

<a id="s-2889e1f01925a85e5e2d390c"></a>

## tmp

**local** · `s-2889e1f01925a85e5e2d390c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L105">Original source, line 105</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.cpp.md#s-6228db90e0e4d2779f1e7937)

```cpp
double tmp = 1.0/(m1+mPark->dt*mPark->mFriction);
```

```json
{
  "initializer": "1.0/(m1+mPark->dt*mPark->mFriction)",
  "role": "declaration",
  "type": "double"
}
```

```text
// Calculate the acceleration
```

<a id="s-d40c8c7fa7db24e902cb16ad"></a>

## dist

**local** · `s-d40c8c7fa7db24e902cb16ad`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L106">Original source, line 106</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.cpp.md#s-6228db90e0e4d2779f1e7937)

```cpp
double dist = collisionDepth + 1.0;
```

```json
{
  "initializer": "collisionDepth + 1.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-40d641924c97e7c315d1c66b"></a>

## lastC

**local** · `s-40d641924c97e7c315d1c66b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L109">Original source, line 109</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.cpp.md#s-6228db90e0e4d2779f1e7937)

```cpp
Vector3d lastC = 0.85*acceleration;
```

```json
{
  "initializer": "0.85*acceleration",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-0e459909770293ec26c46b42"></a>

## OrientedBox::InsertInBoxes

**method** · `s-0e459909770293ec26c46b42`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L127">Original source, line 127</a>

```cpp
void OrientedBox::InsertInBoxes(Box* box1, Box* top, long newBubbleId)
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

<a id="s-a999e5e437d531c703c9105d"></a>

## box1

**parameter** · `s-a999e5e437d531c703c9105d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L127">Original source, line 127</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.cpp.md#s-0e459909770293ec26c46b42)

```cpp
Box* box1
```

```json
{
  "type": "Box"
}
```

<a id="s-aab79e5bdccfc6d2071eba15"></a>

## top

**parameter** · `s-aab79e5bdccfc6d2071eba15`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L127">Original source, line 127</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.cpp.md#s-0e459909770293ec26c46b42)

```cpp
Box* top
```

```json
{
  "type": "Box"
}
```

<a id="s-ecee4b4f172bd3c86e076565"></a>

## newBubbleId

**parameter** · `s-ecee4b4f172bd3c86e076565`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L127">Original source, line 127</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.cpp.md#s-0e459909770293ec26c46b42)

```cpp
long newBubbleId
```

```json
{
  "type": "long"
}
```

<a id="s-2243ac0ca7d0468989975d48"></a>

## q

**local** · `s-2243ac0ca7d0468989975d48`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L129">Original source, line 129</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.cpp.md#s-0e459909770293ec26c46b42)

```cpp
int q;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-ea288d3ac3bc2fff9692e9af"></a>

## mod

**local** · `s-ea288d3ac3bc2fff9692e9af`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L130">Original source, line 130</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.cpp.md#s-0e459909770293ec26c46b42)

```cpp
short mod[3];
```

```json
{
  "role": "declaration",
  "type": "short"
}
```

<a id="s-203779936e57b18d629eef8b"></a>

## insertionRadius

**local** · `s-203779936e57b18d629eef8b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L132">Original source, line 132</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.cpp.md#s-0e459909770293ec26c46b42)

```cpp
double insertionRadius = mAABB.GetLongestWidth() / 2.0;
```

```json
{
  "initializer": "mAABB.GetLongestWidth() / 2.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-0f80e4923445eecf7053c786"></a>

## box2

**local** · `s-0f80e4923445eecf7053c786`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L134">Original source, line 134</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.cpp.md#s-0e459909770293ec26c46b42)

```cpp
Box *box2;
```

```json
{
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-e242fabf5be654c5c46181ae"></a>

## ix

**local** · `s-e242fabf5be654c5c46181ae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L183">Original source, line 183</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.cpp.md#s-0e459909770293ec26c46b42)

```cpp
int64_t ix,iy,iz;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-f0c08bb56f789b02d05462f5"></a>

## iy

**local** · `s-f0c08bb56f789b02d05462f5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L183">Original source, line 183</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.cpp.md#s-0e459909770293ec26c46b42)

```cpp
int64_t ix,iy,iz;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-d77c93d0453c1b4466d5fc4e"></a>

## iz

**local** · `s-d77c93d0453c1b4466d5fc4e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L183">Original source, line 183</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.cpp.md#s-0e459909770293ec26c46b42)

```cpp
int64_t ix,iy,iz;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-4a5eede795f25b170b8b8b3d"></a>

## level

**local** · `s-4a5eede795f25b170b8b8b3d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L188">Original source, line 188</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.cpp.md#s-0e459909770293ec26c46b42)

```cpp
long level = box1->mLevel;
```

```json
{
  "initializer": "box1->mLevel",
  "role": "declaration",
  "type": "long"
}
```

<a id="s-5a4d134255516d95bf37d8e4"></a>

## x

**local** · `s-5a4d134255516d95bf37d8e4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L213">Original source, line 213</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.cpp.md#s-0e459909770293ec26c46b42)

```cpp
int x, y, z;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

```text
// If the ball diameter is larger than the top-level box width, then the ball probably overlaps
```

```text
// adjacent boxes in both positive and negative directions on each axis.
```

```text
// (One example of this is the sentry-gun sensors around stations, which have approx 300km diameter.
```

```text
// compared to the top-level grid size of 245km)
```

```text
// This assumption is always valid for stations and stargates for example, because they are always
```

```text
// placed at the centre of a box.
```

```text
// Rather than handling this in a complex way, simply insert the ball to ALL adjacent boxes
```

<a id="s-5f71e9f242dedbc8a7e470c7"></a>

## y

**local** · `s-5f71e9f242dedbc8a7e470c7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L213">Original source, line 213</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.cpp.md#s-0e459909770293ec26c46b42)

```cpp
int x, y, z;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

```text
// If the ball diameter is larger than the top-level box width, then the ball probably overlaps
```

```text
// adjacent boxes in both positive and negative directions on each axis.
```

```text
// (One example of this is the sentry-gun sensors around stations, which have approx 300km diameter.
```

```text
// compared to the top-level grid size of 245km)
```

```text
// This assumption is always valid for stations and stargates for example, because they are always
```

```text
// placed at the centre of a box.
```

```text
// Rather than handling this in a complex way, simply insert the ball to ALL adjacent boxes
```

<a id="s-ff2a4127e52853bb3e700f62"></a>

## z

**local** · `s-ff2a4127e52853bb3e700f62`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L213">Original source, line 213</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.cpp.md#s-0e459909770293ec26c46b42)

```cpp
int x, y, z;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

```text
// If the ball diameter is larger than the top-level box width, then the ball probably overlaps
```

```text
// adjacent boxes in both positive and negative directions on each axis.
```

```text
// (One example of this is the sentry-gun sensors around stations, which have approx 300km diameter.
```

```text
// compared to the top-level grid size of 245km)
```

```text
// This assumption is always valid for stations and stargates for example, because they are always
```

```text
// placed at the centre of a box.
```

```text
// Rather than handling this in a complex way, simply insert the ball to ALL adjacent boxes
```

<a id="s-e573e9b77cec580a6e7d9af8"></a>

## OrientedBox::CheckCollision

**method** · `s-e573e9b77cec580a6e7d9af8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L296">Original source, line 296</a>

```cpp
bool OrientedBox::CheckCollision(const Vector3d& p0, const Vector3d& p1, float radius, Vector3d& normal, double& timeOfImpact)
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

<a id="s-bc3fe8605ed4575abd673a08"></a>

## p0

**parameter** · `s-bc3fe8605ed4575abd673a08`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L296">Original source, line 296</a>

Enclosing declaration: [OrientedBox::CheckCollision](OrientedBox.cpp.md#s-e573e9b77cec580a6e7d9af8)

```cpp
const Vector3d& p0
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-33876db87b2de60c44e21da0"></a>

## p1

**parameter** · `s-33876db87b2de60c44e21da0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L296">Original source, line 296</a>

Enclosing declaration: [OrientedBox::CheckCollision](OrientedBox.cpp.md#s-e573e9b77cec580a6e7d9af8)

```cpp
const Vector3d& p1
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-95bc176bf0eb0d593e56b49b"></a>

## radius

**parameter** · `s-95bc176bf0eb0d593e56b49b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L296">Original source, line 296</a>

Enclosing declaration: [OrientedBox::CheckCollision](OrientedBox.cpp.md#s-e573e9b77cec580a6e7d9af8)

```cpp
float radius
```

```json
{
  "type": "float"
}
```

<a id="s-ecdf2bdebf444cfce19268a0"></a>

## normal

**parameter** · `s-ecdf2bdebf444cfce19268a0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L296">Original source, line 296</a>

Enclosing declaration: [OrientedBox::CheckCollision](OrientedBox.cpp.md#s-e573e9b77cec580a6e7d9af8)

```cpp
Vector3d& normal
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-80eadf8a1452066dbe9b4dbf"></a>

## timeOfImpact

**parameter** · `s-80eadf8a1452066dbe9b4dbf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L296">Original source, line 296</a>

Enclosing declaration: [OrientedBox::CheckCollision](OrientedBox.cpp.md#s-e573e9b77cec580a6e7d9af8)

```cpp
double& timeOfImpact
```

```json
{
  "type": "double"
}
```

<a id="s-18173b0b36a642705b33efcc"></a>

## collisionPoint

**local** · `s-18173b0b36a642705b33efcc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L304">Original source, line 304</a>

Enclosing declaration: [OrientedBox::CheckCollision](OrientedBox.cpp.md#s-e573e9b77cec580a6e7d9af8)

```cpp
Vector3d collisionPoint;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-5e915d8439e157b3a84a1666"></a>

## collision

**local** · `s-5e915d8439e157b3a84a1666`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L305">Original source, line 305</a>

Enclosing declaration: [OrientedBox::CheckCollision](OrientedBox.cpp.md#s-e573e9b77cec580a6e7d9af8)

```cpp
const bool collision = m_boxShape.CollideWithSphere(p0, radius, p1 - p0, collisionPoint, timeOfImpact, normal);
```

```json
{
  "initializer": "m_boxShape.CollideWithSphere(p0, radius, p1 - p0, collisionPoint, timeOfImpact, normal)",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-588719360985dde51e4574f3"></a>

## length

**local** · `s-588719360985dde51e4574f3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.cpp#L309">Original source, line 309</a>

Enclosing declaration: [OrientedBox::CheckCollision](OrientedBox.cpp.md#s-e573e9b77cec580a6e7d9af8)

```cpp
const auto length = normal.Length();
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
