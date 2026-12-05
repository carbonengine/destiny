# tests/TestCollision.cpp

Source SHA-256: `67e2fb2f820eaaedc3ec033db2f2f2c8eb59cdf44dd87787b6e821faec7960d7`

[Catalog](../../index.md)

<a id="s-778351c7e7b7faa5cd2c39c1"></a>

## "StdAfx.h"

**include** · `s-778351c7e7b7faa5cd2c39c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-2528c786b7c19d8cb47fd49f"></a>

## TEST

**macro\_use** · `s-2528c786b7c19d8cb47fd49f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L5">Original source, line 5</a>

Enclosing declaration: [GetPointOnBallThatFirstIntersectsPlane.ArbitraryPoint](TestCollision.cpp.md#s-56f7b9d76abf57f65acb7787)

```cpp
TEST(GetPointOnBallThatFirstIntersectsPlane, ArbitraryPoint)
```

```json
{
  "arguments": [
    "GetPointOnBallThatFirstIntersectsPlane",
    "ArbitraryPoint"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-56f7b9d76abf57f65acb7787"></a>

## GetPointOnBallThatFirstIntersectsPlane.ArbitraryPoint

**test** · `s-56f7b9d76abf57f65acb7787`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L5">Original source, line 5</a>

```cpp
TEST(GetPointOnBallThatFirstIntersectsPlane, ArbitraryPoint)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-db788ecf446815a3639b4894"></a>

## ball\_pos

**local** · `s-db788ecf446815a3639b4894`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L7">Original source, line 7</a>

Enclosing declaration: [GetPointOnBallThatFirstIntersectsPlane.ArbitraryPoint](TestCollision.cpp.md#s-56f7b9d76abf57f65acb7787)

```cpp
Vector3d ball_pos(0.0, 3.0, 0.0);
```

```json
{
  "initializer": "(0.0, 3.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-6c8e354e60f9fc6d1d466a15"></a>

## ball\_radius

**local** · `s-6c8e354e60f9fc6d1d466a15`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L8">Original source, line 8</a>

Enclosing declaration: [GetPointOnBallThatFirstIntersectsPlane.ArbitraryPoint](TestCollision.cpp.md#s-56f7b9d76abf57f65acb7787)

```cpp
double ball_radius = 1.0;
```

```json
{
  "initializer": "1.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-e38af716825363fe8317b968"></a>

## plane\_normal

**local** · `s-e38af716825363fe8317b968`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L9">Original source, line 9</a>

Enclosing declaration: [GetPointOnBallThatFirstIntersectsPlane.ArbitraryPoint](TestCollision.cpp.md#s-56f7b9d76abf57f65acb7787)

```cpp
Vector3d plane_normal(0.0, 1.0, 0.0);
```

```json
{
  "initializer": "(0.0, 1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f3aa706e99f77593b2fb712b"></a>

## expected

**local** · `s-f3aa706e99f77593b2fb712b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L10">Original source, line 10</a>

Enclosing declaration: [GetPointOnBallThatFirstIntersectsPlane.ArbitraryPoint](TestCollision.cpp.md#s-56f7b9d76abf57f65acb7787)

```cpp
Vector3d expected(0.0, 2.0, 0.0);
```

```json
{
  "initializer": "(0.0, 2.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-b36060fd6bf8ceeffae09dcb"></a>

## actual

**local** · `s-b36060fd6bf8ceeffae09dcb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L11">Original source, line 11</a>

Enclosing declaration: [GetPointOnBallThatFirstIntersectsPlane.ArbitraryPoint](TestCollision.cpp.md#s-56f7b9d76abf57f65acb7787)

```cpp
Vector3d actual = GetPointOnBallThatFirstIntersectsPlane(ball_pos, ball_radius, plane_normal);
```

```json
{
  "initializer": "GetPointOnBallThatFirstIntersectsPlane(ball_pos, ball_radius, plane_normal)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-93d2881f10fc0f1f4afe3156"></a>

## ASSERT\_EQ

**macro\_use** · `s-93d2881f10fc0f1f4afe3156`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L12">Original source, line 12</a>

Enclosing declaration: [GetPointOnBallThatFirstIntersectsPlane.ArbitraryPoint](TestCollision.cpp.md#s-56f7b9d76abf57f65acb7787)

```cpp
ASSERT_EQ(expected, actual)
```

```json
{
  "arguments": [
    "expected",
    "actual"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-d647141ae99b02d56598df47"></a>

## TEST

**macro\_use** · `s-d647141ae99b02d56598df47`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L15">Original source, line 15</a>

Enclosing declaration: [IntersectSegmentPlane.IntersectionExists](TestCollision.cpp.md#s-5682cc4a6b9f069abef79145)

```cpp
TEST(IntersectSegmentPlane, IntersectionExists)
```

```json
{
  "arguments": [
    "IntersectSegmentPlane",
    "IntersectionExists"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5682cc4a6b9f069abef79145"></a>

## IntersectSegmentPlane.IntersectionExists

**test** · `s-5682cc4a6b9f069abef79145`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L15">Original source, line 15</a>

```cpp
TEST(IntersectSegmentPlane, IntersectionExists)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-d2480c0b883c7e78971d5835"></a>

## plane\_point

**local** · `s-d2480c0b883c7e78971d5835`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L17">Original source, line 17</a>

Enclosing declaration: [IntersectSegmentPlane.IntersectionExists](TestCollision.cpp.md#s-5682cc4a6b9f069abef79145)

```cpp
Vector3d plane_point(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-2327de93617f971d609cf118"></a>

## plane\_normal

**local** · `s-2327de93617f971d609cf118`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L18">Original source, line 18</a>

Enclosing declaration: [IntersectSegmentPlane.IntersectionExists](TestCollision.cpp.md#s-5682cc4a6b9f069abef79145)

```cpp
Vector3d plane_normal(0.0, 1.0, 0.0);
```

```json
{
  "initializer": "(0.0, 1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-00a8048b279645c071b16607"></a>

## plane

**local** · `s-00a8048b279645c071b16607`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L19">Original source, line 19</a>

Enclosing declaration: [IntersectSegmentPlane.IntersectionExists](TestCollision.cpp.md#s-5682cc4a6b9f069abef79145)

```cpp
Planed plane(plane_point, plane_normal);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(plane_point, plane_normal)",
  "parenthesized_spelling": "(plane_point, plane_normal)",
  "role": "declaration",
  "type": "Planed",
  "value_declaration_evidence": [
    "s-d2480c0b883c7e78971d5835",
    "s-2327de93617f971d609cf118"
  ]
}
```

<a id="s-6efa73418a09b270b3561161"></a>

## a

**local** · `s-6efa73418a09b270b3561161`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L20">Original source, line 20</a>

Enclosing declaration: [IntersectSegmentPlane.IntersectionExists](TestCollision.cpp.md#s-5682cc4a6b9f069abef79145)

```cpp
Vector3d a(0.0, 1.0, 0.0);
```

```json
{
  "initializer": "(0.0, 1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-7514e2b556c74ba04f2ec796"></a>

## b

**local** · `s-7514e2b556c74ba04f2ec796`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L21">Original source, line 21</a>

Enclosing declaration: [IntersectSegmentPlane.IntersectionExists](TestCollision.cpp.md#s-5682cc4a6b9f069abef79145)

```cpp
Vector3d b(0.0, -1.0, 0.0);
```

```json
{
  "initializer": "(0.0, -1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-24cbef8003cf7a14257dd487"></a>

## collision\_point

**local** · `s-24cbef8003cf7a14257dd487`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L23">Original source, line 23</a>

Enclosing declaration: [IntersectSegmentPlane.IntersectionExists](TestCollision.cpp.md#s-5682cc4a6b9f069abef79145)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-78b4be56a49452c6c5965f39"></a>

## collision\_time

**local** · `s-78b4be56a49452c6c5965f39`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L24">Original source, line 24</a>

Enclosing declaration: [IntersectSegmentPlane.IntersectionExists](TestCollision.cpp.md#s-5682cc4a6b9f069abef79145)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-370a29ae3220e9f69074b4a1"></a>

## collision\_exists

**local** · `s-370a29ae3220e9f69074b4a1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L26">Original source, line 26</a>

Enclosing declaration: [IntersectSegmentPlane.IntersectionExists](TestCollision.cpp.md#s-5682cc4a6b9f069abef79145)

```cpp
bool collision_exists = IntersectSegmentPlane(a, b, plane, collision_point, collision_time);
```

```json
{
  "initializer": "IntersectSegmentPlane(a, b, plane, collision_point, collision_time)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-b85645aa855352eb852d8e18"></a>

## ASSERT\_TRUE

**macro\_use** · `s-b85645aa855352eb852d8e18`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L27">Original source, line 27</a>

Enclosing declaration: [IntersectSegmentPlane.IntersectionExists](TestCollision.cpp.md#s-5682cc4a6b9f069abef79145)

```cpp
ASSERT_TRUE(collision_exists)
```

```json
{
  "arguments": [
    "collision_exists"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-2de7f07609de416470837e4e"></a>

## ASSERT\_EQ

**macro\_use** · `s-2de7f07609de416470837e4e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L28">Original source, line 28</a>

Enclosing declaration: [IntersectSegmentPlane.IntersectionExists](TestCollision.cpp.md#s-5682cc4a6b9f069abef79145)

```cpp
ASSERT_EQ(Vector3d(0.0, 0.0, 0.0), collision_point)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 0.0, 0.0)",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-664c9aaca16216932c2dc116"></a>

## ASSERT\_EQ

**macro\_use** · `s-664c9aaca16216932c2dc116`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L29">Original source, line 29</a>

Enclosing declaration: [IntersectSegmentPlane.IntersectionExists](TestCollision.cpp.md#s-5682cc4a6b9f069abef79145)

```cpp
ASSERT_EQ(0.5, collision_time)
```

```json
{
  "arguments": [
    "0.5",
    "collision_time"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-92b6111f88bd45f0e103f720"></a>

## TEST

**macro\_use** · `s-92b6111f88bd45f0e103f720`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L32">Original source, line 32</a>

Enclosing declaration: [IntersectSegmentPlane.NoIntersection](TestCollision.cpp.md#s-6379f9dc7a0e886b2bb83998)

```cpp
TEST(IntersectSegmentPlane, NoIntersection)
```

```json
{
  "arguments": [
    "IntersectSegmentPlane",
    "NoIntersection"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6379f9dc7a0e886b2bb83998"></a>

## IntersectSegmentPlane.NoIntersection

**test** · `s-6379f9dc7a0e886b2bb83998`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L32">Original source, line 32</a>

```cpp
TEST(IntersectSegmentPlane, NoIntersection)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-8b498a8b2f80dc098c865cb6"></a>

## plane\_point

**local** · `s-8b498a8b2f80dc098c865cb6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L34">Original source, line 34</a>

Enclosing declaration: [IntersectSegmentPlane.NoIntersection](TestCollision.cpp.md#s-6379f9dc7a0e886b2bb83998)

```cpp
Vector3d plane_point(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-56842830eafbf2f2e1d87b36"></a>

## plane\_normal

**local** · `s-56842830eafbf2f2e1d87b36`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L35">Original source, line 35</a>

Enclosing declaration: [IntersectSegmentPlane.NoIntersection](TestCollision.cpp.md#s-6379f9dc7a0e886b2bb83998)

```cpp
Vector3d plane_normal(0.0, 1.0, 0.0);
```

```json
{
  "initializer": "(0.0, 1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e8212cf8684342f73e30a9c8"></a>

## plane

**local** · `s-e8212cf8684342f73e30a9c8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L36">Original source, line 36</a>

Enclosing declaration: [IntersectSegmentPlane.NoIntersection](TestCollision.cpp.md#s-6379f9dc7a0e886b2bb83998)

```cpp
Planed plane(plane_point, plane_normal);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(plane_point, plane_normal)",
  "parenthesized_spelling": "(plane_point, plane_normal)",
  "role": "declaration",
  "type": "Planed",
  "value_declaration_evidence": [
    "s-8b498a8b2f80dc098c865cb6",
    "s-56842830eafbf2f2e1d87b36"
  ]
}
```

<a id="s-80edb60e1af0bfa2eacfb1c4"></a>

## a

**local** · `s-80edb60e1af0bfa2eacfb1c4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L37">Original source, line 37</a>

Enclosing declaration: [IntersectSegmentPlane.NoIntersection](TestCollision.cpp.md#s-6379f9dc7a0e886b2bb83998)

```cpp
Vector3d a(0.0, 3.0, 0.0);
```

```json
{
  "initializer": "(0.0, 3.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-40a649b43fd2fa7137c233e3"></a>

## b

**local** · `s-40a649b43fd2fa7137c233e3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L38">Original source, line 38</a>

Enclosing declaration: [IntersectSegmentPlane.NoIntersection](TestCollision.cpp.md#s-6379f9dc7a0e886b2bb83998)

```cpp
Vector3d b(0.0, 2.0, 0.0);
```

```json
{
  "initializer": "(0.0, 2.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-b6d8647ca9b29cdc5af094cd"></a>

## collision\_point

**local** · `s-b6d8647ca9b29cdc5af094cd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L40">Original source, line 40</a>

Enclosing declaration: [IntersectSegmentPlane.NoIntersection](TestCollision.cpp.md#s-6379f9dc7a0e886b2bb83998)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-26cf885a245ef16e5543cd96"></a>

## collision\_time

**local** · `s-26cf885a245ef16e5543cd96`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L41">Original source, line 41</a>

Enclosing declaration: [IntersectSegmentPlane.NoIntersection](TestCollision.cpp.md#s-6379f9dc7a0e886b2bb83998)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-1a6c51292414da49995db3a8"></a>

## collision\_exists

**local** · `s-1a6c51292414da49995db3a8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L42">Original source, line 42</a>

Enclosing declaration: [IntersectSegmentPlane.NoIntersection](TestCollision.cpp.md#s-6379f9dc7a0e886b2bb83998)

```cpp
bool collision_exists = IntersectSegmentPlane(a, b, plane, collision_point, collision_time);
```

```json
{
  "initializer": "IntersectSegmentPlane(a, b, plane, collision_point, collision_time)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-e873dc4e3e38c909635edd11"></a>

## ASSERT\_FALSE

**macro\_use** · `s-e873dc4e3e38c909635edd11`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L43">Original source, line 43</a>

Enclosing declaration: [IntersectSegmentPlane.NoIntersection](TestCollision.cpp.md#s-6379f9dc7a0e886b2bb83998)

```cpp
ASSERT_FALSE(collision_exists)
```

```json
{
  "arguments": [
    "collision_exists"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-12070669d9501568ab9d8dfe"></a>

## TEST

**macro\_use** · `s-12070669d9501568ab9d8dfe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L46">Original source, line 46</a>

Enclosing declaration: [IntersectSegmentPlane.ParallelLineSegment](TestCollision.cpp.md#s-961ca50d15c73bd255847865)

```cpp
TEST(IntersectSegmentPlane, ParallelLineSegment)
```

```json
{
  "arguments": [
    "IntersectSegmentPlane",
    "ParallelLineSegment"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-961ca50d15c73bd255847865"></a>

## IntersectSegmentPlane.ParallelLineSegment

**test** · `s-961ca50d15c73bd255847865`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L46">Original source, line 46</a>

```cpp
TEST(IntersectSegmentPlane, ParallelLineSegment)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-70fafa1d5bb27b95d86d7e89"></a>

## plane\_point

**local** · `s-70fafa1d5bb27b95d86d7e89`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L48">Original source, line 48</a>

Enclosing declaration: [IntersectSegmentPlane.ParallelLineSegment](TestCollision.cpp.md#s-961ca50d15c73bd255847865)

```cpp
Vector3d plane_point(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-6c23d1eaf4baa7403ac2762d"></a>

## plane\_normal

**local** · `s-6c23d1eaf4baa7403ac2762d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L49">Original source, line 49</a>

Enclosing declaration: [IntersectSegmentPlane.ParallelLineSegment](TestCollision.cpp.md#s-961ca50d15c73bd255847865)

```cpp
Vector3d plane_normal(0.0, 0.0, 1.0);
```

```json
{
  "initializer": "(0.0, 0.0, 1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-79b23e4b42a75e59d3f41d24"></a>

## plane

**local** · `s-79b23e4b42a75e59d3f41d24`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L50">Original source, line 50</a>

Enclosing declaration: [IntersectSegmentPlane.ParallelLineSegment](TestCollision.cpp.md#s-961ca50d15c73bd255847865)

```cpp
Planed plane(plane_point, plane_normal);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(plane_point, plane_normal)",
  "parenthesized_spelling": "(plane_point, plane_normal)",
  "role": "declaration",
  "type": "Planed",
  "value_declaration_evidence": [
    "s-70fafa1d5bb27b95d86d7e89",
    "s-6c23d1eaf4baa7403ac2762d"
  ]
}
```

<a id="s-7333e3f45478f6dc694e588f"></a>

## a

**local** · `s-7333e3f45478f6dc694e588f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L51">Original source, line 51</a>

Enclosing declaration: [IntersectSegmentPlane.ParallelLineSegment](TestCollision.cpp.md#s-961ca50d15c73bd255847865)

```cpp
Vector3d a(0.0, 1.0, 0.0);
```

```json
{
  "initializer": "(0.0, 1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-301afba69cafd125435b6afd"></a>

## b

**local** · `s-301afba69cafd125435b6afd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L52">Original source, line 52</a>

Enclosing declaration: [IntersectSegmentPlane.ParallelLineSegment](TestCollision.cpp.md#s-961ca50d15c73bd255847865)

```cpp
Vector3d b(0.0, -1.0, 0.0);
```

```json
{
  "initializer": "(0.0, -1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-ca77aba1f364b83213fd71a7"></a>

## collision\_point

**local** · `s-ca77aba1f364b83213fd71a7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L54">Original source, line 54</a>

Enclosing declaration: [IntersectSegmentPlane.ParallelLineSegment](TestCollision.cpp.md#s-961ca50d15c73bd255847865)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-c987cf6d21fca4f235bfed71"></a>

## collision\_time

**local** · `s-c987cf6d21fca4f235bfed71`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L55">Original source, line 55</a>

Enclosing declaration: [IntersectSegmentPlane.ParallelLineSegment](TestCollision.cpp.md#s-961ca50d15c73bd255847865)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-8f4a00710ca6f04fa7f5ab7c"></a>

## collision\_exists

**local** · `s-8f4a00710ca6f04fa7f5ab7c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L56">Original source, line 56</a>

Enclosing declaration: [IntersectSegmentPlane.ParallelLineSegment](TestCollision.cpp.md#s-961ca50d15c73bd255847865)

```cpp
bool collision_exists = IntersectSegmentPlane(a, b, plane, collision_point, collision_time);
```

```json
{
  "initializer": "IntersectSegmentPlane(a, b, plane, collision_point, collision_time)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-91eca86676cde011c8406ac9"></a>

## ASSERT\_FALSE

**macro\_use** · `s-91eca86676cde011c8406ac9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L57">Original source, line 57</a>

Enclosing declaration: [IntersectSegmentPlane.ParallelLineSegment](TestCollision.cpp.md#s-961ca50d15c73bd255847865)

```cpp
ASSERT_FALSE(collision_exists)
```

```json
{
  "arguments": [
    "collision_exists"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-f7f155923b13807f4823a408"></a>

## TEST

**macro\_use** · `s-f7f155923b13807f4823a408`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L60">Original source, line 60</a>

Enclosing declaration: [IntersectSegmentSphere.HeadOn](TestCollision.cpp.md#s-14e9adb0de68be26a52e1153)

```cpp
TEST(IntersectSegmentSphere, HeadOn)
```

```json
{
  "arguments": [
    "IntersectSegmentSphere",
    "HeadOn"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-14e9adb0de68be26a52e1153"></a>

## IntersectSegmentSphere.HeadOn

**test** · `s-14e9adb0de68be26a52e1153`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L60">Original source, line 60</a>

```cpp
TEST(IntersectSegmentSphere, HeadOn)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-99d2467e146368bdf33a2b5c"></a>

## sphere\_pos

**local** · `s-99d2467e146368bdf33a2b5c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L62">Original source, line 62</a>

Enclosing declaration: [IntersectSegmentSphere.HeadOn](TestCollision.cpp.md#s-14e9adb0de68be26a52e1153)

```cpp
Vector3d sphere_pos(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-dfdd5f9e5f0a84cde3d7f98c"></a>

## sphere\_rad

**local** · `s-dfdd5f9e5f0a84cde3d7f98c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L63">Original source, line 63</a>

Enclosing declaration: [IntersectSegmentSphere.HeadOn](TestCollision.cpp.md#s-14e9adb0de68be26a52e1153)

```cpp
double sphere_rad = 1.0;
```

```json
{
  "initializer": "1.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-140dc7040ad9a1e3544d8cd1"></a>

## a

**local** · `s-140dc7040ad9a1e3544d8cd1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L64">Original source, line 64</a>

Enclosing declaration: [IntersectSegmentSphere.HeadOn](TestCollision.cpp.md#s-14e9adb0de68be26a52e1153)

```cpp
Vector3d a(10.0, 0.0, 0.0);
```

```json
{
  "initializer": "(10.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-cfc388da65c0e604b26477d0"></a>

## b

**local** · `s-cfc388da65c0e604b26477d0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L65">Original source, line 65</a>

Enclosing declaration: [IntersectSegmentSphere.HeadOn](TestCollision.cpp.md#s-14e9adb0de68be26a52e1153)

```cpp
Vector3d b(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-c7d01dfc9afa2ca6f269e55f"></a>

## collision\_point

**local** · `s-c7d01dfc9afa2ca6f269e55f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L67">Original source, line 67</a>

Enclosing declaration: [IntersectSegmentSphere.HeadOn](TestCollision.cpp.md#s-14e9adb0de68be26a52e1153)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-095073dcf7b3078f11921604"></a>

## collision\_time

**local** · `s-095073dcf7b3078f11921604`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L68">Original source, line 68</a>

Enclosing declaration: [IntersectSegmentSphere.HeadOn](TestCollision.cpp.md#s-14e9adb0de68be26a52e1153)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-bd7753360005e6d240a3b0d5"></a>

## collision\_exists

**local** · `s-bd7753360005e6d240a3b0d5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L70">Original source, line 70</a>

Enclosing declaration: [IntersectSegmentSphere.HeadOn](TestCollision.cpp.md#s-14e9adb0de68be26a52e1153)

```cpp
bool collision_exists = IntersectSegmentSphere(a, b, sphere_pos, sphere_rad, collision_point, collision_time);
```

```json
{
  "initializer": "IntersectSegmentSphere(a, b, sphere_pos, sphere_rad, collision_point, collision_time)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-eaebbbe3e0150566a28eb68b"></a>

## ASSERT\_TRUE

**macro\_use** · `s-eaebbbe3e0150566a28eb68b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L72">Original source, line 72</a>

Enclosing declaration: [IntersectSegmentSphere.HeadOn](TestCollision.cpp.md#s-14e9adb0de68be26a52e1153)

```cpp
ASSERT_TRUE(collision_exists)
```

```json
{
  "arguments": [
    "collision_exists"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-49ad57c4a3fc95ff97f5ac7d"></a>

## ASSERT\_EQ

**macro\_use** · `s-49ad57c4a3fc95ff97f5ac7d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L73">Original source, line 73</a>

Enclosing declaration: [IntersectSegmentSphere.HeadOn](TestCollision.cpp.md#s-14e9adb0de68be26a52e1153)

```cpp
ASSERT_EQ(Vector3d(1.0, 0.0, 0.0), collision_point)
```

```json
{
  "arguments": [
    "Vector3d(1.0, 0.0, 0.0)",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6ee71c123bf1b880883af6b8"></a>

## ASSERT\_EQ

**macro\_use** · `s-6ee71c123bf1b880883af6b8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L74">Original source, line 74</a>

Enclosing declaration: [IntersectSegmentSphere.HeadOn](TestCollision.cpp.md#s-14e9adb0de68be26a52e1153)

```cpp
ASSERT_EQ(0.9, collision_time)
```

```json
{
  "arguments": [
    "0.9",
    "collision_time"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-58d99a4e8e0cf26899a95f0f"></a>

## TEST

**macro\_use** · `s-58d99a4e8e0cf26899a95f0f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L77">Original source, line 77</a>

Enclosing declaration: [IntersectSegmentSphere.FromInside](TestCollision.cpp.md#s-6ab69654fc622a40cfc019da)

```cpp
TEST(IntersectSegmentSphere, FromInside)
```

```json
{
  "arguments": [
    "IntersectSegmentSphere",
    "FromInside"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6ab69654fc622a40cfc019da"></a>

## IntersectSegmentSphere.FromInside

**test** · `s-6ab69654fc622a40cfc019da`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L77">Original source, line 77</a>

```cpp
TEST(IntersectSegmentSphere, FromInside)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-3de33db458faea7e23eb2801"></a>

## sphere\_pos

**local** · `s-3de33db458faea7e23eb2801`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L79">Original source, line 79</a>

Enclosing declaration: [IntersectSegmentSphere.FromInside](TestCollision.cpp.md#s-6ab69654fc622a40cfc019da)

```cpp
Vector3d sphere_pos(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-39b76008724b9172f8207a1e"></a>

## sphere\_rad

**local** · `s-39b76008724b9172f8207a1e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L80">Original source, line 80</a>

Enclosing declaration: [IntersectSegmentSphere.FromInside](TestCollision.cpp.md#s-6ab69654fc622a40cfc019da)

```cpp
double sphere_rad = 1.0;
```

```json
{
  "initializer": "1.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-f0444778beee3a8783c62236"></a>

## a

**local** · `s-f0444778beee3a8783c62236`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L81">Original source, line 81</a>

Enclosing declaration: [IntersectSegmentSphere.FromInside](TestCollision.cpp.md#s-6ab69654fc622a40cfc019da)

```cpp
Vector3d a(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-ba99d8346a59641521ad821d"></a>

## b

**local** · `s-ba99d8346a59641521ad821d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L82">Original source, line 82</a>

Enclosing declaration: [IntersectSegmentSphere.FromInside](TestCollision.cpp.md#s-6ab69654fc622a40cfc019da)

```cpp
Vector3d b(10.0, 0.0, 0.0);
```

```json
{
  "initializer": "(10.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-8f1ea70525dc8d8a999db29d"></a>

## collision\_point

**local** · `s-8f1ea70525dc8d8a999db29d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L84">Original source, line 84</a>

Enclosing declaration: [IntersectSegmentSphere.FromInside](TestCollision.cpp.md#s-6ab69654fc622a40cfc019da)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f426545885ab195e91c5367c"></a>

## collision\_time

**local** · `s-f426545885ab195e91c5367c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L85">Original source, line 85</a>

Enclosing declaration: [IntersectSegmentSphere.FromInside](TestCollision.cpp.md#s-6ab69654fc622a40cfc019da)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-6ee5af60f051d72982c2545c"></a>

## collision\_exists

**local** · `s-6ee5af60f051d72982c2545c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L87">Original source, line 87</a>

Enclosing declaration: [IntersectSegmentSphere.FromInside](TestCollision.cpp.md#s-6ab69654fc622a40cfc019da)

```cpp
bool collision_exists = IntersectSegmentSphere(a, b, sphere_pos, sphere_rad, collision_point, collision_time);
```

```json
{
  "initializer": "IntersectSegmentSphere(a, b, sphere_pos, sphere_rad, collision_point, collision_time)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-c2ef06bcf85e1769621ea9d0"></a>

## ASSERT\_TRUE

**macro\_use** · `s-c2ef06bcf85e1769621ea9d0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L89">Original source, line 89</a>

Enclosing declaration: [IntersectSegmentSphere.FromInside](TestCollision.cpp.md#s-6ab69654fc622a40cfc019da)

```cpp
ASSERT_TRUE(collision_exists)
```

```json
{
  "arguments": [
    "collision_exists"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-89af1c3f97efb7563bfcf377"></a>

## ASSERT\_EQ

**macro\_use** · `s-89af1c3f97efb7563bfcf377`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L90">Original source, line 90</a>

Enclosing declaration: [IntersectSegmentSphere.FromInside](TestCollision.cpp.md#s-6ab69654fc622a40cfc019da)

```cpp
ASSERT_EQ(a, collision_point)
```

```json
{
  "arguments": [
    "a",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4242c292cebcc4b1aa9f0803"></a>

## ASSERT\_EQ

**macro\_use** · `s-4242c292cebcc4b1aa9f0803`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L91">Original source, line 91</a>

Enclosing declaration: [IntersectSegmentSphere.FromInside](TestCollision.cpp.md#s-6ab69654fc622a40cfc019da)

```cpp
ASSERT_EQ(0.0, collision_time)
```

```json
{
  "arguments": [
    "0.0",
    "collision_time"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-9436737c74f6f6ab68bd0dca"></a>

## TEST

**macro\_use** · `s-9436737c74f6f6ab68bd0dca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L94">Original source, line 94</a>

Enclosing declaration: [IntersectSegmentSphere.CompleteMiss](TestCollision.cpp.md#s-b9137fcc1540a0d814e555f0)

```cpp
TEST(IntersectSegmentSphere, CompleteMiss)
```

```json
{
  "arguments": [
    "IntersectSegmentSphere",
    "CompleteMiss"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b9137fcc1540a0d814e555f0"></a>

## IntersectSegmentSphere.CompleteMiss

**test** · `s-b9137fcc1540a0d814e555f0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L94">Original source, line 94</a>

```cpp
TEST(IntersectSegmentSphere, CompleteMiss)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-f44602585ba91224fcfe0a6e"></a>

## sphere\_pos

**local** · `s-f44602585ba91224fcfe0a6e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L96">Original source, line 96</a>

Enclosing declaration: [IntersectSegmentSphere.CompleteMiss](TestCollision.cpp.md#s-b9137fcc1540a0d814e555f0)

```cpp
Vector3d sphere_pos(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-5e0ab085f6363feca89d3cc5"></a>

## sphere\_rad

**local** · `s-5e0ab085f6363feca89d3cc5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L97">Original source, line 97</a>

Enclosing declaration: [IntersectSegmentSphere.CompleteMiss](TestCollision.cpp.md#s-b9137fcc1540a0d814e555f0)

```cpp
double sphere_rad = 1.0;
```

```json
{
  "initializer": "1.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-88b899f598447f993d96c273"></a>

## a

**local** · `s-88b899f598447f993d96c273`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L98">Original source, line 98</a>

Enclosing declaration: [IntersectSegmentSphere.CompleteMiss](TestCollision.cpp.md#s-b9137fcc1540a0d814e555f0)

```cpp
Vector3d a(0.0, 0.0, 7.0);
```

```json
{
  "initializer": "(0.0, 0.0, 7.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-19f81ac7e62677cc3b1694e9"></a>

## b

**local** · `s-19f81ac7e62677cc3b1694e9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L99">Original source, line 99</a>

Enclosing declaration: [IntersectSegmentSphere.CompleteMiss](TestCollision.cpp.md#s-b9137fcc1540a0d814e555f0)

```cpp
Vector3d b(0.0, 0.0, 8.0);
```

```json
{
  "initializer": "(0.0, 0.0, 8.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-eaa63bb90ee6be18f9561059"></a>

## collision\_point

**local** · `s-eaa63bb90ee6be18f9561059`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L101">Original source, line 101</a>

Enclosing declaration: [IntersectSegmentSphere.CompleteMiss](TestCollision.cpp.md#s-b9137fcc1540a0d814e555f0)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-6ec0e22b4f3b1b416acd30da"></a>

## collision\_time

**local** · `s-6ec0e22b4f3b1b416acd30da`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L102">Original source, line 102</a>

Enclosing declaration: [IntersectSegmentSphere.CompleteMiss](TestCollision.cpp.md#s-b9137fcc1540a0d814e555f0)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-5403f6be54336a950ccdc009"></a>

## collision\_exists

**local** · `s-5403f6be54336a950ccdc009`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L104">Original source, line 104</a>

Enclosing declaration: [IntersectSegmentSphere.CompleteMiss](TestCollision.cpp.md#s-b9137fcc1540a0d814e555f0)

```cpp
bool collision_exists = IntersectSegmentSphere(a, b, sphere_pos, sphere_rad, collision_point, collision_time);
```

```json
{
  "initializer": "IntersectSegmentSphere(a, b, sphere_pos, sphere_rad, collision_point, collision_time)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-101186703f7918ae1d23f093"></a>

## ASSERT\_FALSE

**macro\_use** · `s-101186703f7918ae1d23f093`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L106">Original source, line 106</a>

Enclosing declaration: [IntersectSegmentSphere.CompleteMiss](TestCollision.cpp.md#s-b9137fcc1540a0d814e555f0)

```cpp
ASSERT_FALSE(collision_exists)
```

```json
{
  "arguments": [
    "collision_exists"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-748a608b454f231d94d1ef1b"></a>

## TEST

**macro\_use** · `s-748a608b454f231d94d1ef1b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L109">Original source, line 109</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
TEST(IntersectSphereTriangle, CenterOfSphereIntersectsTriangle)
```

```json
{
  "arguments": [
    "IntersectSphereTriangle",
    "CenterOfSphereIntersectsTriangle"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-800af3c2ad0cf66d19c4e2ed"></a>

## IntersectSphereTriangle.CenterOfSphereIntersectsTriangle

**test** · `s-800af3c2ad0cf66d19c4e2ed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L109">Original source, line 109</a>

```cpp
TEST(IntersectSphereTriangle, CenterOfSphereIntersectsTriangle)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-c48c26e1f6608f38a923a533"></a>

## a

**local** · `s-c48c26e1f6608f38a923a533`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L111">Original source, line 111</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
Vector3d a(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-ab5ca02acddac17c4e3f3902"></a>

## b

**local** · `s-ab5ca02acddac17c4e3f3902`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L112">Original source, line 112</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
Vector3d b(2.0, 0.0, 0.0);
```

```json
{
  "initializer": "(2.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e225bbed67b6dd614227986d"></a>

## c

**local** · `s-e225bbed67b6dd614227986d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L113">Original source, line 113</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
Vector3d c(1.0, 2.0, 0.0);
```

```json
{
  "initializer": "(1.0, 2.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-9917fd718b2c02103650f34d"></a>

## t

**local** · `s-9917fd718b2c02103650f34d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L114">Original source, line 114</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
Triangle t(a, b, c);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(a, b, c)",
  "parenthesized_spelling": "(a, b, c)",
  "role": "declaration",
  "type": "Triangle",
  "value_declaration_evidence": [
    "s-c48c26e1f6608f38a923a533",
    "s-ab5ca02acddac17c4e3f3902",
    "s-e225bbed67b6dd614227986d"
  ]
}
```

<a id="s-1b8b4fc6492b1ace44be4ae4"></a>

## sphere\_position

**local** · `s-1b8b4fc6492b1ace44be4ae4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L116">Original source, line 116</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
Vector3d sphere_position(1.0, 1.0, 2.0);
```

```json
{
  "initializer": "(1.0, 1.0, 2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-aae6b7b2a6d84d22c39b076c"></a>

## sphere\_velocity

**local** · `s-aae6b7b2a6d84d22c39b076c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L117">Original source, line 117</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
Vector3d sphere_velocity(0.0, 0.0, -2.0);
```

```json
{
  "initializer": "(0.0, 0.0, -2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e73ec3afd158f28ed0bb4eb0"></a>

## sphere\_radius

**local** · `s-e73ec3afd158f28ed0bb4eb0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L118">Original source, line 118</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
double sphere_radius = 1.0;
```

```json
{
  "initializer": "1.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-8465e358d50789c2df95ed99"></a>

## collision\_point

**local** · `s-8465e358d50789c2df95ed99`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L120">Original source, line 120</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-1a08c595750acddfef72de1f"></a>

## collision\_time

**local** · `s-1a08c595750acddfef72de1f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L121">Original source, line 121</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-07d4b75f98f200a2544a71c8"></a>

## normal

**local** · `s-07d4b75f98f200a2544a71c8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L122">Original source, line 122</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-7e7cc483bcf329a573cb6b05"></a>

## collision\_exists

**local** · `s-7e7cc483bcf329a573cb6b05`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L124">Original source, line 124</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
bool collision_exists = IntersectSphereTriangle(sphere_position, sphere_radius, sphere_velocity, t, collision_point, collision_time, normal);
```

```json
{
  "initializer": "IntersectSphereTriangle(sphere_position, sphere_radius, sphere_velocity, t, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-5d2724b6b69482709fa27cb6"></a>

## ASSERT\_TRUE

**macro\_use** · `s-5d2724b6b69482709fa27cb6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L126">Original source, line 126</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
ASSERT_TRUE(collision_exists)
```

```json
{
  "arguments": [
    "collision_exists"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-2df8e1b5110b3428b6b72bcb"></a>

## ASSERT\_EQ

**macro\_use** · `s-2df8e1b5110b3428b6b72bcb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L127">Original source, line 127</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
ASSERT_EQ(Vector3d(1.0, 1.0, 0.0), collision_point)
```

```json
{
  "arguments": [
    "Vector3d(1.0, 1.0, 0.0)",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5ae02e80cba95650edace9d4"></a>

## ASSERT\_EQ

**macro\_use** · `s-5ae02e80cba95650edace9d4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L128">Original source, line 128</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
ASSERT_EQ(collision_time, 0.5)
```

```json
{
  "arguments": [
    "collision_time",
    "0.5"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-edaeeac2697efd184415768a"></a>

## ASSERT\_EQ

**macro\_use** · `s-edaeeac2697efd184415768a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L129">Original source, line 129</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangle](TestCollision.cpp.md#s-800af3c2ad0cf66d19c4e2ed)

```cpp
ASSERT_EQ(Vector3d(0.0, 0.0, 1.0), normal)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 0.0, 1.0)",
    "normal"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-cf11f8111426f4b7c0b5865f"></a>

## TEST

**macro\_use** · `s-cf11f8111426f4b7c0b5865f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L133">Original source, line 133</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
TEST(IntersectSphereTriangle, SphereGrazesTriangleEdge)
```

```json
{
  "arguments": [
    "IntersectSphereTriangle",
    "SphereGrazesTriangleEdge"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3e3abef9fe0df8f25756e9c9"></a>

## IntersectSphereTriangle.SphereGrazesTriangleEdge

**test** · `s-3e3abef9fe0df8f25756e9c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L133">Original source, line 133</a>

```cpp
TEST(IntersectSphereTriangle, SphereGrazesTriangleEdge)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-758aa9a40afaa2be66cf71df"></a>

## a

**local** · `s-758aa9a40afaa2be66cf71df`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L135">Original source, line 135</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
Vector3d a(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e68486586cc3fca45e5777b0"></a>

## b

**local** · `s-e68486586cc3fca45e5777b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L136">Original source, line 136</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
Vector3d b(2.0, 0.0, 0.0);
```

```json
{
  "initializer": "(2.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-87024b8d53eafd7f2fe0009d"></a>

## c

**local** · `s-87024b8d53eafd7f2fe0009d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L137">Original source, line 137</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
Vector3d c(1.0, 2.0, 0.0);
```

```json
{
  "initializer": "(1.0, 2.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-d6413e3fd9b05483b6966062"></a>

## t

**local** · `s-d6413e3fd9b05483b6966062`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L138">Original source, line 138</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
Triangle t(a, b, c);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(a, b, c)",
  "parenthesized_spelling": "(a, b, c)",
  "role": "declaration",
  "type": "Triangle",
  "value_declaration_evidence": [
    "s-758aa9a40afaa2be66cf71df",
    "s-e68486586cc3fca45e5777b0",
    "s-87024b8d53eafd7f2fe0009d"
  ]
}
```

<a id="s-5eee2f17929258a0b9362c38"></a>

## sphere\_position

**local** · `s-5eee2f17929258a0b9362c38`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L140">Original source, line 140</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
Vector3d sphere_position(0.0, -1.0, 2.0);
```

```json
{
  "initializer": "(0.0, -1.0, 2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-69eb41917111cdb2b3079b2b"></a>

## sphere\_velocity

**local** · `s-69eb41917111cdb2b3079b2b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L141">Original source, line 141</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
Vector3d sphere_velocity(0.0, 0.0, -2.0);
```

```json
{
  "initializer": "(0.0, 0.0, -2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-5992ed2ab66b16d870274e8a"></a>

## sphere\_radius

**local** · `s-5992ed2ab66b16d870274e8a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L142">Original source, line 142</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
double sphere_radius = 1.0;
```

```json
{
  "initializer": "1.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-7b9876f88080a00a14b76864"></a>

## collision\_point

**local** · `s-7b9876f88080a00a14b76864`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L144">Original source, line 144</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-4479917ab3f89cbbdd3ce21a"></a>

## collision\_time

**local** · `s-4479917ab3f89cbbdd3ce21a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L145">Original source, line 145</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-a243aaf7a81d705a1db6216c"></a>

## normal

**local** · `s-a243aaf7a81d705a1db6216c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L146">Original source, line 146</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-a8c05a60ebfca9989aadfb1f"></a>

## collision\_exists

**local** · `s-a8c05a60ebfca9989aadfb1f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L148">Original source, line 148</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
bool collision_exists = IntersectSphereTriangle(sphere_position, sphere_radius, sphere_velocity, t, collision_point, collision_time, normal);
```

```json
{
  "initializer": "IntersectSphereTriangle(sphere_position, sphere_radius, sphere_velocity, t, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-f4615646bccf4b0e90e432d7"></a>

## ASSERT\_TRUE

**macro\_use** · `s-f4615646bccf4b0e90e432d7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L150">Original source, line 150</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
ASSERT_TRUE(collision_exists)
```

```json
{
  "arguments": [
    "collision_exists"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-92865b36a81003cbbfdf4d1c"></a>

## ASSERT\_EQ

**macro\_use** · `s-92865b36a81003cbbfdf4d1c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L151">Original source, line 151</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
ASSERT_EQ(Vector3d(0.0, 0.0, 0.0), collision_point)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 0.0, 0.0)",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bb17d019102f9d6e99c73cff"></a>

## ASSERT\_EQ

**macro\_use** · `s-bb17d019102f9d6e99c73cff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L152">Original source, line 152</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
ASSERT_EQ(collision_time, 1.0)
```

```json
{
  "arguments": [
    "collision_time",
    "1.0"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-184c07c171e80df61092cf7c"></a>

## ASSERT\_EQ

**macro\_use** · `s-184c07c171e80df61092cf7c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L153">Original source, line 153</a>

Enclosing declaration: [IntersectSphereTriangle.SphereGrazesTriangleEdge](TestCollision.cpp.md#s-3e3abef9fe0df8f25756e9c9)

```cpp
ASSERT_EQ(Vector3d(0.0, -1.0, 0.0), normal)
```

```json
{
  "arguments": [
    "Vector3d(0.0, -1.0, 0.0)",
    "normal"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-c8f6f4eeb28f7b33bc59c893"></a>

## TEST

**macro\_use** · `s-c8f6f4eeb28f7b33bc59c893`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L156">Original source, line 156</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangleFromTheWrongSide](TestCollision.cpp.md#s-65bee6c96d17e96868220378)

```cpp
TEST(IntersectSphereTriangle, CenterOfSphereIntersectsTriangleFromTheWrongSide)
```

```json
{
  "arguments": [
    "IntersectSphereTriangle",
    "CenterOfSphereIntersectsTriangleFromTheWrongSide"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-65bee6c96d17e96868220378"></a>

## IntersectSphereTriangle.CenterOfSphereIntersectsTriangleFromTheWrongSide

**test** · `s-65bee6c96d17e96868220378`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L156">Original source, line 156</a>

```cpp
TEST(IntersectSphereTriangle, CenterOfSphereIntersectsTriangleFromTheWrongSide)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-38044d297cca3c8084bdae1a"></a>

## a

**local** · `s-38044d297cca3c8084bdae1a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L158">Original source, line 158</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangleFromTheWrongSide](TestCollision.cpp.md#s-65bee6c96d17e96868220378)

```cpp
Vector3d a(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-6dc8fe4268d66f722502cc22"></a>

## b

**local** · `s-6dc8fe4268d66f722502cc22`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L159">Original source, line 159</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangleFromTheWrongSide](TestCollision.cpp.md#s-65bee6c96d17e96868220378)

```cpp
Vector3d b(2.0, 0.0, 0.0);
```

```json
{
  "initializer": "(2.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-48d17c3b000e86551200e6ac"></a>

## c

**local** · `s-48d17c3b000e86551200e6ac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L160">Original source, line 160</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangleFromTheWrongSide](TestCollision.cpp.md#s-65bee6c96d17e96868220378)

```cpp
Vector3d c(1.0, 2.0, 0.0);
```

```json
{
  "initializer": "(1.0, 2.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-a7c35c2ee8059e5deedf61d2"></a>

## t

**local** · `s-a7c35c2ee8059e5deedf61d2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L161">Original source, line 161</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangleFromTheWrongSide](TestCollision.cpp.md#s-65bee6c96d17e96868220378)

```cpp
Triangle t(c, b, a);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(c, b, a)",
  "parenthesized_spelling": "(c, b, a)",
  "role": "declaration",
  "type": "Triangle",
  "value_declaration_evidence": [
    "s-38044d297cca3c8084bdae1a",
    "s-6dc8fe4268d66f722502cc22",
    "s-48d17c3b000e86551200e6ac"
  ]
}
```

<a id="s-c555db6a82619ebe5233604d"></a>

## sphere\_position

**local** · `s-c555db6a82619ebe5233604d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L163">Original source, line 163</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangleFromTheWrongSide](TestCollision.cpp.md#s-65bee6c96d17e96868220378)

```cpp
Vector3d sphere_position(1.0, 1.0, 2.0);
```

```json
{
  "initializer": "(1.0, 1.0, 2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-96f0dc4509724ec6a54f3c72"></a>

## sphere\_velocity

**local** · `s-96f0dc4509724ec6a54f3c72`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L164">Original source, line 164</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangleFromTheWrongSide](TestCollision.cpp.md#s-65bee6c96d17e96868220378)

```cpp
Vector3d sphere_velocity(0.0, 0.0, -2.0);
```

```json
{
  "initializer": "(0.0, 0.0, -2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e100f20081f463eac8e62252"></a>

## normal

**local** · `s-e100f20081f463eac8e62252`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L165">Original source, line 165</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangleFromTheWrongSide](TestCollision.cpp.md#s-65bee6c96d17e96868220378)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-baab022eec3a1436188e1a3f"></a>

## sphere\_radius

**local** · `s-baab022eec3a1436188e1a3f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L166">Original source, line 166</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangleFromTheWrongSide](TestCollision.cpp.md#s-65bee6c96d17e96868220378)

```cpp
double sphere_radius = 1.0;
```

```json
{
  "initializer": "1.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-1d6ca76de79d96484bbf807d"></a>

## collision\_point

**local** · `s-1d6ca76de79d96484bbf807d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L168">Original source, line 168</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangleFromTheWrongSide](TestCollision.cpp.md#s-65bee6c96d17e96868220378)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-53de5e213318f053a7533ce7"></a>

## collision\_time

**local** · `s-53de5e213318f053a7533ce7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L169">Original source, line 169</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangleFromTheWrongSide](TestCollision.cpp.md#s-65bee6c96d17e96868220378)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-ab5207cc50bf8055aa705834"></a>

## collision\_exists

**local** · `s-ab5207cc50bf8055aa705834`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L171">Original source, line 171</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangleFromTheWrongSide](TestCollision.cpp.md#s-65bee6c96d17e96868220378)

```cpp
bool collision_exists = IntersectSphereTriangle(sphere_position, sphere_radius, sphere_velocity, t, collision_point, collision_time, normal);
```

```json
{
  "initializer": "IntersectSphereTriangle(sphere_position, sphere_radius, sphere_velocity, t, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-a5191de89f4b616f046a0454"></a>

## ASSERT\_FALSE

**macro\_use** · `s-a5191de89f4b616f046a0454`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L173">Original source, line 173</a>

Enclosing declaration: [IntersectSphereTriangle.CenterOfSphereIntersectsTriangleFromTheWrongSide](TestCollision.cpp.md#s-65bee6c96d17e96868220378)

```cpp
ASSERT_FALSE(collision_exists)
```

```json
{
  "arguments": [
    "collision_exists"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e31a1cfd961ad925b2d42268"></a>

## TEST

**macro\_use** · `s-e31a1cfd961ad925b2d42268`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L176">Original source, line 176</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectPlane](TestCollision.cpp.md#s-09e032aee9a8a5d126b6cf82)

```cpp
TEST(IntersectSphereTriangle, SphereDoesNotIntersectPlane)
```

```json
{
  "arguments": [
    "IntersectSphereTriangle",
    "SphereDoesNotIntersectPlane"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-09e032aee9a8a5d126b6cf82"></a>

## IntersectSphereTriangle.SphereDoesNotIntersectPlane

**test** · `s-09e032aee9a8a5d126b6cf82`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L176">Original source, line 176</a>

```cpp
TEST(IntersectSphereTriangle, SphereDoesNotIntersectPlane)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-01ddf4c742fba499e2b8130a"></a>

## a

**local** · `s-01ddf4c742fba499e2b8130a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L178">Original source, line 178</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectPlane](TestCollision.cpp.md#s-09e032aee9a8a5d126b6cf82)

```cpp
Vector3d a(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-553eda36bf25f777f8d0f549"></a>

## b

**local** · `s-553eda36bf25f777f8d0f549`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L179">Original source, line 179</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectPlane](TestCollision.cpp.md#s-09e032aee9a8a5d126b6cf82)

```cpp
Vector3d b(2.0, 0.0, 0.0);
```

```json
{
  "initializer": "(2.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-57eeae8514e078c817370611"></a>

## c

**local** · `s-57eeae8514e078c817370611`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L180">Original source, line 180</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectPlane](TestCollision.cpp.md#s-09e032aee9a8a5d126b6cf82)

```cpp
Vector3d c(1.0, 2.0, 0.0);
```

```json
{
  "initializer": "(1.0, 2.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-40e5399687122411ac31d62b"></a>

## t

**local** · `s-40e5399687122411ac31d62b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L181">Original source, line 181</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectPlane](TestCollision.cpp.md#s-09e032aee9a8a5d126b6cf82)

```cpp
Triangle t(a, b, c);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(a, b, c)",
  "parenthesized_spelling": "(a, b, c)",
  "role": "declaration",
  "type": "Triangle",
  "value_declaration_evidence": [
    "s-01ddf4c742fba499e2b8130a",
    "s-553eda36bf25f777f8d0f549",
    "s-57eeae8514e078c817370611"
  ]
}
```

<a id="s-a29d6a3d81bf55bb783eebf0"></a>

## sphere\_position

**local** · `s-a29d6a3d81bf55bb783eebf0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L183">Original source, line 183</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectPlane](TestCollision.cpp.md#s-09e032aee9a8a5d126b6cf82)

```cpp
Vector3d sphere_position(1.0, 1.0, 2.0);
```

```json
{
  "initializer": "(1.0, 1.0, 2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-d5978452abed6e2577cc0d24"></a>

## sphere\_velocity

**local** · `s-d5978452abed6e2577cc0d24`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L184">Original source, line 184</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectPlane](TestCollision.cpp.md#s-09e032aee9a8a5d126b6cf82)

```cpp
Vector3d sphere_velocity(0.0, 100.0, 0.0);
```

```json
{
  "initializer": "(0.0, 100.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-89a3f20ac56f30b6fc206345"></a>

## sphere\_radius

**local** · `s-89a3f20ac56f30b6fc206345`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L185">Original source, line 185</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectPlane](TestCollision.cpp.md#s-09e032aee9a8a5d126b6cf82)

```cpp
double sphere_radius = 1.0;
```

```json
{
  "initializer": "1.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-a1a1b938882463ce20bac4e2"></a>

## collision\_point

**local** · `s-a1a1b938882463ce20bac4e2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L187">Original source, line 187</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectPlane](TestCollision.cpp.md#s-09e032aee9a8a5d126b6cf82)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-9b8792c084e683eb97c1a5c2"></a>

## collision\_time

**local** · `s-9b8792c084e683eb97c1a5c2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L188">Original source, line 188</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectPlane](TestCollision.cpp.md#s-09e032aee9a8a5d126b6cf82)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-61420b5f72f8ea3db097ed6d"></a>

## normal

**local** · `s-61420b5f72f8ea3db097ed6d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L189">Original source, line 189</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectPlane](TestCollision.cpp.md#s-09e032aee9a8a5d126b6cf82)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-bf4ee7e9200308253137a27f"></a>

## collision\_exists

**local** · `s-bf4ee7e9200308253137a27f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L191">Original source, line 191</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectPlane](TestCollision.cpp.md#s-09e032aee9a8a5d126b6cf82)

```cpp
bool collision_exists = IntersectSphereTriangle(sphere_position, sphere_radius, sphere_velocity, t, collision_point, collision_time, normal);
```

```json
{
  "initializer": "IntersectSphereTriangle(sphere_position, sphere_radius, sphere_velocity, t, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-c4fb474674cb322a1e6da0d7"></a>

## ASSERT\_FALSE

**macro\_use** · `s-c4fb474674cb322a1e6da0d7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L193">Original source, line 193</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectPlane](TestCollision.cpp.md#s-09e032aee9a8a5d126b6cf82)

```cpp
ASSERT_FALSE(collision_exists)
```

```json
{
  "arguments": [
    "collision_exists"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-38a1d8978735894132b55112"></a>

## TEST

**macro\_use** · `s-38a1d8978735894132b55112`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L196">Original source, line 196</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectTriangle](TestCollision.cpp.md#s-65f45775317884459f3f47ef)

```cpp
TEST(IntersectSphereTriangle, SphereDoesNotIntersectTriangle)
```

```json
{
  "arguments": [
    "IntersectSphereTriangle",
    "SphereDoesNotIntersectTriangle"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-65f45775317884459f3f47ef"></a>

## IntersectSphereTriangle.SphereDoesNotIntersectTriangle

**test** · `s-65f45775317884459f3f47ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L196">Original source, line 196</a>

```cpp
TEST(IntersectSphereTriangle, SphereDoesNotIntersectTriangle)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-e3726aa5a638c19c00fc0e31"></a>

## a

**local** · `s-e3726aa5a638c19c00fc0e31`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L198">Original source, line 198</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectTriangle](TestCollision.cpp.md#s-65f45775317884459f3f47ef)

```cpp
Vector3d a(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-60e55a1fc15bbcf9b27f2a26"></a>

## b

**local** · `s-60e55a1fc15bbcf9b27f2a26`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L199">Original source, line 199</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectTriangle](TestCollision.cpp.md#s-65f45775317884459f3f47ef)

```cpp
Vector3d b(2.0, 0.0, 0.0);
```

```json
{
  "initializer": "(2.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-97c2fb93a814ba11895a761b"></a>

## c

**local** · `s-97c2fb93a814ba11895a761b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L200">Original source, line 200</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectTriangle](TestCollision.cpp.md#s-65f45775317884459f3f47ef)

```cpp
Vector3d c(1.0, 2.0, 0.0);
```

```json
{
  "initializer": "(1.0, 2.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-43630548be344085642acec6"></a>

## t

**local** · `s-43630548be344085642acec6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L201">Original source, line 201</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectTriangle](TestCollision.cpp.md#s-65f45775317884459f3f47ef)

```cpp
Triangle t(a, b, c);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(a, b, c)",
  "parenthesized_spelling": "(a, b, c)",
  "role": "declaration",
  "type": "Triangle",
  "value_declaration_evidence": [
    "s-e3726aa5a638c19c00fc0e31",
    "s-60e55a1fc15bbcf9b27f2a26",
    "s-97c2fb93a814ba11895a761b"
  ]
}
```

<a id="s-a8a88e1215df62d14145b403"></a>

## sphere\_position

**local** · `s-a8a88e1215df62d14145b403`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L203">Original source, line 203</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectTriangle](TestCollision.cpp.md#s-65f45775317884459f3f47ef)

```cpp
Vector3d sphere_position(100.0, 1.0, 1.0);
```

```json
{
  "initializer": "(100.0, 1.0, 1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-01a9e64e97f250279f7c03c2"></a>

## sphere\_velocity

**local** · `s-01a9e64e97f250279f7c03c2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L204">Original source, line 204</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectTriangle](TestCollision.cpp.md#s-65f45775317884459f3f47ef)

```cpp
Vector3d sphere_velocity(0.0, 0.0, -2.0);
```

```json
{
  "initializer": "(0.0, 0.0, -2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-57ca69f3a3a321befc5912e0"></a>

## sphere\_radius

**local** · `s-57ca69f3a3a321befc5912e0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L205">Original source, line 205</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectTriangle](TestCollision.cpp.md#s-65f45775317884459f3f47ef)

```cpp
double sphere_radius = 1.0;
```

```json
{
  "initializer": "1.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-338de28ace61fedb0e53fbab"></a>

## collision\_point

**local** · `s-338de28ace61fedb0e53fbab`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L207">Original source, line 207</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectTriangle](TestCollision.cpp.md#s-65f45775317884459f3f47ef)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e0cbbcf30b055f7301e03465"></a>

## collision\_time

**local** · `s-e0cbbcf30b055f7301e03465`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L208">Original source, line 208</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectTriangle](TestCollision.cpp.md#s-65f45775317884459f3f47ef)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-cc9f91d93efa4052d4b84b3f"></a>

## normal

**local** · `s-cc9f91d93efa4052d4b84b3f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L209">Original source, line 209</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectTriangle](TestCollision.cpp.md#s-65f45775317884459f3f47ef)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-624534c24253f62109e4d01d"></a>

## collision\_exists

**local** · `s-624534c24253f62109e4d01d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L211">Original source, line 211</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectTriangle](TestCollision.cpp.md#s-65f45775317884459f3f47ef)

```cpp
bool collision_exists = IntersectSphereTriangle(sphere_position, sphere_radius, sphere_velocity, t, collision_point, collision_time, normal);
```

```json
{
  "initializer": "IntersectSphereTriangle(sphere_position, sphere_radius, sphere_velocity, t, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-adb664a79ba13fa4ae596684"></a>

## ASSERT\_FALSE

**macro\_use** · `s-adb664a79ba13fa4ae596684`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestCollision.cpp#L213">Original source, line 213</a>

Enclosing declaration: [IntersectSphereTriangle.SphereDoesNotIntersectTriangle](TestCollision.cpp.md#s-65f45775317884459f3f47ef)

```cpp
ASSERT_FALSE(collision_exists)
```

```json
{
  "arguments": [
    "collision_exists"
  ],
  "resolution": "recognized_source_form"
}
```
