# tests/TestTriangle.cpp

Source SHA-256: `d83861fc6b46824f3ff5d59196e1e1188c7909a140ad751003949ee28e1c1d92`

[Catalog](../../index.md)

<a id="s-c8c172859e7708c6491d4da2"></a>

## "StdAfx.h"

**include** · `s-c8c172859e7708c6491d4da2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-c0c4fa61ef6a886d46fdb564"></a>

## TEST

**macro\_use** · `s-c0c4fa61ef6a886d46fdb564`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L5">Original source, line 5</a>

Enclosing declaration: [Triangle.CanCreate](TestTriangle.cpp.md#s-520e9f37a466a094ad1a1ada)

```cpp
TEST(Triangle, CanCreate)
```

```json
{
  "arguments": [
    "Triangle",
    "CanCreate"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-520e9f37a466a094ad1a1ada"></a>

## Triangle.CanCreate

**test** · `s-520e9f37a466a094ad1a1ada`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L5">Original source, line 5</a>

```cpp
TEST(Triangle, CanCreate)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-36a30a950a91f172951e11c2"></a>

## a

**local** · `s-36a30a950a91f172951e11c2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L7">Original source, line 7</a>

Enclosing declaration: [Triangle.CanCreate](TestTriangle.cpp.md#s-520e9f37a466a094ad1a1ada)

```cpp
Vector3d a(1.0, 2.0, 3.0);
```

```json
{
  "initializer": "(1.0, 2.0, 3.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-b5c1415fc6e6aae680d93d9f"></a>

## b

**local** · `s-b5c1415fc6e6aae680d93d9f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L8">Original source, line 8</a>

Enclosing declaration: [Triangle.CanCreate](TestTriangle.cpp.md#s-520e9f37a466a094ad1a1ada)

```cpp
Vector3d b(4.0, 5.0, 6.0);
```

```json
{
  "initializer": "(4.0, 5.0, 6.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-46a41e3f3a856b6a606b8a30"></a>

## c

**local** · `s-46a41e3f3a856b6a606b8a30`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L9">Original source, line 9</a>

Enclosing declaration: [Triangle.CanCreate](TestTriangle.cpp.md#s-520e9f37a466a094ad1a1ada)

```cpp
Vector3d c(7.0, 8.0, 9.0);
```

```json
{
  "initializer": "(7.0, 8.0, 9.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e1998350cc0dc1080ec7ad48"></a>

## t

**local** · `s-e1998350cc0dc1080ec7ad48`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L10">Original source, line 10</a>

Enclosing declaration: [Triangle.CanCreate](TestTriangle.cpp.md#s-520e9f37a466a094ad1a1ada)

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
    "s-36a30a950a91f172951e11c2",
    "s-b5c1415fc6e6aae680d93d9f",
    "s-46a41e3f3a856b6a606b8a30"
  ]
}
```

<a id="s-ff6057503a367e2722db731e"></a>

## ASSERT\_EQ

**macro\_use** · `s-ff6057503a367e2722db731e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L11">Original source, line 11</a>

Enclosing declaration: [Triangle.CanCreate](TestTriangle.cpp.md#s-520e9f37a466a094ad1a1ada)

```cpp
ASSERT_EQ(a, t.a)
```

```json
{
  "arguments": [
    "a",
    "t.a"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-28efb5f9473bcd2e9ac1c01c"></a>

## ASSERT\_EQ

**macro\_use** · `s-28efb5f9473bcd2e9ac1c01c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L12">Original source, line 12</a>

Enclosing declaration: [Triangle.CanCreate](TestTriangle.cpp.md#s-520e9f37a466a094ad1a1ada)

```cpp
ASSERT_EQ(b, t.b)
```

```json
{
  "arguments": [
    "b",
    "t.b"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8b596c1bc5fbc9b55dcb5969"></a>

## ASSERT\_EQ

**macro\_use** · `s-8b596c1bc5fbc9b55dcb5969`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L13">Original source, line 13</a>

Enclosing declaration: [Triangle.CanCreate](TestTriangle.cpp.md#s-520e9f37a466a094ad1a1ada)

```cpp
ASSERT_EQ(c, t.c)
```

```json
{
  "arguments": [
    "c",
    "t.c"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-20e1b4cf5c44244860335024"></a>

## TEST

**macro\_use** · `s-20e1b4cf5c44244860335024`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L16">Original source, line 16</a>

Enclosing declaration: [Triangle.GetNormal](TestTriangle.cpp.md#s-cef830029e94166100f6440a)

```cpp
TEST(Triangle, GetNormal)
```

```json
{
  "arguments": [
    "Triangle",
    "GetNormal"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-cef830029e94166100f6440a"></a>

## Triangle.GetNormal

**test** · `s-cef830029e94166100f6440a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L16">Original source, line 16</a>

```cpp
TEST(Triangle, GetNormal)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-73e81285aa7da8bbf0fe444e"></a>

## a

**local** · `s-73e81285aa7da8bbf0fe444e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L18">Original source, line 18</a>

Enclosing declaration: [Triangle.GetNormal](TestTriangle.cpp.md#s-cef830029e94166100f6440a)

```cpp
Vector3d a(0.0, 0.0, 1.0);
```

```json
{
  "initializer": "(0.0, 0.0, 1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-94043d4aa07a525573f5983f"></a>

## b

**local** · `s-94043d4aa07a525573f5983f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L19">Original source, line 19</a>

Enclosing declaration: [Triangle.GetNormal](TestTriangle.cpp.md#s-cef830029e94166100f6440a)

```cpp
Vector3d b(1.0, 0.0, 2.0);
```

```json
{
  "initializer": "(1.0, 0.0, 2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-2e3ad197e89c62c600dc3001"></a>

## c

**local** · `s-2e3ad197e89c62c600dc3001`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L20">Original source, line 20</a>

Enclosing declaration: [Triangle.GetNormal](TestTriangle.cpp.md#s-cef830029e94166100f6440a)

```cpp
Vector3d c(2.0, 0.0, 1.0);
```

```json
{
  "initializer": "(2.0, 0.0, 1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-5308a6cf7f8dc8a7fc8d9f8f"></a>

## t

**local** · `s-5308a6cf7f8dc8a7fc8d9f8f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L21">Original source, line 21</a>

Enclosing declaration: [Triangle.GetNormal](TestTriangle.cpp.md#s-cef830029e94166100f6440a)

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
    "s-73e81285aa7da8bbf0fe444e",
    "s-94043d4aa07a525573f5983f",
    "s-2e3ad197e89c62c600dc3001"
  ]
}
```

<a id="s-2dc7fe64d1798117de1ccddd"></a>

## expected

**local** · `s-2dc7fe64d1798117de1ccddd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L22">Original source, line 22</a>

Enclosing declaration: [Triangle.GetNormal](TestTriangle.cpp.md#s-cef830029e94166100f6440a)

```cpp
Vector3d expected = Vector3d(0.0, 1.0, 0.0);
```

```json
{
  "initializer": "Vector3d(0.0, 1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-5f43a5494824262dd805ab74"></a>

## actual

**local** · `s-5f43a5494824262dd805ab74`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L23">Original source, line 23</a>

Enclosing declaration: [Triangle.GetNormal](TestTriangle.cpp.md#s-cef830029e94166100f6440a)

```cpp
Vector3d actual = t.GetNormal();
```

```json
{
  "initializer": "t.GetNormal()",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-a7f3bbab62c34ac20a984064"></a>

## ASSERT\_EQ

**macro\_use** · `s-a7f3bbab62c34ac20a984064`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L24">Original source, line 24</a>

Enclosing declaration: [Triangle.GetNormal](TestTriangle.cpp.md#s-cef830029e94166100f6440a)

```cpp
ASSERT_EQ(expected.x, actual.x)
```

```json
{
  "arguments": [
    "expected.x",
    "actual.x"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-94fa022183c498f21843b26d"></a>

## ASSERT\_EQ

**macro\_use** · `s-94fa022183c498f21843b26d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L25">Original source, line 25</a>

Enclosing declaration: [Triangle.GetNormal](TestTriangle.cpp.md#s-cef830029e94166100f6440a)

```cpp
ASSERT_EQ(expected.y, actual.y)
```

```json
{
  "arguments": [
    "expected.y",
    "actual.y"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-578156e0f1f10927c7d09952"></a>

## ASSERT\_EQ

**macro\_use** · `s-578156e0f1f10927c7d09952`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L26">Original source, line 26</a>

Enclosing declaration: [Triangle.GetNormal](TestTriangle.cpp.md#s-cef830029e94166100f6440a)

```cpp
ASSERT_EQ(expected.z, actual.z)
```

```json
{
  "arguments": [
    "expected.z",
    "actual.z"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bd43d7c6a457bf84f407418c"></a>

## TEST

**macro\_use** · `s-bd43d7c6a457bf84f407418c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L29">Original source, line 29</a>

Enclosing declaration: [PointInTriangle.CenterOfTriangle](TestTriangle.cpp.md#s-9d62a92ee06dfb73c727c8f3)

```cpp
TEST(PointInTriangle, CenterOfTriangle)
```

```json
{
  "arguments": [
    "PointInTriangle",
    "CenterOfTriangle"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-9d62a92ee06dfb73c727c8f3"></a>

## PointInTriangle.CenterOfTriangle

**test** · `s-9d62a92ee06dfb73c727c8f3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L29">Original source, line 29</a>

```cpp
TEST(PointInTriangle, CenterOfTriangle)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-6af334d33312bd2bd943a78c"></a>

## a

**local** · `s-6af334d33312bd2bd943a78c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L31">Original source, line 31</a>

Enclosing declaration: [PointInTriangle.CenterOfTriangle](TestTriangle.cpp.md#s-9d62a92ee06dfb73c727c8f3)

```cpp
Vector3d a(0.0, 0.0, 1.0);
```

```json
{
  "initializer": "(0.0, 0.0, 1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-765aa3bf3a821902a5a9b5b9"></a>

## b

**local** · `s-765aa3bf3a821902a5a9b5b9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L32">Original source, line 32</a>

Enclosing declaration: [PointInTriangle.CenterOfTriangle](TestTriangle.cpp.md#s-9d62a92ee06dfb73c727c8f3)

```cpp
Vector3d b(1.0, 0.0, 2.0);
```

```json
{
  "initializer": "(1.0, 0.0, 2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e8607144ec8def59d7808137"></a>

## c

**local** · `s-e8607144ec8def59d7808137`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L33">Original source, line 33</a>

Enclosing declaration: [PointInTriangle.CenterOfTriangle](TestTriangle.cpp.md#s-9d62a92ee06dfb73c727c8f3)

```cpp
Vector3d c(2.0, 0.0, 1.0);
```

```json
{
  "initializer": "(2.0, 0.0, 1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f591198313753ab4f4499864"></a>

## t

**local** · `s-f591198313753ab4f4499864`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L34">Original source, line 34</a>

Enclosing declaration: [PointInTriangle.CenterOfTriangle](TestTriangle.cpp.md#s-9d62a92ee06dfb73c727c8f3)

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
    "s-6af334d33312bd2bd943a78c",
    "s-765aa3bf3a821902a5a9b5b9",
    "s-e8607144ec8def59d7808137"
  ]
}
```

<a id="s-1ad029fff45e67b56aec6865"></a>

## p

**local** · `s-1ad029fff45e67b56aec6865`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L35">Original source, line 35</a>

Enclosing declaration: [PointInTriangle.CenterOfTriangle](TestTriangle.cpp.md#s-9d62a92ee06dfb73c727c8f3)

```cpp
Vector3d p(1.0, 0.0, 1.0);
```

```json
{
  "initializer": "(1.0, 0.0, 1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-bced0034f4148f5be1e263da"></a>

## ASSERT\_TRUE

**macro\_use** · `s-bced0034f4148f5be1e263da`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L36">Original source, line 36</a>

Enclosing declaration: [PointInTriangle.CenterOfTriangle](TestTriangle.cpp.md#s-9d62a92ee06dfb73c727c8f3)

```cpp
ASSERT_TRUE(t.ContainsPoint(p))
```

```json
{
  "arguments": [
    "t.ContainsPoint(p)"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-c9f0ec454052a5c0143bbf09"></a>

## TEST

**macro\_use** · `s-c9f0ec454052a5c0143bbf09`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L39">Original source, line 39</a>

Enclosing declaration: [PointInTriangle.OutsideAB](TestTriangle.cpp.md#s-abf958d64435de256f2027a1)

```cpp
TEST(PointInTriangle, OutsideAB)
```

```json
{
  "arguments": [
    "PointInTriangle",
    "OutsideAB"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-abf958d64435de256f2027a1"></a>

## PointInTriangle.OutsideAB

**test** · `s-abf958d64435de256f2027a1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L39">Original source, line 39</a>

```cpp
TEST(PointInTriangle, OutsideAB)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-c5b15119d987ae3f79a5a7f3"></a>

## a

**local** · `s-c5b15119d987ae3f79a5a7f3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L41">Original source, line 41</a>

Enclosing declaration: [PointInTriangle.OutsideAB](TestTriangle.cpp.md#s-abf958d64435de256f2027a1)

```cpp
Vector3d a(0.0, 0.0, 1.0);
```

```json
{
  "initializer": "(0.0, 0.0, 1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-33e578f1c03db2c1f02f605a"></a>

## b

**local** · `s-33e578f1c03db2c1f02f605a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L42">Original source, line 42</a>

Enclosing declaration: [PointInTriangle.OutsideAB](TestTriangle.cpp.md#s-abf958d64435de256f2027a1)

```cpp
Vector3d b(1.0, 0.0, 2.0);
```

```json
{
  "initializer": "(1.0, 0.0, 2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-bcf8bbe5f96b3beaab8b99af"></a>

## c

**local** · `s-bcf8bbe5f96b3beaab8b99af`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L43">Original source, line 43</a>

Enclosing declaration: [PointInTriangle.OutsideAB](TestTriangle.cpp.md#s-abf958d64435de256f2027a1)

```cpp
Vector3d c(2.0, 0.0, 1.0);
```

```json
{
  "initializer": "(2.0, 0.0, 1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-2e8912cfef4dae794f47a95d"></a>

## t

**local** · `s-2e8912cfef4dae794f47a95d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L44">Original source, line 44</a>

Enclosing declaration: [PointInTriangle.OutsideAB](TestTriangle.cpp.md#s-abf958d64435de256f2027a1)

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
    "s-c5b15119d987ae3f79a5a7f3",
    "s-33e578f1c03db2c1f02f605a",
    "s-bcf8bbe5f96b3beaab8b99af"
  ]
}
```

<a id="s-a31119742daa213b02822b1c"></a>

## p

**local** · `s-a31119742daa213b02822b1c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L45">Original source, line 45</a>

Enclosing declaration: [PointInTriangle.OutsideAB](TestTriangle.cpp.md#s-abf958d64435de256f2027a1)

```cpp
Vector3d p(1.5, 0.0, 2.0);
```

```json
{
  "initializer": "(1.5, 0.0, 2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-69e6cb2b1418d18b7dc0d334"></a>

## ASSERT\_FALSE

**macro\_use** · `s-69e6cb2b1418d18b7dc0d334`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L46">Original source, line 46</a>

Enclosing declaration: [PointInTriangle.OutsideAB](TestTriangle.cpp.md#s-abf958d64435de256f2027a1)

```cpp
ASSERT_FALSE(t.ContainsPoint(p))
```

```json
{
  "arguments": [
    "t.ContainsPoint(p)"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-1f733e80cd64187df8642059"></a>

## TEST

**macro\_use** · `s-1f733e80cd64187df8642059`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L49">Original source, line 49</a>

Enclosing declaration: [PointInTriangle.OutsideAC](TestTriangle.cpp.md#s-2b55f9b7928e2ad05d0b6629)

```cpp
TEST(PointInTriangle, OutsideAC)
```

```json
{
  "arguments": [
    "PointInTriangle",
    "OutsideAC"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-2b55f9b7928e2ad05d0b6629"></a>

## PointInTriangle.OutsideAC

**test** · `s-2b55f9b7928e2ad05d0b6629`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L49">Original source, line 49</a>

```cpp
TEST(PointInTriangle, OutsideAC)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-142f42a6363e4cb7295d320b"></a>

## a

**local** · `s-142f42a6363e4cb7295d320b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L51">Original source, line 51</a>

Enclosing declaration: [PointInTriangle.OutsideAC](TestTriangle.cpp.md#s-2b55f9b7928e2ad05d0b6629)

```cpp
Vector3d a(0.0, 0.0, 1.0);
```

```json
{
  "initializer": "(0.0, 0.0, 1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-af35d11db821be2a7e1b6a4a"></a>

## b

**local** · `s-af35d11db821be2a7e1b6a4a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L52">Original source, line 52</a>

Enclosing declaration: [PointInTriangle.OutsideAC](TestTriangle.cpp.md#s-2b55f9b7928e2ad05d0b6629)

```cpp
Vector3d b(1.0, 0.0, 2.0);
```

```json
{
  "initializer": "(1.0, 0.0, 2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e78512a2e46451f22cbcd2a1"></a>

## c

**local** · `s-e78512a2e46451f22cbcd2a1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L53">Original source, line 53</a>

Enclosing declaration: [PointInTriangle.OutsideAC](TestTriangle.cpp.md#s-2b55f9b7928e2ad05d0b6629)

```cpp
Vector3d c(2.0, 0.0, 1.0);
```

```json
{
  "initializer": "(2.0, 0.0, 1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-05c2132f046cd4c4b2238425"></a>

## t

**local** · `s-05c2132f046cd4c4b2238425`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L54">Original source, line 54</a>

Enclosing declaration: [PointInTriangle.OutsideAC](TestTriangle.cpp.md#s-2b55f9b7928e2ad05d0b6629)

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
    "s-142f42a6363e4cb7295d320b",
    "s-af35d11db821be2a7e1b6a4a",
    "s-e78512a2e46451f22cbcd2a1"
  ]
}
```

<a id="s-1ddf62749dd2d33c4282b62e"></a>

## p

**local** · `s-1ddf62749dd2d33c4282b62e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L55">Original source, line 55</a>

Enclosing declaration: [PointInTriangle.OutsideAC](TestTriangle.cpp.md#s-2b55f9b7928e2ad05d0b6629)

```cpp
Vector3d p(1.0, 0.0, 0.5);
```

```json
{
  "initializer": "(1.0, 0.0, 0.5)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-18d9312326a63f4f0d80e140"></a>

## ASSERT\_FALSE

**macro\_use** · `s-18d9312326a63f4f0d80e140`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L56">Original source, line 56</a>

Enclosing declaration: [PointInTriangle.OutsideAC](TestTriangle.cpp.md#s-2b55f9b7928e2ad05d0b6629)

```cpp
ASSERT_FALSE(t.ContainsPoint(p))
```

```json
{
  "arguments": [
    "t.ContainsPoint(p)"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7f3a067e1171fb5a3c02faa8"></a>

## TEST

**macro\_use** · `s-7f3a067e1171fb5a3c02faa8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L59">Original source, line 59</a>

Enclosing declaration: [PointInTriangle.OutsideBC](TestTriangle.cpp.md#s-1d1eba8a514270f1eec7070c)

```cpp
TEST(PointInTriangle, OutsideBC)
```

```json
{
  "arguments": [
    "PointInTriangle",
    "OutsideBC"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-1d1eba8a514270f1eec7070c"></a>

## PointInTriangle.OutsideBC

**test** · `s-1d1eba8a514270f1eec7070c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L59">Original source, line 59</a>

```cpp
TEST(PointInTriangle, OutsideBC)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-38d71320b19d5494c6adfbf4"></a>

## a

**local** · `s-38d71320b19d5494c6adfbf4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L61">Original source, line 61</a>

Enclosing declaration: [PointInTriangle.OutsideBC](TestTriangle.cpp.md#s-1d1eba8a514270f1eec7070c)

```cpp
Vector3d a(0.0, 0.0, 1.0);
```

```json
{
  "initializer": "(0.0, 0.0, 1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-05736fc6b5f497294bb7b603"></a>

## b

**local** · `s-05736fc6b5f497294bb7b603`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L62">Original source, line 62</a>

Enclosing declaration: [PointInTriangle.OutsideBC](TestTriangle.cpp.md#s-1d1eba8a514270f1eec7070c)

```cpp
Vector3d b(1.0, 0.0, 2.0);
```

```json
{
  "initializer": "(1.0, 0.0, 2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-80aa53203a41eafb930382c2"></a>

## c

**local** · `s-80aa53203a41eafb930382c2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L63">Original source, line 63</a>

Enclosing declaration: [PointInTriangle.OutsideBC](TestTriangle.cpp.md#s-1d1eba8a514270f1eec7070c)

```cpp
Vector3d c(2.0, 0.0, 1.0);
```

```json
{
  "initializer": "(2.0, 0.0, 1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-d5c33d1978e294cdea8baece"></a>

## t

**local** · `s-d5c33d1978e294cdea8baece`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L64">Original source, line 64</a>

Enclosing declaration: [PointInTriangle.OutsideBC](TestTriangle.cpp.md#s-1d1eba8a514270f1eec7070c)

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
    "s-38d71320b19d5494c6adfbf4",
    "s-05736fc6b5f497294bb7b603",
    "s-80aa53203a41eafb930382c2"
  ]
}
```

<a id="s-7896416265f3046cf8117384"></a>

## p

**local** · `s-7896416265f3046cf8117384`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L65">Original source, line 65</a>

Enclosing declaration: [PointInTriangle.OutsideBC](TestTriangle.cpp.md#s-1d1eba8a514270f1eec7070c)

```cpp
Vector3d p(2.5, 2.0, 0.0);
```

```json
{
  "initializer": "(2.5, 2.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-a4686cfdd377f0537c0282fb"></a>

## ASSERT\_FALSE

**macro\_use** · `s-a4686cfdd377f0537c0282fb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L66">Original source, line 66</a>

Enclosing declaration: [PointInTriangle.OutsideBC](TestTriangle.cpp.md#s-1d1eba8a514270f1eec7070c)

```cpp
ASSERT_FALSE(t.ContainsPoint(p))
```

```json
{
  "arguments": [
    "t.ContainsPoint(p)"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b0bacfa6eb83aa3b18741593"></a>

## TEST

**macro\_use** · `s-b0bacfa6eb83aa3b18741593`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L69">Original source, line 69</a>

Enclosing declaration: [GetClosestPoint.PointAboveTriangle](TestTriangle.cpp.md#s-e855303ddec0a61db7f1eb63)

```cpp
TEST(GetClosestPoint, PointAboveTriangle)
```

```json
{
  "arguments": [
    "GetClosestPoint",
    "PointAboveTriangle"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e855303ddec0a61db7f1eb63"></a>

## GetClosestPoint.PointAboveTriangle

**test** · `s-e855303ddec0a61db7f1eb63`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L69">Original source, line 69</a>

```cpp
TEST(GetClosestPoint, PointAboveTriangle)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-4935524a0f52b2833d276539"></a>

## a

**local** · `s-4935524a0f52b2833d276539`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L71">Original source, line 71</a>

Enclosing declaration: [GetClosestPoint.PointAboveTriangle](TestTriangle.cpp.md#s-e855303ddec0a61db7f1eb63)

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

<a id="s-d3047ff04bde5383cbb1213d"></a>

## b

**local** · `s-d3047ff04bde5383cbb1213d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L72">Original source, line 72</a>

Enclosing declaration: [GetClosestPoint.PointAboveTriangle](TestTriangle.cpp.md#s-e855303ddec0a61db7f1eb63)

```cpp
Vector3d b(1.0, 2.0, 0.0);
```

```json
{
  "initializer": "(1.0, 2.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-96bfe4533a1ad66c491beae8"></a>

## c

**local** · `s-96bfe4533a1ad66c491beae8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L73">Original source, line 73</a>

Enclosing declaration: [GetClosestPoint.PointAboveTriangle](TestTriangle.cpp.md#s-e855303ddec0a61db7f1eb63)

```cpp
Vector3d c(2.0, 1.0, 0.0);
```

```json
{
  "initializer": "(2.0, 1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-8f05aec63774130b71e9c9c0"></a>

## t

**local** · `s-8f05aec63774130b71e9c9c0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L74">Original source, line 74</a>

Enclosing declaration: [GetClosestPoint.PointAboveTriangle](TestTriangle.cpp.md#s-e855303ddec0a61db7f1eb63)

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
    "s-4935524a0f52b2833d276539",
    "s-d3047ff04bde5383cbb1213d",
    "s-96bfe4533a1ad66c491beae8"
  ]
}
```

<a id="s-cfeabaa920498792355a487e"></a>

## p

**local** · `s-cfeabaa920498792355a487e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L75">Original source, line 75</a>

Enclosing declaration: [GetClosestPoint.PointAboveTriangle](TestTriangle.cpp.md#s-e855303ddec0a61db7f1eb63)

```cpp
Vector3d p(1.0, 1.5, 1.0);
```

```json
{
  "initializer": "(1.0, 1.5, 1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-fcce7b8e54939f515324bad8"></a>

## expected

**local** · `s-fcce7b8e54939f515324bad8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L76">Original source, line 76</a>

Enclosing declaration: [GetClosestPoint.PointAboveTriangle](TestTriangle.cpp.md#s-e855303ddec0a61db7f1eb63)

```cpp
Vector3d expected(1.0, 1.5, 0.0);
```

```json
{
  "initializer": "(1.0, 1.5, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-ef51e40e9cbc55df04fa553c"></a>

## actual

**local** · `s-ef51e40e9cbc55df04fa553c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L77">Original source, line 77</a>

Enclosing declaration: [GetClosestPoint.PointAboveTriangle](TestTriangle.cpp.md#s-e855303ddec0a61db7f1eb63)

```cpp
Vector3d actual = t.GetClosestPoint(p);
```

```json
{
  "initializer": "t.GetClosestPoint(p)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-2894c044c022c32d5506befa"></a>

## ASSERT\_EQ

**macro\_use** · `s-2894c044c022c32d5506befa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L78">Original source, line 78</a>

Enclosing declaration: [GetClosestPoint.PointAboveTriangle](TestTriangle.cpp.md#s-e855303ddec0a61db7f1eb63)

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

<a id="s-552fc7770356b952bc8cf182"></a>

## TEST

**macro\_use** · `s-552fc7770356b952bc8cf182`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L81">Original source, line 81</a>

Enclosing declaration: [GetClosestPoint.PointBelowTriangle](TestTriangle.cpp.md#s-bb34976363fe7bdbf62be27d)

```cpp
TEST(GetClosestPoint, PointBelowTriangle)
```

```json
{
  "arguments": [
    "GetClosestPoint",
    "PointBelowTriangle"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bb34976363fe7bdbf62be27d"></a>

## GetClosestPoint.PointBelowTriangle

**test** · `s-bb34976363fe7bdbf62be27d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L81">Original source, line 81</a>

```cpp
TEST(GetClosestPoint, PointBelowTriangle)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-aba401305ee20e9073f256cd"></a>

## a

**local** · `s-aba401305ee20e9073f256cd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L83">Original source, line 83</a>

Enclosing declaration: [GetClosestPoint.PointBelowTriangle](TestTriangle.cpp.md#s-bb34976363fe7bdbf62be27d)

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

<a id="s-cc5e4a88e0ce6cdd94b7ebfd"></a>

## b

**local** · `s-cc5e4a88e0ce6cdd94b7ebfd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L84">Original source, line 84</a>

Enclosing declaration: [GetClosestPoint.PointBelowTriangle](TestTriangle.cpp.md#s-bb34976363fe7bdbf62be27d)

```cpp
Vector3d b(1.0, 2.0, 0.0);
```

```json
{
  "initializer": "(1.0, 2.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f82410b179a906155efb9b99"></a>

## c

**local** · `s-f82410b179a906155efb9b99`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L85">Original source, line 85</a>

Enclosing declaration: [GetClosestPoint.PointBelowTriangle](TestTriangle.cpp.md#s-bb34976363fe7bdbf62be27d)

```cpp
Vector3d c(2.0, 1.0, 0.0);
```

```json
{
  "initializer": "(2.0, 1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-1e078f473efc77ef59560fb8"></a>

## t

**local** · `s-1e078f473efc77ef59560fb8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L86">Original source, line 86</a>

Enclosing declaration: [GetClosestPoint.PointBelowTriangle](TestTriangle.cpp.md#s-bb34976363fe7bdbf62be27d)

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
    "s-aba401305ee20e9073f256cd",
    "s-cc5e4a88e0ce6cdd94b7ebfd",
    "s-f82410b179a906155efb9b99"
  ]
}
```

<a id="s-089bc1c82a09078795509b74"></a>

## p

**local** · `s-089bc1c82a09078795509b74`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L87">Original source, line 87</a>

Enclosing declaration: [GetClosestPoint.PointBelowTriangle](TestTriangle.cpp.md#s-bb34976363fe7bdbf62be27d)

```cpp
Vector3d p(1.0, 1.5, -1.0);
```

```json
{
  "initializer": "(1.0, 1.5, -1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-2a85705718c933d972c305bb"></a>

## expected

**local** · `s-2a85705718c933d972c305bb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L88">Original source, line 88</a>

Enclosing declaration: [GetClosestPoint.PointBelowTriangle](TestTriangle.cpp.md#s-bb34976363fe7bdbf62be27d)

```cpp
Vector3d expected(1.0, 1.5, 0.0);
```

```json
{
  "initializer": "(1.0, 1.5, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-365304d2455f70919c7269b4"></a>

## actual

**local** · `s-365304d2455f70919c7269b4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L89">Original source, line 89</a>

Enclosing declaration: [GetClosestPoint.PointBelowTriangle](TestTriangle.cpp.md#s-bb34976363fe7bdbf62be27d)

```cpp
Vector3d actual = t.GetClosestPoint(p);
```

```json
{
  "initializer": "t.GetClosestPoint(p)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-30bd334dfe0bc997a970e7e7"></a>

## ASSERT\_EQ

**macro\_use** · `s-30bd334dfe0bc997a970e7e7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L90">Original source, line 90</a>

Enclosing declaration: [GetClosestPoint.PointBelowTriangle](TestTriangle.cpp.md#s-bb34976363fe7bdbf62be27d)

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

<a id="s-e5629c0a913b609d49af6292"></a>

## TEST

**macro\_use** · `s-e5629c0a913b609d49af6292`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L93">Original source, line 93</a>

Enclosing declaration: [GetClosestPoint.PointLeftOfTriangle](TestTriangle.cpp.md#s-0fa0a7bb72084a3c090bb814)

```cpp
TEST(GetClosestPoint, PointLeftOfTriangle)
```

```json
{
  "arguments": [
    "GetClosestPoint",
    "PointLeftOfTriangle"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-0fa0a7bb72084a3c090bb814"></a>

## GetClosestPoint.PointLeftOfTriangle

**test** · `s-0fa0a7bb72084a3c090bb814`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L93">Original source, line 93</a>

```cpp
TEST(GetClosestPoint, PointLeftOfTriangle)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-cabff4fa3e9e23cbe1e2fa91"></a>

## a

**local** · `s-cabff4fa3e9e23cbe1e2fa91`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L95">Original source, line 95</a>

Enclosing declaration: [GetClosestPoint.PointLeftOfTriangle](TestTriangle.cpp.md#s-0fa0a7bb72084a3c090bb814)

```cpp
Vector3d a(10.0, 10.0, 0.0);
```

```json
{
  "initializer": "(10.0, 10.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-cf0a66474fff002c1f296c3e"></a>

## b

**local** · `s-cf0a66474fff002c1f296c3e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L96">Original source, line 96</a>

Enclosing declaration: [GetClosestPoint.PointLeftOfTriangle](TestTriangle.cpp.md#s-0fa0a7bb72084a3c090bb814)

```cpp
Vector3d b(0.0, 10.0, 0.0);
```

```json
{
  "initializer": "(0.0, 10.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-0edca07079e7897480fe05ab"></a>

## c

**local** · `s-0edca07079e7897480fe05ab`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L97">Original source, line 97</a>

Enclosing declaration: [GetClosestPoint.PointLeftOfTriangle](TestTriangle.cpp.md#s-0fa0a7bb72084a3c090bb814)

```cpp
Vector3d c(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f92f2eb4969ab9f2dd3ae22e"></a>

## t

**local** · `s-f92f2eb4969ab9f2dd3ae22e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L98">Original source, line 98</a>

Enclosing declaration: [GetClosestPoint.PointLeftOfTriangle](TestTriangle.cpp.md#s-0fa0a7bb72084a3c090bb814)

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
    "s-cabff4fa3e9e23cbe1e2fa91",
    "s-cf0a66474fff002c1f296c3e",
    "s-0edca07079e7897480fe05ab"
  ]
}
```

<a id="s-11a409fb5e1f5fab33c3a9dd"></a>

## p

**local** · `s-11a409fb5e1f5fab33c3a9dd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L99">Original source, line 99</a>

Enclosing declaration: [GetClosestPoint.PointLeftOfTriangle](TestTriangle.cpp.md#s-0fa0a7bb72084a3c090bb814)

```cpp
Vector3d p(-1.0, 5.0, 0.0);
```

```json
{
  "initializer": "(-1.0, 5.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-307c1015fd044c7634a746fc"></a>

## expected

**local** · `s-307c1015fd044c7634a746fc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L100">Original source, line 100</a>

Enclosing declaration: [GetClosestPoint.PointLeftOfTriangle](TestTriangle.cpp.md#s-0fa0a7bb72084a3c090bb814)

```cpp
Vector3d expected(0.0, 5.0, 0.0);
```

```json
{
  "initializer": "(0.0, 5.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-63d3d85705cb0b4a08327b3e"></a>

## actual

**local** · `s-63d3d85705cb0b4a08327b3e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L101">Original source, line 101</a>

Enclosing declaration: [GetClosestPoint.PointLeftOfTriangle](TestTriangle.cpp.md#s-0fa0a7bb72084a3c090bb814)

```cpp
Vector3d actual = t.GetClosestPoint(p);
```

```json
{
  "initializer": "t.GetClosestPoint(p)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-55ab312f699f33099444e299"></a>

## ASSERT\_EQ

**macro\_use** · `s-55ab312f699f33099444e299`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L102">Original source, line 102</a>

Enclosing declaration: [GetClosestPoint.PointLeftOfTriangle](TestTriangle.cpp.md#s-0fa0a7bb72084a3c090bb814)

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

<a id="s-e9832abac30eab37983e0256"></a>

## TEST

**macro\_use** · `s-e9832abac30eab37983e0256`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L105">Original source, line 105</a>

Enclosing declaration: [GetClosestPoint.PointBottomOfTriangle](TestTriangle.cpp.md#s-cc6c790679ce8eb930eaea59)

```cpp
TEST(GetClosestPoint, PointBottomOfTriangle)
```

```json
{
  "arguments": [
    "GetClosestPoint",
    "PointBottomOfTriangle"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-cc6c790679ce8eb930eaea59"></a>

## GetClosestPoint.PointBottomOfTriangle

**test** · `s-cc6c790679ce8eb930eaea59`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L105">Original source, line 105</a>

```cpp
TEST(GetClosestPoint, PointBottomOfTriangle)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-fd24fe0ea5367d6f61d8d75d"></a>

## a

**local** · `s-fd24fe0ea5367d6f61d8d75d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L107">Original source, line 107</a>

Enclosing declaration: [GetClosestPoint.PointBottomOfTriangle](TestTriangle.cpp.md#s-cc6c790679ce8eb930eaea59)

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

<a id="s-de2ea6761a066c286a5227ab"></a>

## b

**local** · `s-de2ea6761a066c286a5227ab`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L108">Original source, line 108</a>

Enclosing declaration: [GetClosestPoint.PointBottomOfTriangle](TestTriangle.cpp.md#s-cc6c790679ce8eb930eaea59)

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

<a id="s-77ee12308445ab2be3bdcf4b"></a>

## c

**local** · `s-77ee12308445ab2be3bdcf4b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L109">Original source, line 109</a>

Enclosing declaration: [GetClosestPoint.PointBottomOfTriangle](TestTriangle.cpp.md#s-cc6c790679ce8eb930eaea59)

```cpp
Vector3d c(10.0, 10.0, 0.0);
```

```json
{
  "initializer": "(10.0, 10.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e3a1a72ad1c654a11118da7c"></a>

## t

**local** · `s-e3a1a72ad1c654a11118da7c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L110">Original source, line 110</a>

Enclosing declaration: [GetClosestPoint.PointBottomOfTriangle](TestTriangle.cpp.md#s-cc6c790679ce8eb930eaea59)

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
    "s-fd24fe0ea5367d6f61d8d75d",
    "s-de2ea6761a066c286a5227ab",
    "s-77ee12308445ab2be3bdcf4b"
  ]
}
```

<a id="s-8e95e505b02f7adbe87f1f7b"></a>

## p

**local** · `s-8e95e505b02f7adbe87f1f7b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L111">Original source, line 111</a>

Enclosing declaration: [GetClosestPoint.PointBottomOfTriangle](TestTriangle.cpp.md#s-cc6c790679ce8eb930eaea59)

```cpp
Vector3d p(5.0, -1.0, 0.0);
```

```json
{
  "initializer": "(5.0, -1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-c0bcb1bd919ebc0dd78cbc79"></a>

## expected

**local** · `s-c0bcb1bd919ebc0dd78cbc79`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L112">Original source, line 112</a>

Enclosing declaration: [GetClosestPoint.PointBottomOfTriangle](TestTriangle.cpp.md#s-cc6c790679ce8eb930eaea59)

```cpp
Vector3d expected(5.0, 0.0, 0.0);
```

```json
{
  "initializer": "(5.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-debb7235ebe7c3197089083e"></a>

## actual

**local** · `s-debb7235ebe7c3197089083e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L113">Original source, line 113</a>

Enclosing declaration: [GetClosestPoint.PointBottomOfTriangle](TestTriangle.cpp.md#s-cc6c790679ce8eb930eaea59)

```cpp
Vector3d actual = t.GetClosestPoint(p);
```

```json
{
  "initializer": "t.GetClosestPoint(p)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-436484137a8d8df26c284d17"></a>

## ASSERT\_EQ

**macro\_use** · `s-436484137a8d8df26c284d17`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L114">Original source, line 114</a>

Enclosing declaration: [GetClosestPoint.PointBottomOfTriangle](TestTriangle.cpp.md#s-cc6c790679ce8eb930eaea59)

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

<a id="s-b5fc603ad05e1534a8acc816"></a>

## TEST

**macro\_use** · `s-b5fc603ad05e1534a8acc816`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L117">Original source, line 117</a>

Enclosing declaration: [GetClosestPoint.PointRightOfTriangle](TestTriangle.cpp.md#s-a6c69504d781c30a4538caec)

```cpp
TEST(GetClosestPoint, PointRightOfTriangle)
```

```json
{
  "arguments": [
    "GetClosestPoint",
    "PointRightOfTriangle"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a6c69504d781c30a4538caec"></a>

## GetClosestPoint.PointRightOfTriangle

**test** · `s-a6c69504d781c30a4538caec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L117">Original source, line 117</a>

```cpp
TEST(GetClosestPoint, PointRightOfTriangle)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-699fa0e7105967b261bf233d"></a>

## a

**local** · `s-699fa0e7105967b261bf233d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L119">Original source, line 119</a>

Enclosing declaration: [GetClosestPoint.PointRightOfTriangle](TestTriangle.cpp.md#s-a6c69504d781c30a4538caec)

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

<a id="s-49453683892365d6827145fd"></a>

## b

**local** · `s-49453683892365d6827145fd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L120">Original source, line 120</a>

Enclosing declaration: [GetClosestPoint.PointRightOfTriangle](TestTriangle.cpp.md#s-a6c69504d781c30a4538caec)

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

<a id="s-c06d7a483ce8607d2981f3aa"></a>

## c

**local** · `s-c06d7a483ce8607d2981f3aa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L121">Original source, line 121</a>

Enclosing declaration: [GetClosestPoint.PointRightOfTriangle](TestTriangle.cpp.md#s-a6c69504d781c30a4538caec)

```cpp
Vector3d c(10.0, 10.0, 0.0);
```

```json
{
  "initializer": "(10.0, 10.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-449d0e8a6e6300082b4862c7"></a>

## t

**local** · `s-449d0e8a6e6300082b4862c7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L122">Original source, line 122</a>

Enclosing declaration: [GetClosestPoint.PointRightOfTriangle](TestTriangle.cpp.md#s-a6c69504d781c30a4538caec)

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
    "s-699fa0e7105967b261bf233d",
    "s-49453683892365d6827145fd",
    "s-c06d7a483ce8607d2981f3aa"
  ]
}
```

<a id="s-34157ca540525123419f62c5"></a>

## p

**local** · `s-34157ca540525123419f62c5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L123">Original source, line 123</a>

Enclosing declaration: [GetClosestPoint.PointRightOfTriangle](TestTriangle.cpp.md#s-a6c69504d781c30a4538caec)

```cpp
Vector3d p(11.0, 5.0, 0.0);
```

```json
{
  "initializer": "(11.0, 5.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-6da5c8e386de24bc89cd7ddb"></a>

## expected

**local** · `s-6da5c8e386de24bc89cd7ddb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L124">Original source, line 124</a>

Enclosing declaration: [GetClosestPoint.PointRightOfTriangle](TestTriangle.cpp.md#s-a6c69504d781c30a4538caec)

```cpp
Vector3d expected(10.0, 5.0, 0.0);
```

```json
{
  "initializer": "(10.0, 5.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-8cd0cb35acbc0254a7e8f766"></a>

## actual

**local** · `s-8cd0cb35acbc0254a7e8f766`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L125">Original source, line 125</a>

Enclosing declaration: [GetClosestPoint.PointRightOfTriangle](TestTriangle.cpp.md#s-a6c69504d781c30a4538caec)

```cpp
Vector3d actual = t.GetClosestPoint(p);
```

```json
{
  "initializer": "t.GetClosestPoint(p)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-b52f72be5cf1f38963e9bf5c"></a>

## ASSERT\_EQ

**macro\_use** · `s-b52f72be5cf1f38963e9bf5c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L126">Original source, line 126</a>

Enclosing declaration: [GetClosestPoint.PointRightOfTriangle](TestTriangle.cpp.md#s-a6c69504d781c30a4538caec)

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

<a id="s-b474d36ea7715e0ea2864379"></a>

## TEST

**macro\_use** · `s-b474d36ea7715e0ea2864379`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L129">Original source, line 129</a>

Enclosing declaration: [GetClosestPoint.PointTopOfTriangle](TestTriangle.cpp.md#s-a7963534986e13750d16c58d)

```cpp
TEST(GetClosestPoint, PointTopOfTriangle)
```

```json
{
  "arguments": [
    "GetClosestPoint",
    "PointTopOfTriangle"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a7963534986e13750d16c58d"></a>

## GetClosestPoint.PointTopOfTriangle

**test** · `s-a7963534986e13750d16c58d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L129">Original source, line 129</a>

```cpp
TEST(GetClosestPoint, PointTopOfTriangle)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-c22127ad54cc02978d71c0b6"></a>

## a

**local** · `s-c22127ad54cc02978d71c0b6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L131">Original source, line 131</a>

Enclosing declaration: [GetClosestPoint.PointTopOfTriangle](TestTriangle.cpp.md#s-a7963534986e13750d16c58d)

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

<a id="s-a48e0118d89db6542151ee1a"></a>

## b

**local** · `s-a48e0118d89db6542151ee1a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L132">Original source, line 132</a>

Enclosing declaration: [GetClosestPoint.PointTopOfTriangle](TestTriangle.cpp.md#s-a7963534986e13750d16c58d)

```cpp
Vector3d b(0.0, 10.0, 0.0);
```

```json
{
  "initializer": "(0.0, 10.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-8ebb4f0e6c305932b9a87088"></a>

## c

**local** · `s-8ebb4f0e6c305932b9a87088`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L133">Original source, line 133</a>

Enclosing declaration: [GetClosestPoint.PointTopOfTriangle](TestTriangle.cpp.md#s-a7963534986e13750d16c58d)

```cpp
Vector3d c(10.0, 10.0, 0.0);
```

```json
{
  "initializer": "(10.0, 10.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-b4c6c259f7b1564be110fc1b"></a>

## t

**local** · `s-b4c6c259f7b1564be110fc1b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L134">Original source, line 134</a>

Enclosing declaration: [GetClosestPoint.PointTopOfTriangle](TestTriangle.cpp.md#s-a7963534986e13750d16c58d)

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
    "s-c22127ad54cc02978d71c0b6",
    "s-a48e0118d89db6542151ee1a",
    "s-8ebb4f0e6c305932b9a87088"
  ]
}
```

<a id="s-74a01160fd7b0063b2d222f3"></a>

## p

**local** · `s-74a01160fd7b0063b2d222f3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L135">Original source, line 135</a>

Enclosing declaration: [GetClosestPoint.PointTopOfTriangle](TestTriangle.cpp.md#s-a7963534986e13750d16c58d)

```cpp
Vector3d p(5.0, 11.0, 0.0);
```

```json
{
  "initializer": "(5.0, 11.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-4e4261772f47d9c4dda961ca"></a>

## expected

**local** · `s-4e4261772f47d9c4dda961ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L136">Original source, line 136</a>

Enclosing declaration: [GetClosestPoint.PointTopOfTriangle](TestTriangle.cpp.md#s-a7963534986e13750d16c58d)

```cpp
Vector3d expected(5.0, 10.0, 0.0);
```

```json
{
  "initializer": "(5.0, 10.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-1bd8598127de5e3d80bd2619"></a>

## actual

**local** · `s-1bd8598127de5e3d80bd2619`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L137">Original source, line 137</a>

Enclosing declaration: [GetClosestPoint.PointTopOfTriangle](TestTriangle.cpp.md#s-a7963534986e13750d16c58d)

```cpp
Vector3d actual = t.GetClosestPoint(p);
```

```json
{
  "initializer": "t.GetClosestPoint(p)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-aaa7d47d33be72a60174bf5a"></a>

## ASSERT\_EQ

**macro\_use** · `s-aaa7d47d33be72a60174bf5a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L138">Original source, line 138</a>

Enclosing declaration: [GetClosestPoint.PointTopOfTriangle](TestTriangle.cpp.md#s-a7963534986e13750d16c58d)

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

<a id="s-cdef992214c2657c3b4cd125"></a>

## TEST

**macro\_use** · `s-cdef992214c2657c3b4cd125`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L141">Original source, line 141</a>

Enclosing declaration: [GetClosestPoint.PointOffTheLongSide](TestTriangle.cpp.md#s-073720f9625d2c69265bc6ff)

```cpp
TEST(GetClosestPoint, PointOffTheLongSide)
```

```json
{
  "arguments": [
    "GetClosestPoint",
    "PointOffTheLongSide"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-073720f9625d2c69265bc6ff"></a>

## GetClosestPoint.PointOffTheLongSide

**test** · `s-073720f9625d2c69265bc6ff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L141">Original source, line 141</a>

```cpp
TEST(GetClosestPoint, PointOffTheLongSide)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-dff68d6818e9ecca44fac5da"></a>

## a

**local** · `s-dff68d6818e9ecca44fac5da`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L143">Original source, line 143</a>

Enclosing declaration: [GetClosestPoint.PointOffTheLongSide](TestTriangle.cpp.md#s-073720f9625d2c69265bc6ff)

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

<a id="s-eed90dbcb7b1f5ac6efff863"></a>

## b

**local** · `s-eed90dbcb7b1f5ac6efff863`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L144">Original source, line 144</a>

Enclosing declaration: [GetClosestPoint.PointOffTheLongSide](TestTriangle.cpp.md#s-073720f9625d2c69265bc6ff)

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

<a id="s-40103faad9c29826993fbdfc"></a>

## c

**local** · `s-40103faad9c29826993fbdfc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L145">Original source, line 145</a>

Enclosing declaration: [GetClosestPoint.PointOffTheLongSide](TestTriangle.cpp.md#s-073720f9625d2c69265bc6ff)

```cpp
Vector3d c(10.0, 10.0, 0.0);
```

```json
{
  "initializer": "(10.0, 10.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-4fe376836f13f06ac665f951"></a>

## t

**local** · `s-4fe376836f13f06ac665f951`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L146">Original source, line 146</a>

Enclosing declaration: [GetClosestPoint.PointOffTheLongSide](TestTriangle.cpp.md#s-073720f9625d2c69265bc6ff)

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
    "s-dff68d6818e9ecca44fac5da",
    "s-eed90dbcb7b1f5ac6efff863",
    "s-40103faad9c29826993fbdfc"
  ]
}
```

<a id="s-e502ca3f7a068e9fda5e9c37"></a>

## p

**local** · `s-e502ca3f7a068e9fda5e9c37`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L147">Original source, line 147</a>

Enclosing declaration: [GetClosestPoint.PointOffTheLongSide](TestTriangle.cpp.md#s-073720f9625d2c69265bc6ff)

```cpp
Vector3d p(0.0, 10.0, 0.0);
```

```json
{
  "initializer": "(0.0, 10.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-14dc87179b2bb3d268733a06"></a>

## expected

**local** · `s-14dc87179b2bb3d268733a06`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L148">Original source, line 148</a>

Enclosing declaration: [GetClosestPoint.PointOffTheLongSide](TestTriangle.cpp.md#s-073720f9625d2c69265bc6ff)

```cpp
Vector3d expected(5.0, 5.0, 0.0);
```

```json
{
  "initializer": "(5.0, 5.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-3639a843abb90b2c6ef66c6f"></a>

## actual

**local** · `s-3639a843abb90b2c6ef66c6f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L149">Original source, line 149</a>

Enclosing declaration: [GetClosestPoint.PointOffTheLongSide](TestTriangle.cpp.md#s-073720f9625d2c69265bc6ff)

```cpp
Vector3d actual = t.GetClosestPoint(p);
```

```json
{
  "initializer": "t.GetClosestPoint(p)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-ad58151fe3f65fd54f029f16"></a>

## ASSERT\_EQ

**macro\_use** · `s-ad58151fe3f65fd54f029f16`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestTriangle.cpp#L150">Original source, line 150</a>

Enclosing declaration: [GetClosestPoint.PointOffTheLongSide](TestTriangle.cpp.md#s-073720f9625d2c69265bc6ff)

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
