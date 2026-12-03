# tests/TestBoxShape.cpp

Source SHA-256: `1dbc77986657b9aea70714f3c402ccb1106c2b76e7cc720ee50b472642241090`

[Catalog](../../index.md)

<a id="s-d26545a2f1adfcc6223004ff"></a>

## "StdAfx.h"

**include** · `s-d26545a2f1adfcc6223004ff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-ee750703125b22477c7dea3b"></a>

## UnitCubeTest

**class** · `s-ee750703125b22477c7dea3b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L5">Original source, line 5</a>

```cpp
class UnitCubeTest : public ::testing::Test
```

```json
{
  "bases": [
    ": public ::testing::Test"
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-c6f58ebafcc2829db58e95a0"></a>

## box

**field** · `s-c6f58ebafcc2829db58e95a0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L8">Original source, line 8</a>

Enclosing declaration: [UnitCubeTest](TestBoxShape.cpp.md#s-ee750703125b22477c7dea3b)

```cpp
BoxShape box;
```

```json
{
  "access": "protected",
  "role": "declaration",
  "type": "BoxShape"
}
```

<a id="s-80b2d5c04118ca8f519727aa"></a>

## SetUp

**method** · `s-80b2d5c04118ca8f519727aa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L9">Original source, line 9</a>

Enclosing declaration: [UnitCubeTest](TestBoxShape.cpp.md#s-ee750703125b22477c7dea3b)

```cpp
virtual void SetUp()
```

```json
{
  "access": "protected",
  "qualifiers": [
    "virtual"
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-b35ffddd8a839b0d07d8f918"></a>

## corner

**local** · `s-b35ffddd8a839b0d07d8f918`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L11">Original source, line 11</a>

Enclosing declaration: [UnitCubeTest::SetUp](TestBoxShape.cpp.md#s-80b2d5c04118ca8f519727aa)

```cpp
Vector3d corner(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-d34e0564c24cb13ae5e68760"></a>

## local\_x

**local** · `s-d34e0564c24cb13ae5e68760`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L12">Original source, line 12</a>

Enclosing declaration: [UnitCubeTest::SetUp](TestBoxShape.cpp.md#s-80b2d5c04118ca8f519727aa)

```cpp
Vector3d local_x(1.0, 0.0, 0.0);
```

```json
{
  "initializer": "(1.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-8eaf753dad0826707ea065bb"></a>

## local\_y

**local** · `s-8eaf753dad0826707ea065bb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L13">Original source, line 13</a>

Enclosing declaration: [UnitCubeTest::SetUp](TestBoxShape.cpp.md#s-80b2d5c04118ca8f519727aa)

```cpp
Vector3d local_y(0.0, 1.0, 0.0);
```

```json
{
  "initializer": "(0.0, 1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-ffb456b0da16d104abbd30a3"></a>

## local\_z

**local** · `s-ffb456b0da16d104abbd30a3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L14">Original source, line 14</a>

Enclosing declaration: [UnitCubeTest::SetUp](TestBoxShape.cpp.md#s-80b2d5c04118ca8f519727aa)

```cpp
Vector3d local_z(0.0, 0.0, 1.0);
```

```json
{
  "initializer": "(0.0, 0.0, 1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-34af9a704a869b72b284dd3b"></a>

## TEST\_F

**macro\_use** · `s-34af9a704a869b72b284dd3b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L20">Original source, line 20</a>

Enclosing declaration: [UnitCubeTest.CanCreate](TestBoxShape.cpp.md#s-b1ace8eedf57ad30a6bd1149)

```cpp
TEST_F(UnitCubeTest, CanCreate)
```

```json
{
  "arguments": [
    "UnitCubeTest",
    "CanCreate"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b1ace8eedf57ad30a6bd1149"></a>

## UnitCubeTest.CanCreate

**test** · `s-b1ace8eedf57ad30a6bd1149`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L20">Original source, line 20</a>

```cpp
TEST_F(UnitCubeTest, CanCreate)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-ba8baf0a754b35ec3dc6993c"></a>

## ASSERT\_EQ

**macro\_use** · `s-ba8baf0a754b35ec3dc6993c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L22">Original source, line 22</a>

Enclosing declaration: [UnitCubeTest.CanCreate](TestBoxShape.cpp.md#s-b1ace8eedf57ad30a6bd1149)

```cpp
ASSERT_EQ(Vector3d(1.0, 0.0, 0.0), box.m_localX)
```

```json
{
  "arguments": [
    "Vector3d(1.0, 0.0, 0.0)",
    "box.m_localX"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-565d1b7930aab3270081dbbc"></a>

## ASSERT\_EQ

**macro\_use** · `s-565d1b7930aab3270081dbbc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L23">Original source, line 23</a>

Enclosing declaration: [UnitCubeTest.CanCreate](TestBoxShape.cpp.md#s-b1ace8eedf57ad30a6bd1149)

```cpp
ASSERT_EQ(Vector3d(0.0, 1.0, 0.0), box.m_localY)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 1.0, 0.0)",
    "box.m_localY"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7fa4c4632197d142d0dbdf11"></a>

## ASSERT\_EQ

**macro\_use** · `s-7fa4c4632197d142d0dbdf11`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L24">Original source, line 24</a>

Enclosing declaration: [UnitCubeTest.CanCreate](TestBoxShape.cpp.md#s-b1ace8eedf57ad30a6bd1149)

```cpp
ASSERT_EQ(Vector3d(0.0, 0.0, 1.0), box.m_localZ)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 0.0, 1.0)",
    "box.m_localZ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b4079a4ff7d5b4e4cb24d157"></a>

## ASSERT\_EQ

**macro\_use** · `s-b4079a4ff7d5b4e4cb24d157`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L26">Original source, line 26</a>

Enclosing declaration: [UnitCubeTest.CanCreate](TestBoxShape.cpp.md#s-b1ace8eedf57ad30a6bd1149)

```cpp
ASSERT_EQ(Vector3d(0.0, 0.0, 0.0), box.m_corners[CORNER_A])
```

```json
{
  "arguments": [
    "Vector3d(0.0, 0.0, 0.0)",
    "box.m_corners[CORNER_A]"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8cf1cf1eb7e1e31f66d96423"></a>

## ASSERT\_EQ

**macro\_use** · `s-8cf1cf1eb7e1e31f66d96423`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L27">Original source, line 27</a>

Enclosing declaration: [UnitCubeTest.CanCreate](TestBoxShape.cpp.md#s-b1ace8eedf57ad30a6bd1149)

```cpp
ASSERT_EQ(Vector3d(1.0, 0.0, 0.0), box.m_corners[CORNER_B])
```

```json
{
  "arguments": [
    "Vector3d(1.0, 0.0, 0.0)",
    "box.m_corners[CORNER_B]"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-992ed818aec7a18acdb8a34c"></a>

## ASSERT\_EQ

**macro\_use** · `s-992ed818aec7a18acdb8a34c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L28">Original source, line 28</a>

Enclosing declaration: [UnitCubeTest.CanCreate](TestBoxShape.cpp.md#s-b1ace8eedf57ad30a6bd1149)

```cpp
ASSERT_EQ(Vector3d(0.0, 1.0, 0.0), box.m_corners[CORNER_C])
```

```json
{
  "arguments": [
    "Vector3d(0.0, 1.0, 0.0)",
    "box.m_corners[CORNER_C]"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-9217fac83bbe109272257edc"></a>

## ASSERT\_EQ

**macro\_use** · `s-9217fac83bbe109272257edc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L29">Original source, line 29</a>

Enclosing declaration: [UnitCubeTest.CanCreate](TestBoxShape.cpp.md#s-b1ace8eedf57ad30a6bd1149)

```cpp
ASSERT_EQ(Vector3d(0.0, 0.0, 1.0), box.m_corners[CORNER_D])
```

```json
{
  "arguments": [
    "Vector3d(0.0, 0.0, 1.0)",
    "box.m_corners[CORNER_D]"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-eeb0a153d5cb406775d8550d"></a>

## ASSERT\_EQ

**macro\_use** · `s-eeb0a153d5cb406775d8550d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L31">Original source, line 31</a>

Enclosing declaration: [UnitCubeTest.CanCreate](TestBoxShape.cpp.md#s-b1ace8eedf57ad30a6bd1149)

```cpp
ASSERT_EQ(Vector3d(1.0, 1.0, 0.0), box.m_corners[CORNER_E])
```

```json
{
  "arguments": [
    "Vector3d(1.0, 1.0, 0.0)",
    "box.m_corners[CORNER_E]"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3cdddd126e8172c7795e46c5"></a>

## ASSERT\_EQ

**macro\_use** · `s-3cdddd126e8172c7795e46c5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L32">Original source, line 32</a>

Enclosing declaration: [UnitCubeTest.CanCreate](TestBoxShape.cpp.md#s-b1ace8eedf57ad30a6bd1149)

```cpp
ASSERT_EQ(Vector3d(0.0, 1.0, 1.0), box.m_corners[CORNER_F])
```

```json
{
  "arguments": [
    "Vector3d(0.0, 1.0, 1.0)",
    "box.m_corners[CORNER_F]"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a89130f11f7bb63392d457a5"></a>

## ASSERT\_EQ

**macro\_use** · `s-a89130f11f7bb63392d457a5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L33">Original source, line 33</a>

Enclosing declaration: [UnitCubeTest.CanCreate](TestBoxShape.cpp.md#s-b1ace8eedf57ad30a6bd1149)

```cpp
ASSERT_EQ(Vector3d(1.0, 0.0, 1.0), box.m_corners[CORNER_G])
```

```json
{
  "arguments": [
    "Vector3d(1.0, 0.0, 1.0)",
    "box.m_corners[CORNER_G]"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8541efee18d72a0064a00931"></a>

## ASSERT\_EQ

**macro\_use** · `s-8541efee18d72a0064a00931`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L34">Original source, line 34</a>

Enclosing declaration: [UnitCubeTest.CanCreate](TestBoxShape.cpp.md#s-b1ace8eedf57ad30a6bd1149)

```cpp
ASSERT_EQ(Vector3d(1.0, 1.0, 1.0), box.m_corners[CORNER_H])
```

```json
{
  "arguments": [
    "Vector3d(1.0, 1.0, 1.0)",
    "box.m_corners[CORNER_H]"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-58dec7ee999b0d133e7697b5"></a>

## TEST\_F

**macro\_use** · `s-58dec7ee999b0d133e7697b5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L37">Original source, line 37</a>

Enclosing declaration: [UnitCubeTest.GetClosestCornerToPointTopRightBack](TestBoxShape.cpp.md#s-3b6ea419c4df841df7998fa2)

```cpp
TEST_F(UnitCubeTest, GetClosestCornerToPointTopRightBack)
```

```json
{
  "arguments": [
    "UnitCubeTest",
    "GetClosestCornerToPointTopRightBack"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3b6ea419c4df841df7998fa2"></a>

## UnitCubeTest.GetClosestCornerToPointTopRightBack

**test** · `s-3b6ea419c4df841df7998fa2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L37">Original source, line 37</a>

```cpp
TEST_F(UnitCubeTest, GetClosestCornerToPointTopRightBack)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-bd9688b4d8cdebd065160d1d"></a>

## p

**local** · `s-bd9688b4d8cdebd065160d1d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L39">Original source, line 39</a>

Enclosing declaration: [UnitCubeTest.GetClosestCornerToPointTopRightBack](TestBoxShape.cpp.md#s-3b6ea419c4df841df7998fa2)

```cpp
Vector3d p(2.0, 2.0, 0.0);
```

```json
{
  "initializer": "(2.0, 2.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-ad167445e1f167ea8d9e3b15"></a>

## closest

**local** · `s-ad167445e1f167ea8d9e3b15`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L40">Original source, line 40</a>

Enclosing declaration: [UnitCubeTest.GetClosestCornerToPointTopRightBack](TestBoxShape.cpp.md#s-3b6ea419c4df841df7998fa2)

```cpp
BoxCorner closest = box.GetClosestCornerToPoint(p);
```

```json
{
  "initializer": "box.GetClosestCornerToPoint(p)",
  "role": "declaration",
  "type": "BoxCorner"
}
```

<a id="s-6634421b86465f7966d669ef"></a>

## ASSERT\_EQ

**macro\_use** · `s-6634421b86465f7966d669ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L41">Original source, line 41</a>

Enclosing declaration: [UnitCubeTest.GetClosestCornerToPointTopRightBack](TestBoxShape.cpp.md#s-3b6ea419c4df841df7998fa2)

```cpp
ASSERT_EQ(CORNER_E, closest)
```

```json
{
  "arguments": [
    "CORNER_E",
    "closest"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bf26ba1f5d62b3fb394b9749"></a>

## TEST\_F

**macro\_use** · `s-bf26ba1f5d62b3fb394b9749`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L44">Original source, line 44</a>

Enclosing declaration: [UnitCubeTest.GetClosestCornerToPointTopRightFront](TestBoxShape.cpp.md#s-7c384ae3595e962f736f3958)

```cpp
TEST_F(UnitCubeTest, GetClosestCornerToPointTopRightFront)
```

```json
{
  "arguments": [
    "UnitCubeTest",
    "GetClosestCornerToPointTopRightFront"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7c384ae3595e962f736f3958"></a>

## UnitCubeTest.GetClosestCornerToPointTopRightFront

**test** · `s-7c384ae3595e962f736f3958`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L44">Original source, line 44</a>

```cpp
TEST_F(UnitCubeTest, GetClosestCornerToPointTopRightFront)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-75d9dd9207ddaf28b5705afa"></a>

## p

**local** · `s-75d9dd9207ddaf28b5705afa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L46">Original source, line 46</a>

Enclosing declaration: [UnitCubeTest.GetClosestCornerToPointTopRightFront](TestBoxShape.cpp.md#s-7c384ae3595e962f736f3958)

```cpp
Vector3d p(2.0, 2.0, 2.0);
```

```json
{
  "initializer": "(2.0, 2.0, 2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-c57dc20ef730df468c84b94d"></a>

## closest

**local** · `s-c57dc20ef730df468c84b94d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L47">Original source, line 47</a>

Enclosing declaration: [UnitCubeTest.GetClosestCornerToPointTopRightFront](TestBoxShape.cpp.md#s-7c384ae3595e962f736f3958)

```cpp
BoxCorner closest = box.GetClosestCornerToPoint(p);
```

```json
{
  "initializer": "box.GetClosestCornerToPoint(p)",
  "role": "declaration",
  "type": "BoxCorner"
}
```

<a id="s-b4e3431aa3a4fd2c7f32ce8b"></a>

## ASSERT\_EQ

**macro\_use** · `s-b4e3431aa3a4fd2c7f32ce8b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L48">Original source, line 48</a>

Enclosing declaration: [UnitCubeTest.GetClosestCornerToPointTopRightFront](TestBoxShape.cpp.md#s-7c384ae3595e962f736f3958)

```cpp
ASSERT_EQ(CORNER_H, closest)
```

```json
{
  "arguments": [
    "CORNER_H",
    "closest"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-146ace4363ca32365e7fcdf4"></a>

## TEST\_F

**macro\_use** · `s-146ace4363ca32365e7fcdf4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L51">Original source, line 51</a>

Enclosing declaration: [UnitCubeTest.GetCenter](TestBoxShape.cpp.md#s-a4b724268a9f68b72f1aecb7)

```cpp
TEST_F(UnitCubeTest, GetCenter)
```

```json
{
  "arguments": [
    "UnitCubeTest",
    "GetCenter"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a4b724268a9f68b72f1aecb7"></a>

## UnitCubeTest.GetCenter

**test** · `s-a4b724268a9f68b72f1aecb7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L51">Original source, line 51</a>

```cpp
TEST_F(UnitCubeTest, GetCenter)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-cd0ddf238f7552240cdb9dc8"></a>

## ASSERT\_EQ

**macro\_use** · `s-cd0ddf238f7552240cdb9dc8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L53">Original source, line 53</a>

Enclosing declaration: [UnitCubeTest.GetCenter](TestBoxShape.cpp.md#s-a4b724268a9f68b72f1aecb7)

```cpp
ASSERT_EQ(Vector3d(0.5, 0.5, 0.5), box.GetCenter())
```

```json
{
  "arguments": [
    "Vector3d(0.5, 0.5, 0.5)",
    "box.GetCenter()"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a7591f1994693fc87cc3a9c3"></a>

## TEST\_F

**macro\_use** · `s-a7591f1994693fc87cc3a9c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L56">Original source, line 56</a>

Enclosing declaration: [UnitCubeTest.GetBoundingRadius](TestBoxShape.cpp.md#s-5065b98dab67e63f60c9a575)

```cpp
TEST_F(UnitCubeTest, GetBoundingRadius)
```

```json
{
  "arguments": [
    "UnitCubeTest",
    "GetBoundingRadius"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5065b98dab67e63f60c9a575"></a>

## UnitCubeTest.GetBoundingRadius

**test** · `s-5065b98dab67e63f60c9a575`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L56">Original source, line 56</a>

```cpp
TEST_F(UnitCubeTest, GetBoundingRadius)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-8191e6bd457987133df1e1b4"></a>

## ASSERT\_EQ

**macro\_use** · `s-8191e6bd457987133df1e1b4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L58">Original source, line 58</a>

Enclosing declaration: [UnitCubeTest.GetBoundingRadius](TestBoxShape.cpp.md#s-5065b98dab67e63f60c9a575)

```cpp
ASSERT_EQ(sqrt(3.0)/2.0, box.GetBoundingRadius())
```

```json
{
  "arguments": [
    "sqrt(3.0)/2.0",
    "box.GetBoundingRadius()"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8af85c52dd4e489fbf4a4354"></a>

## RectangleSphereCollisionTest

**class** · `s-8af85c52dd4e489fbf4a4354`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L61">Original source, line 61</a>

```cpp
class RectangleSphereCollisionTest : public ::testing::Test
```

```json
{
  "bases": [
    ": public ::testing::Test"
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-b0a97f3d459470b898cce051"></a>

## side

**field** · `s-b0a97f3d459470b898cce051`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L64">Original source, line 64</a>

Enclosing declaration: [RectangleSphereCollisionTest](TestBoxShape.cpp.md#s-8af85c52dd4e489fbf4a4354)

```cpp
RectangleShape side;
```

```json
{
  "access": "protected",
  "role": "declaration",
  "type": "RectangleShape"
}
```

<a id="s-f104eb0cb3a3e01a4d9a2638"></a>

## SetUp

**method** · `s-f104eb0cb3a3e01a4d9a2638`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L65">Original source, line 65</a>

Enclosing declaration: [RectangleSphereCollisionTest](TestBoxShape.cpp.md#s-8af85c52dd4e489fbf4a4354)

```cpp
virtual void SetUp()
```

```json
{
  "access": "protected",
  "qualifiers": [
    "virtual"
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-a16f14c13c8cf0b22cd60b9d"></a>

## a

**local** · `s-a16f14c13c8cf0b22cd60b9d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L67">Original source, line 67</a>

Enclosing declaration: [RectangleSphereCollisionTest::SetUp](TestBoxShape.cpp.md#s-f104eb0cb3a3e01a4d9a2638)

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

<a id="s-2f6a8a792d4ccd4be5e35346"></a>

## b

**local** · `s-2f6a8a792d4ccd4be5e35346`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L68">Original source, line 68</a>

Enclosing declaration: [RectangleSphereCollisionTest::SetUp](TestBoxShape.cpp.md#s-f104eb0cb3a3e01a4d9a2638)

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

<a id="s-331d2ba5a4817baf27ddf632"></a>

## c

**local** · `s-331d2ba5a4817baf27ddf632`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L69">Original source, line 69</a>

Enclosing declaration: [RectangleSphereCollisionTest::SetUp](TestBoxShape.cpp.md#s-f104eb0cb3a3e01a4d9a2638)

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

<a id="s-26843ec8028914c456057ccf"></a>

## d

**local** · `s-26843ec8028914c456057ccf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L70">Original source, line 70</a>

Enclosing declaration: [RectangleSphereCollisionTest::SetUp](TestBoxShape.cpp.md#s-f104eb0cb3a3e01a4d9a2638)

```cpp
Vector3d d(0.0, 10.0, 0.0);
```

```json
{
  "initializer": "(0.0, 10.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-9193bad487c0a80a202365c1"></a>

## TEST\_F

**macro\_use** · `s-9193bad487c0a80a202365c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L75">Original source, line 75</a>

Enclosing declaration: [RectangleSphereCollisionTest.CanCreate](TestBoxShape.cpp.md#s-98fd6167df6c401bd92b6824)

```cpp
TEST_F(RectangleSphereCollisionTest, CanCreate)
```

```json
{
  "arguments": [
    "RectangleSphereCollisionTest",
    "CanCreate"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-98fd6167df6c401bd92b6824"></a>

## RectangleSphereCollisionTest.CanCreate

**test** · `s-98fd6167df6c401bd92b6824`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L75">Original source, line 75</a>

```cpp
TEST_F(RectangleSphereCollisionTest, CanCreate)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-2d434ad9ad9bfc52710529bf"></a>

## ASSERT\_EQ

**macro\_use** · `s-2d434ad9ad9bfc52710529bf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L77">Original source, line 77</a>

Enclosing declaration: [RectangleSphereCollisionTest.CanCreate](TestBoxShape.cpp.md#s-98fd6167df6c401bd92b6824)

```cpp
ASSERT_EQ(Vector3d(0.0, 0.0, 0.0), side.m_a)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 0.0, 0.0)",
    "side.m_a"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5de7d6df17569b7c3b2e680e"></a>

## ASSERT\_EQ

**macro\_use** · `s-5de7d6df17569b7c3b2e680e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L78">Original source, line 78</a>

Enclosing declaration: [RectangleSphereCollisionTest.CanCreate](TestBoxShape.cpp.md#s-98fd6167df6c401bd92b6824)

```cpp
ASSERT_EQ(Vector3d(10.0, 0.0, 0.0), side.m_b)
```

```json
{
  "arguments": [
    "Vector3d(10.0, 0.0, 0.0)",
    "side.m_b"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8240a74e9f2024880a7ee210"></a>

## ASSERT\_EQ

**macro\_use** · `s-8240a74e9f2024880a7ee210`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L79">Original source, line 79</a>

Enclosing declaration: [RectangleSphereCollisionTest.CanCreate](TestBoxShape.cpp.md#s-98fd6167df6c401bd92b6824)

```cpp
ASSERT_EQ(Vector3d(10.0, 10.0, 0.0), side.m_c)
```

```json
{
  "arguments": [
    "Vector3d(10.0, 10.0, 0.0)",
    "side.m_c"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-54815b8198e15e40b8de2d01"></a>

## ASSERT\_EQ

**macro\_use** · `s-54815b8198e15e40b8de2d01`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L80">Original source, line 80</a>

Enclosing declaration: [RectangleSphereCollisionTest.CanCreate](TestBoxShape.cpp.md#s-98fd6167df6c401bd92b6824)

```cpp
ASSERT_EQ(Vector3d(0.0, 10.0, 0.0), side.m_d)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 10.0, 0.0)",
    "side.m_d"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-35f6f63a6d682e3371acad56"></a>

## ASSERT\_EQ

**macro\_use** · `s-35f6f63a6d682e3371acad56`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L81">Original source, line 81</a>

Enclosing declaration: [RectangleSphereCollisionTest.CanCreate](TestBoxShape.cpp.md#s-98fd6167df6c401bd92b6824)

```cpp
ASSERT_EQ(Vector3d(0.0, 0.0, 1.0), side.m_normal)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 0.0, 1.0)",
    "side.m_normal"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-77d62147268b1fe341e7b32c"></a>

## TEST\_F

**macro\_use** · `s-77d62147268b1fe341e7b32c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L84">Original source, line 84</a>

Enclosing declaration: [RectangleSphereCollisionTest.CenterOfRectangle](TestBoxShape.cpp.md#s-5e9f5f3af345a466527f97d0)

```cpp
TEST_F(RectangleSphereCollisionTest, CenterOfRectangle)
```

```json
{
  "arguments": [
    "RectangleSphereCollisionTest",
    "CenterOfRectangle"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5e9f5f3af345a466527f97d0"></a>

## RectangleSphereCollisionTest.CenterOfRectangle

**test** · `s-5e9f5f3af345a466527f97d0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L84">Original source, line 84</a>

```cpp
TEST_F(RectangleSphereCollisionTest, CenterOfRectangle)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-afc165fa8c58dcd84d4ef5ad"></a>

## sphere\_position

**local** · `s-afc165fa8c58dcd84d4ef5ad`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L86">Original source, line 86</a>

Enclosing declaration: [RectangleSphereCollisionTest.CenterOfRectangle](TestBoxShape.cpp.md#s-5e9f5f3af345a466527f97d0)

```cpp
Vector3d sphere_position(5.0, 5.0, 6.0);
```

```json
{
  "initializer": "(5.0, 5.0, 6.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-a55e4813dab4f587b3db0818"></a>

## sphere\_velocity

**local** · `s-a55e4813dab4f587b3db0818`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L87">Original source, line 87</a>

Enclosing declaration: [RectangleSphereCollisionTest.CenterOfRectangle](TestBoxShape.cpp.md#s-5e9f5f3af345a466527f97d0)

```cpp
Vector3d sphere_velocity(0.0, 0.0, -10.0);
```

```json
{
  "initializer": "(0.0, 0.0, -10.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-6d11937d2a2053db1a5e48f1"></a>

## sphere\_radius

**local** · `s-6d11937d2a2053db1a5e48f1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L88">Original source, line 88</a>

Enclosing declaration: [RectangleSphereCollisionTest.CenterOfRectangle](TestBoxShape.cpp.md#s-5e9f5f3af345a466527f97d0)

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

<a id="s-90bc3278343b2cc68605c159"></a>

## collision\_point

**local** · `s-90bc3278343b2cc68605c159`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L90">Original source, line 90</a>

Enclosing declaration: [RectangleSphereCollisionTest.CenterOfRectangle](TestBoxShape.cpp.md#s-5e9f5f3af345a466527f97d0)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-1da4fbf60e3352f666fa8502"></a>

## collision\_time

**local** · `s-1da4fbf60e3352f666fa8502`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L91">Original source, line 91</a>

Enclosing declaration: [RectangleSphereCollisionTest.CenterOfRectangle](TestBoxShape.cpp.md#s-5e9f5f3af345a466527f97d0)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-6c1f03e93bc95e1ffd35144a"></a>

## normal

**local** · `s-6c1f03e93bc95e1ffd35144a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L92">Original source, line 92</a>

Enclosing declaration: [RectangleSphereCollisionTest.CenterOfRectangle](TestBoxShape.cpp.md#s-5e9f5f3af345a466527f97d0)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-a24d83eb1b1307893b75b7c2"></a>

## collision\_exists

**local** · `s-a24d83eb1b1307893b75b7c2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L93">Original source, line 93</a>

Enclosing declaration: [RectangleSphereCollisionTest.CenterOfRectangle](TestBoxShape.cpp.md#s-5e9f5f3af345a466527f97d0)

```cpp
bool collision_exists = side.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal);
```

```json
{
  "initializer": "side.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-99271dcfe9b59ce40b8fcc48"></a>

## ASSERT\_TRUE

**macro\_use** · `s-99271dcfe9b59ce40b8fcc48`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L95">Original source, line 95</a>

Enclosing declaration: [RectangleSphereCollisionTest.CenterOfRectangle](TestBoxShape.cpp.md#s-5e9f5f3af345a466527f97d0)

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

<a id="s-e717ff37ce5124723b623faa"></a>

## ASSERT\_EQ

**macro\_use** · `s-e717ff37ce5124723b623faa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L96">Original source, line 96</a>

Enclosing declaration: [RectangleSphereCollisionTest.CenterOfRectangle](TestBoxShape.cpp.md#s-5e9f5f3af345a466527f97d0)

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

<a id="s-7ae015bce75e98417b642fa2"></a>

## ASSERT\_EQ

**macro\_use** · `s-7ae015bce75e98417b642fa2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L97">Original source, line 97</a>

Enclosing declaration: [RectangleSphereCollisionTest.CenterOfRectangle](TestBoxShape.cpp.md#s-5e9f5f3af345a466527f97d0)

```cpp
ASSERT_EQ(Vector3d(5.0, 5.0, 0.0), collision_point)
```

```json
{
  "arguments": [
    "Vector3d(5.0, 5.0, 0.0)",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-734cae2f0541a29fded73460"></a>

## ASSERT\_EQ

**macro\_use** · `s-734cae2f0541a29fded73460`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L98">Original source, line 98</a>

Enclosing declaration: [RectangleSphereCollisionTest.CenterOfRectangle](TestBoxShape.cpp.md#s-5e9f5f3af345a466527f97d0)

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

<a id="s-cfd461d7cb9b81dacda919f4"></a>

## TEST\_F

**macro\_use** · `s-cfd461d7cb9b81dacda919f4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L102">Original source, line 102</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeLeftSide](TestBoxShape.cpp.md#s-555d6b5ea9ff270d84ce346a)

```cpp
TEST_F(RectangleSphereCollisionTest, GrazeLeftSide)
```

```json
{
  "arguments": [
    "RectangleSphereCollisionTest",
    "GrazeLeftSide"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-555d6b5ea9ff270d84ce346a"></a>

## RectangleSphereCollisionTest.GrazeLeftSide

**test** · `s-555d6b5ea9ff270d84ce346a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L102">Original source, line 102</a>

```cpp
TEST_F(RectangleSphereCollisionTest, GrazeLeftSide)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-07d4ba360e5ed6897388adc6"></a>

## sphere\_position

**local** · `s-07d4ba360e5ed6897388adc6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L104">Original source, line 104</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeLeftSide](TestBoxShape.cpp.md#s-555d6b5ea9ff270d84ce346a)

```cpp
Vector3d sphere_position(-1.0, 5.0, 5.0);
```

```json
{
  "initializer": "(-1.0, 5.0, 5.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-46f6af3fa1d7844506c1a141"></a>

## sphere\_velocity

**local** · `s-46f6af3fa1d7844506c1a141`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L105">Original source, line 105</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeLeftSide](TestBoxShape.cpp.md#s-555d6b5ea9ff270d84ce346a)

```cpp
Vector3d sphere_velocity(0.0, 0.0, -10.0);
```

```json
{
  "initializer": "(0.0, 0.0, -10.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-7f484a0ec5937dbce36b0dbf"></a>

## sphere\_radius

**local** · `s-7f484a0ec5937dbce36b0dbf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L106">Original source, line 106</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeLeftSide](TestBoxShape.cpp.md#s-555d6b5ea9ff270d84ce346a)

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

<a id="s-2ff6234a922147c44df9b40b"></a>

## collision\_point

**local** · `s-2ff6234a922147c44df9b40b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L108">Original source, line 108</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeLeftSide](TestBoxShape.cpp.md#s-555d6b5ea9ff270d84ce346a)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-28697527b68e4675ed4fee36"></a>

## collision\_time

**local** · `s-28697527b68e4675ed4fee36`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L109">Original source, line 109</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeLeftSide](TestBoxShape.cpp.md#s-555d6b5ea9ff270d84ce346a)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-5bd79e6760e42e4e0d2db6da"></a>

## normal

**local** · `s-5bd79e6760e42e4e0d2db6da`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L110">Original source, line 110</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeLeftSide](TestBoxShape.cpp.md#s-555d6b5ea9ff270d84ce346a)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-26673639039096e57e3e0d42"></a>

## collision\_exists

**local** · `s-26673639039096e57e3e0d42`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L111">Original source, line 111</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeLeftSide](TestBoxShape.cpp.md#s-555d6b5ea9ff270d84ce346a)

```cpp
bool collision_exists = side.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal);
```

```json
{
  "initializer": "side.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-35f21b56080e7d02d0dacb87"></a>

## ASSERT\_TRUE

**macro\_use** · `s-35f21b56080e7d02d0dacb87`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L113">Original source, line 113</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeLeftSide](TestBoxShape.cpp.md#s-555d6b5ea9ff270d84ce346a)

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

<a id="s-8d5d04ebe67c69ac102e33c3"></a>

## ASSERT\_EQ

**macro\_use** · `s-8d5d04ebe67c69ac102e33c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L114">Original source, line 114</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeLeftSide](TestBoxShape.cpp.md#s-555d6b5ea9ff270d84ce346a)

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

<a id="s-3f5799fb386d3f002a590fc2"></a>

## ASSERT\_EQ

**macro\_use** · `s-3f5799fb386d3f002a590fc2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L115">Original source, line 115</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeLeftSide](TestBoxShape.cpp.md#s-555d6b5ea9ff270d84ce346a)

```cpp
ASSERT_EQ(Vector3d(0.0, 5.0, 0.0), collision_point)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 5.0, 0.0)",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5d9d75d890ddcf7158001ce4"></a>

## ASSERT\_EQ

**macro\_use** · `s-5d9d75d890ddcf7158001ce4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L116">Original source, line 116</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeLeftSide](TestBoxShape.cpp.md#s-555d6b5ea9ff270d84ce346a)

```cpp
ASSERT_EQ(Vector3d(-1.0, 0.0, 0.0), normal)
```

```json
{
  "arguments": [
    "Vector3d(-1.0, 0.0, 0.0)",
    "normal"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e08e3b8459fe9e9d011cb5a2"></a>

## TEST\_F

**macro\_use** · `s-e08e3b8459fe9e9d011cb5a2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L119">Original source, line 119</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeRightSide](TestBoxShape.cpp.md#s-915436a23a762c66d6bf9ed6)

```cpp
TEST_F(RectangleSphereCollisionTest, GrazeRightSide)
```

```json
{
  "arguments": [
    "RectangleSphereCollisionTest",
    "GrazeRightSide"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-915436a23a762c66d6bf9ed6"></a>

## RectangleSphereCollisionTest.GrazeRightSide

**test** · `s-915436a23a762c66d6bf9ed6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L119">Original source, line 119</a>

```cpp
TEST_F(RectangleSphereCollisionTest, GrazeRightSide)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-a8c90ac03c54c5e8976b451c"></a>

## sphere\_position

**local** · `s-a8c90ac03c54c5e8976b451c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L121">Original source, line 121</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeRightSide](TestBoxShape.cpp.md#s-915436a23a762c66d6bf9ed6)

```cpp
Vector3d sphere_position(11.0, 5.0, 5.0);
```

```json
{
  "initializer": "(11.0, 5.0, 5.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-4a5ef2bb1f30b82f5ea90f86"></a>

## sphere\_velocity

**local** · `s-4a5ef2bb1f30b82f5ea90f86`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L122">Original source, line 122</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeRightSide](TestBoxShape.cpp.md#s-915436a23a762c66d6bf9ed6)

```cpp
Vector3d sphere_velocity(0.0, 0.0, -10.0);
```

```json
{
  "initializer": "(0.0, 0.0, -10.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-ba4ddf555a1f43eeb22b34e2"></a>

## sphere\_radius

**local** · `s-ba4ddf555a1f43eeb22b34e2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L123">Original source, line 123</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeRightSide](TestBoxShape.cpp.md#s-915436a23a762c66d6bf9ed6)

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

<a id="s-dc83ccdd6297e700dace48bd"></a>

## collision\_point

**local** · `s-dc83ccdd6297e700dace48bd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L125">Original source, line 125</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeRightSide](TestBoxShape.cpp.md#s-915436a23a762c66d6bf9ed6)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-266b8234a1b3cee683fe64bf"></a>

## collision\_time

**local** · `s-266b8234a1b3cee683fe64bf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L126">Original source, line 126</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeRightSide](TestBoxShape.cpp.md#s-915436a23a762c66d6bf9ed6)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-295798f369437d591e798a13"></a>

## normal

**local** · `s-295798f369437d591e798a13`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L127">Original source, line 127</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeRightSide](TestBoxShape.cpp.md#s-915436a23a762c66d6bf9ed6)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-d088000c6d53b1156c32ec93"></a>

## collision\_exists

**local** · `s-d088000c6d53b1156c32ec93`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L128">Original source, line 128</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeRightSide](TestBoxShape.cpp.md#s-915436a23a762c66d6bf9ed6)

```cpp
bool collision_exists = side.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal);
```

```json
{
  "initializer": "side.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-d6aaf70d3da97c521f7a51f2"></a>

## ASSERT\_TRUE

**macro\_use** · `s-d6aaf70d3da97c521f7a51f2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L130">Original source, line 130</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeRightSide](TestBoxShape.cpp.md#s-915436a23a762c66d6bf9ed6)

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

<a id="s-a3e0605bd274e075cadc208f"></a>

## ASSERT\_EQ

**macro\_use** · `s-a3e0605bd274e075cadc208f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L131">Original source, line 131</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeRightSide](TestBoxShape.cpp.md#s-915436a23a762c66d6bf9ed6)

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

<a id="s-b2bc63eb49561424583338ab"></a>

## ASSERT\_EQ

**macro\_use** · `s-b2bc63eb49561424583338ab`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L132">Original source, line 132</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeRightSide](TestBoxShape.cpp.md#s-915436a23a762c66d6bf9ed6)

```cpp
ASSERT_EQ(Vector3d(10.0, 5.0, 0.0), collision_point)
```

```json
{
  "arguments": [
    "Vector3d(10.0, 5.0, 0.0)",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-072594c7a89d6fefd98f6f21"></a>

## ASSERT\_EQ

**macro\_use** · `s-072594c7a89d6fefd98f6f21`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L133">Original source, line 133</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeRightSide](TestBoxShape.cpp.md#s-915436a23a762c66d6bf9ed6)

```cpp
ASSERT_EQ(Vector3d(1.0, 0.0, 0.0), normal)
```

```json
{
  "arguments": [
    "Vector3d(1.0, 0.0, 0.0)",
    "normal"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-487c464cf43346e5bbac4834"></a>

## TEST\_F

**macro\_use** · `s-487c464cf43346e5bbac4834`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L136">Original source, line 136</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeTopSide](TestBoxShape.cpp.md#s-f1ae74440c22dd5a546f18fd)

```cpp
TEST_F(RectangleSphereCollisionTest, GrazeTopSide)
```

```json
{
  "arguments": [
    "RectangleSphereCollisionTest",
    "GrazeTopSide"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-f1ae74440c22dd5a546f18fd"></a>

## RectangleSphereCollisionTest.GrazeTopSide

**test** · `s-f1ae74440c22dd5a546f18fd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L136">Original source, line 136</a>

```cpp
TEST_F(RectangleSphereCollisionTest, GrazeTopSide)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-280fbf10c566d848f7c1f7ed"></a>

## sphere\_position

**local** · `s-280fbf10c566d848f7c1f7ed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L138">Original source, line 138</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeTopSide](TestBoxShape.cpp.md#s-f1ae74440c22dd5a546f18fd)

```cpp
Vector3d sphere_position(5.0, 11.0, 5.0);
```

```json
{
  "initializer": "(5.0, 11.0, 5.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-d3b8d0a0a48a4da28cbf23ed"></a>

## sphere\_velocity

**local** · `s-d3b8d0a0a48a4da28cbf23ed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L139">Original source, line 139</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeTopSide](TestBoxShape.cpp.md#s-f1ae74440c22dd5a546f18fd)

```cpp
Vector3d sphere_velocity(0.0, 0.0, -10.0);
```

```json
{
  "initializer": "(0.0, 0.0, -10.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-7487bdf29ecdad0e870099bf"></a>

## sphere\_radius

**local** · `s-7487bdf29ecdad0e870099bf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L140">Original source, line 140</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeTopSide](TestBoxShape.cpp.md#s-f1ae74440c22dd5a546f18fd)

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

<a id="s-95507758a9e8414d61237f2a"></a>

## collision\_point

**local** · `s-95507758a9e8414d61237f2a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L142">Original source, line 142</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeTopSide](TestBoxShape.cpp.md#s-f1ae74440c22dd5a546f18fd)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-85a1ca5b0a4fce5337778ce5"></a>

## collision\_time

**local** · `s-85a1ca5b0a4fce5337778ce5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L143">Original source, line 143</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeTopSide](TestBoxShape.cpp.md#s-f1ae74440c22dd5a546f18fd)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-3404e4105c2f8d91df3a97c1"></a>

## normal

**local** · `s-3404e4105c2f8d91df3a97c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L144">Original source, line 144</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeTopSide](TestBoxShape.cpp.md#s-f1ae74440c22dd5a546f18fd)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e9d03d1e2e4e4dd6e2389ce2"></a>

## collision\_exists

**local** · `s-e9d03d1e2e4e4dd6e2389ce2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L145">Original source, line 145</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeTopSide](TestBoxShape.cpp.md#s-f1ae74440c22dd5a546f18fd)

```cpp
bool collision_exists = side.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal);
```

```json
{
  "initializer": "side.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-f22ca2d3fc81a6247627c7cf"></a>

## ASSERT\_TRUE

**macro\_use** · `s-f22ca2d3fc81a6247627c7cf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L147">Original source, line 147</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeTopSide](TestBoxShape.cpp.md#s-f1ae74440c22dd5a546f18fd)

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

<a id="s-6ac8a4aa859aba324ac0a780"></a>

## ASSERT\_EQ

**macro\_use** · `s-6ac8a4aa859aba324ac0a780`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L148">Original source, line 148</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeTopSide](TestBoxShape.cpp.md#s-f1ae74440c22dd5a546f18fd)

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

<a id="s-786be6afef5154dfe7fc51b5"></a>

## ASSERT\_EQ

**macro\_use** · `s-786be6afef5154dfe7fc51b5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L149">Original source, line 149</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeTopSide](TestBoxShape.cpp.md#s-f1ae74440c22dd5a546f18fd)

```cpp
ASSERT_EQ(Vector3d(5.0, 10.0, 0.0), collision_point)
```

```json
{
  "arguments": [
    "Vector3d(5.0, 10.0, 0.0)",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6d54a5894f55e9f16b43a727"></a>

## ASSERT\_EQ

**macro\_use** · `s-6d54a5894f55e9f16b43a727`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L150">Original source, line 150</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeTopSide](TestBoxShape.cpp.md#s-f1ae74440c22dd5a546f18fd)

```cpp
ASSERT_EQ(Vector3d(0.0, 1.0, 0.0), normal)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 1.0, 0.0)",
    "normal"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-194649c34312e4c7257af2db"></a>

## TEST\_F

**macro\_use** · `s-194649c34312e4c7257af2db`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L153">Original source, line 153</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeBottomSide](TestBoxShape.cpp.md#s-9b2da32a498d685609ddcdf4)

```cpp
TEST_F(RectangleSphereCollisionTest, GrazeBottomSide)
```

```json
{
  "arguments": [
    "RectangleSphereCollisionTest",
    "GrazeBottomSide"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-9b2da32a498d685609ddcdf4"></a>

## RectangleSphereCollisionTest.GrazeBottomSide

**test** · `s-9b2da32a498d685609ddcdf4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L153">Original source, line 153</a>

```cpp
TEST_F(RectangleSphereCollisionTest, GrazeBottomSide)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-4e4c11ce6d48ccfe8eb8710d"></a>

## sphere\_position

**local** · `s-4e4c11ce6d48ccfe8eb8710d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L155">Original source, line 155</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeBottomSide](TestBoxShape.cpp.md#s-9b2da32a498d685609ddcdf4)

```cpp
Vector3d sphere_position(5.0, -1.0, 5.0);
```

```json
{
  "initializer": "(5.0, -1.0, 5.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-66ee891917ab144885620bdf"></a>

## sphere\_velocity

**local** · `s-66ee891917ab144885620bdf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L156">Original source, line 156</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeBottomSide](TestBoxShape.cpp.md#s-9b2da32a498d685609ddcdf4)

```cpp
Vector3d sphere_velocity(0.0, 0.0, -10.0);
```

```json
{
  "initializer": "(0.0, 0.0, -10.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-8300dcbc79c32370ef211eee"></a>

## sphere\_radius

**local** · `s-8300dcbc79c32370ef211eee`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L157">Original source, line 157</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeBottomSide](TestBoxShape.cpp.md#s-9b2da32a498d685609ddcdf4)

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

<a id="s-3de3fabe69b9c892cfb1c1e1"></a>

## collision\_point

**local** · `s-3de3fabe69b9c892cfb1c1e1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L159">Original source, line 159</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeBottomSide](TestBoxShape.cpp.md#s-9b2da32a498d685609ddcdf4)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-94845d9156d75928040e94c9"></a>

## collision\_time

**local** · `s-94845d9156d75928040e94c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L160">Original source, line 160</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeBottomSide](TestBoxShape.cpp.md#s-9b2da32a498d685609ddcdf4)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-8d205c31d010a10b9e1df05b"></a>

## normal

**local** · `s-8d205c31d010a10b9e1df05b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L161">Original source, line 161</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeBottomSide](TestBoxShape.cpp.md#s-9b2da32a498d685609ddcdf4)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-d0b7d3f74325a09ead6b95ea"></a>

## collision\_exists

**local** · `s-d0b7d3f74325a09ead6b95ea`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L162">Original source, line 162</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeBottomSide](TestBoxShape.cpp.md#s-9b2da32a498d685609ddcdf4)

```cpp
bool collision_exists = side.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal);
```

```json
{
  "initializer": "side.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-f0e4bcb05ff9bc2da02350ec"></a>

## ASSERT\_TRUE

**macro\_use** · `s-f0e4bcb05ff9bc2da02350ec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L164">Original source, line 164</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeBottomSide](TestBoxShape.cpp.md#s-9b2da32a498d685609ddcdf4)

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

<a id="s-53e08c2232356e79a1f5107d"></a>

## ASSERT\_EQ

**macro\_use** · `s-53e08c2232356e79a1f5107d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L165">Original source, line 165</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeBottomSide](TestBoxShape.cpp.md#s-9b2da32a498d685609ddcdf4)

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

<a id="s-c018d618f2236692c453f4bc"></a>

## ASSERT\_EQ

**macro\_use** · `s-c018d618f2236692c453f4bc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L166">Original source, line 166</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeBottomSide](TestBoxShape.cpp.md#s-9b2da32a498d685609ddcdf4)

```cpp
ASSERT_EQ(Vector3d(5.0, 0.0, 0.0), collision_point)
```

```json
{
  "arguments": [
    "Vector3d(5.0, 0.0, 0.0)",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a1912e5944e9acd0f867390a"></a>

## ASSERT\_EQ

**macro\_use** · `s-a1912e5944e9acd0f867390a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L167">Original source, line 167</a>

Enclosing declaration: [RectangleSphereCollisionTest.GrazeBottomSide](TestBoxShape.cpp.md#s-9b2da32a498d685609ddcdf4)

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

<a id="s-0ac08a6b12ecd3ae10cb4219"></a>

## CubeCollisionTest

**class** · `s-0ac08a6b12ecd3ae10cb4219`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L170">Original source, line 170</a>

```cpp
class CubeCollisionTest : public ::testing::Test
```

```json
{
  "bases": [
    ": public ::testing::Test"
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-66db75142ccc8bad53915a78"></a>

## box

**field** · `s-66db75142ccc8bad53915a78`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L173">Original source, line 173</a>

Enclosing declaration: [CubeCollisionTest](TestBoxShape.cpp.md#s-0ac08a6b12ecd3ae10cb4219)

```cpp
BoxShape box;
```

```json
{
  "access": "protected",
  "role": "declaration",
  "type": "BoxShape"
}
```

<a id="s-8cbc3cb6956ff8903f4852d7"></a>

## SetUp

**method** · `s-8cbc3cb6956ff8903f4852d7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L174">Original source, line 174</a>

Enclosing declaration: [CubeCollisionTest](TestBoxShape.cpp.md#s-0ac08a6b12ecd3ae10cb4219)

```cpp
virtual void SetUp()
```

```json
{
  "access": "protected",
  "qualifiers": [
    "virtual"
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-7b79e08f5b72de28c7c2cb7a"></a>

## corner

**local** · `s-7b79e08f5b72de28c7c2cb7a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L176">Original source, line 176</a>

Enclosing declaration: [CubeCollisionTest::SetUp](TestBoxShape.cpp.md#s-8cbc3cb6956ff8903f4852d7)

```cpp
Vector3d corner(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-d793c155234d379149564df6"></a>

## local\_x

**local** · `s-d793c155234d379149564df6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L177">Original source, line 177</a>

Enclosing declaration: [CubeCollisionTest::SetUp](TestBoxShape.cpp.md#s-8cbc3cb6956ff8903f4852d7)

```cpp
Vector3d local_x(10.0, 0.0, 0.0);
```

```json
{
  "initializer": "(10.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-071365f4f9c295b481b35a86"></a>

## local\_y

**local** · `s-071365f4f9c295b481b35a86`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L178">Original source, line 178</a>

Enclosing declaration: [CubeCollisionTest::SetUp](TestBoxShape.cpp.md#s-8cbc3cb6956ff8903f4852d7)

```cpp
Vector3d local_y(0.0, 10.0, 0.0);
```

```json
{
  "initializer": "(0.0, 10.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-622d0f8e5cfd41a8d267b767"></a>

## local\_z

**local** · `s-622d0f8e5cfd41a8d267b767`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L179">Original source, line 179</a>

Enclosing declaration: [CubeCollisionTest::SetUp](TestBoxShape.cpp.md#s-8cbc3cb6956ff8903f4852d7)

```cpp
Vector3d local_z(0.0, 0.0, 10.0);
```

```json
{
  "initializer": "(0.0, 0.0, 10.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-4334ee396c6ec84191a0c5bc"></a>

## TEST\_F

**macro\_use** · `s-4334ee396c6ec84191a0c5bc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L184">Original source, line 184</a>

Enclosing declaration: [CubeCollisionTest.FrontCenter](TestBoxShape.cpp.md#s-31ea3e5e309e4336f5d1fc70)

```cpp
TEST_F(CubeCollisionTest, FrontCenter)
```

```json
{
  "arguments": [
    "CubeCollisionTest",
    "FrontCenter"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-31ea3e5e309e4336f5d1fc70"></a>

## CubeCollisionTest.FrontCenter

**test** · `s-31ea3e5e309e4336f5d1fc70`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L184">Original source, line 184</a>

```cpp
TEST_F(CubeCollisionTest, FrontCenter)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-c5841ee858ddda4828805078"></a>

## sphere\_position

**local** · `s-c5841ee858ddda4828805078`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L186">Original source, line 186</a>

Enclosing declaration: [CubeCollisionTest.FrontCenter](TestBoxShape.cpp.md#s-31ea3e5e309e4336f5d1fc70)

```cpp
Vector3d sphere_position(5.0, 5.0, 16.0);
```

```json
{
  "initializer": "(5.0, 5.0, 16.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-8be5878f924cbfcf3efe81e3"></a>

## sphere\_velocity

**local** · `s-8be5878f924cbfcf3efe81e3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L187">Original source, line 187</a>

Enclosing declaration: [CubeCollisionTest.FrontCenter](TestBoxShape.cpp.md#s-31ea3e5e309e4336f5d1fc70)

```cpp
Vector3d sphere_velocity(0.0, 0.0, -10.0);
```

```json
{
  "initializer": "(0.0, 0.0, -10.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-a04c63ee66d02a102442f1b2"></a>

## sphere\_radius

**local** · `s-a04c63ee66d02a102442f1b2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L188">Original source, line 188</a>

Enclosing declaration: [CubeCollisionTest.FrontCenter](TestBoxShape.cpp.md#s-31ea3e5e309e4336f5d1fc70)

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

<a id="s-12434fdf1c3073db677a75f4"></a>

## collision\_point

**local** · `s-12434fdf1c3073db677a75f4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L190">Original source, line 190</a>

Enclosing declaration: [CubeCollisionTest.FrontCenter](TestBoxShape.cpp.md#s-31ea3e5e309e4336f5d1fc70)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-36e231dc691bc8e34cb72c7a"></a>

## collision\_time

**local** · `s-36e231dc691bc8e34cb72c7a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L191">Original source, line 191</a>

Enclosing declaration: [CubeCollisionTest.FrontCenter](TestBoxShape.cpp.md#s-31ea3e5e309e4336f5d1fc70)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-b4a844a27d38e5b2ad971647"></a>

## normal

**local** · `s-b4a844a27d38e5b2ad971647`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L192">Original source, line 192</a>

Enclosing declaration: [CubeCollisionTest.FrontCenter](TestBoxShape.cpp.md#s-31ea3e5e309e4336f5d1fc70)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-1d37a546de53c72dd8c0b5fc"></a>

## collision\_exists

**local** · `s-1d37a546de53c72dd8c0b5fc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L193">Original source, line 193</a>

Enclosing declaration: [CubeCollisionTest.FrontCenter](TestBoxShape.cpp.md#s-31ea3e5e309e4336f5d1fc70)

```cpp
bool collision_exists = box.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal);
```

```json
{
  "initializer": "box.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-e43f1a5fe2d0b5ec2091e5f4"></a>

## ASSERT\_TRUE

**macro\_use** · `s-e43f1a5fe2d0b5ec2091e5f4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L195">Original source, line 195</a>

Enclosing declaration: [CubeCollisionTest.FrontCenter](TestBoxShape.cpp.md#s-31ea3e5e309e4336f5d1fc70)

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

<a id="s-64cfcc8cdb30997ab39fcc4e"></a>

## ASSERT\_EQ

**macro\_use** · `s-64cfcc8cdb30997ab39fcc4e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L196">Original source, line 196</a>

Enclosing declaration: [CubeCollisionTest.FrontCenter](TestBoxShape.cpp.md#s-31ea3e5e309e4336f5d1fc70)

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

<a id="s-ebb7fc7070d155cf3fbf759f"></a>

## ASSERT\_EQ

**macro\_use** · `s-ebb7fc7070d155cf3fbf759f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L197">Original source, line 197</a>

Enclosing declaration: [CubeCollisionTest.FrontCenter](TestBoxShape.cpp.md#s-31ea3e5e309e4336f5d1fc70)

```cpp
ASSERT_EQ(Vector3d(5.0, 5.0, 10.0), collision_point)
```

```json
{
  "arguments": [
    "Vector3d(5.0, 5.0, 10.0)",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8ee37de5984ff991f28d9fa1"></a>

## ASSERT\_EQ

**macro\_use** · `s-8ee37de5984ff991f28d9fa1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L198">Original source, line 198</a>

Enclosing declaration: [CubeCollisionTest.FrontCenter](TestBoxShape.cpp.md#s-31ea3e5e309e4336f5d1fc70)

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

<a id="s-085fc44b23328d51a6aa8f49"></a>

## TEST\_F

**macro\_use** · `s-085fc44b23328d51a6aa8f49`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L201">Original source, line 201</a>

Enclosing declaration: [CubeCollisionTest.BackCenter](TestBoxShape.cpp.md#s-8c24049aa68a003a2343a582)

```cpp
TEST_F(CubeCollisionTest, BackCenter)
```

```json
{
  "arguments": [
    "CubeCollisionTest",
    "BackCenter"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8c24049aa68a003a2343a582"></a>

## CubeCollisionTest.BackCenter

**test** · `s-8c24049aa68a003a2343a582`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L201">Original source, line 201</a>

```cpp
TEST_F(CubeCollisionTest, BackCenter)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-87e26ded3e43a524dec4d9c8"></a>

## sphere\_position

**local** · `s-87e26ded3e43a524dec4d9c8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L203">Original source, line 203</a>

Enclosing declaration: [CubeCollisionTest.BackCenter](TestBoxShape.cpp.md#s-8c24049aa68a003a2343a582)

```cpp
Vector3d sphere_position(5.0, 5.0, -6.0);
```

```json
{
  "initializer": "(5.0, 5.0, -6.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-66f5133b8ab65979074d8da4"></a>

## sphere\_velocity

**local** · `s-66f5133b8ab65979074d8da4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L204">Original source, line 204</a>

Enclosing declaration: [CubeCollisionTest.BackCenter](TestBoxShape.cpp.md#s-8c24049aa68a003a2343a582)

```cpp
Vector3d sphere_velocity(0.0, 0.0, 10.0);
```

```json
{
  "initializer": "(0.0, 0.0, 10.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-d4c8626d86fe0841ddc757b0"></a>

## sphere\_radius

**local** · `s-d4c8626d86fe0841ddc757b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L205">Original source, line 205</a>

Enclosing declaration: [CubeCollisionTest.BackCenter](TestBoxShape.cpp.md#s-8c24049aa68a003a2343a582)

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

<a id="s-7fcf108b6addfa7a0157b7a7"></a>

## collision\_point

**local** · `s-7fcf108b6addfa7a0157b7a7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L207">Original source, line 207</a>

Enclosing declaration: [CubeCollisionTest.BackCenter](TestBoxShape.cpp.md#s-8c24049aa68a003a2343a582)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f7ff3b504f2060906b90bd49"></a>

## collision\_time

**local** · `s-f7ff3b504f2060906b90bd49`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L208">Original source, line 208</a>

Enclosing declaration: [CubeCollisionTest.BackCenter](TestBoxShape.cpp.md#s-8c24049aa68a003a2343a582)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-f6f10127dac7c164d8b779e1"></a>

## normal

**local** · `s-f6f10127dac7c164d8b779e1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L209">Original source, line 209</a>

Enclosing declaration: [CubeCollisionTest.BackCenter](TestBoxShape.cpp.md#s-8c24049aa68a003a2343a582)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-2818772559274ed3165015af"></a>

## collision\_exists

**local** · `s-2818772559274ed3165015af`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L210">Original source, line 210</a>

Enclosing declaration: [CubeCollisionTest.BackCenter](TestBoxShape.cpp.md#s-8c24049aa68a003a2343a582)

```cpp
bool collision_exists = box.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal);
```

```json
{
  "initializer": "box.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-9492cfa57929cc63b0088800"></a>

## ASSERT\_TRUE

**macro\_use** · `s-9492cfa57929cc63b0088800`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L212">Original source, line 212</a>

Enclosing declaration: [CubeCollisionTest.BackCenter](TestBoxShape.cpp.md#s-8c24049aa68a003a2343a582)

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

<a id="s-480cb58bebe1fe22e49f0be2"></a>

## ASSERT\_EQ

**macro\_use** · `s-480cb58bebe1fe22e49f0be2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L213">Original source, line 213</a>

Enclosing declaration: [CubeCollisionTest.BackCenter](TestBoxShape.cpp.md#s-8c24049aa68a003a2343a582)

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

<a id="s-3fbd8a9a7ce4101b28714690"></a>

## ASSERT\_EQ

**macro\_use** · `s-3fbd8a9a7ce4101b28714690`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L214">Original source, line 214</a>

Enclosing declaration: [CubeCollisionTest.BackCenter](TestBoxShape.cpp.md#s-8c24049aa68a003a2343a582)

```cpp
ASSERT_EQ(Vector3d(5.0, 5.0, 0.0), collision_point)
```

```json
{
  "arguments": [
    "Vector3d(5.0, 5.0, 0.0)",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-dd93a1328c01111fff6dbe3a"></a>

## ASSERT\_EQ

**macro\_use** · `s-dd93a1328c01111fff6dbe3a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L215">Original source, line 215</a>

Enclosing declaration: [CubeCollisionTest.BackCenter](TestBoxShape.cpp.md#s-8c24049aa68a003a2343a582)

```cpp
ASSERT_EQ(Vector3d(0.0, 0.0, -1.0), normal)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 0.0, -1.0)",
    "normal"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6c4d30f895d1efdfd758a66a"></a>

## TEST\_F

**macro\_use** · `s-6c4d30f895d1efdfd758a66a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L218">Original source, line 218</a>

Enclosing declaration: [CubeCollisionTest.LeftCenter](TestBoxShape.cpp.md#s-f33c918e1aed3b4417bfeb01)

```cpp
TEST_F(CubeCollisionTest, LeftCenter)
```

```json
{
  "arguments": [
    "CubeCollisionTest",
    "LeftCenter"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-f33c918e1aed3b4417bfeb01"></a>

## CubeCollisionTest.LeftCenter

**test** · `s-f33c918e1aed3b4417bfeb01`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L218">Original source, line 218</a>

```cpp
TEST_F(CubeCollisionTest, LeftCenter)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-481107bea2107f45b006df57"></a>

## sphere\_position

**local** · `s-481107bea2107f45b006df57`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L220">Original source, line 220</a>

Enclosing declaration: [CubeCollisionTest.LeftCenter](TestBoxShape.cpp.md#s-f33c918e1aed3b4417bfeb01)

```cpp
Vector3d sphere_position(-6.0, 5.0, 5.0);
```

```json
{
  "initializer": "(-6.0, 5.0, 5.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f236021b945d3e45af0c09ef"></a>

## sphere\_velocity

**local** · `s-f236021b945d3e45af0c09ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L221">Original source, line 221</a>

Enclosing declaration: [CubeCollisionTest.LeftCenter](TestBoxShape.cpp.md#s-f33c918e1aed3b4417bfeb01)

```cpp
Vector3d sphere_velocity(10.0, 0.0, 0.0);
```

```json
{
  "initializer": "(10.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f99e120a7ec539064ce7d6fb"></a>

## sphere\_radius

**local** · `s-f99e120a7ec539064ce7d6fb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L222">Original source, line 222</a>

Enclosing declaration: [CubeCollisionTest.LeftCenter](TestBoxShape.cpp.md#s-f33c918e1aed3b4417bfeb01)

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

<a id="s-908b5a84870a8f5b728f918f"></a>

## collision\_point

**local** · `s-908b5a84870a8f5b728f918f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L224">Original source, line 224</a>

Enclosing declaration: [CubeCollisionTest.LeftCenter](TestBoxShape.cpp.md#s-f33c918e1aed3b4417bfeb01)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-4f0f75c042983227b513f336"></a>

## collision\_time

**local** · `s-4f0f75c042983227b513f336`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L225">Original source, line 225</a>

Enclosing declaration: [CubeCollisionTest.LeftCenter](TestBoxShape.cpp.md#s-f33c918e1aed3b4417bfeb01)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4df278bcc5b2d8859e1b2b00"></a>

## normal

**local** · `s-4df278bcc5b2d8859e1b2b00`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L226">Original source, line 226</a>

Enclosing declaration: [CubeCollisionTest.LeftCenter](TestBoxShape.cpp.md#s-f33c918e1aed3b4417bfeb01)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-41f60660bbe154ebad9ba52e"></a>

## collision\_exists

**local** · `s-41f60660bbe154ebad9ba52e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L227">Original source, line 227</a>

Enclosing declaration: [CubeCollisionTest.LeftCenter](TestBoxShape.cpp.md#s-f33c918e1aed3b4417bfeb01)

```cpp
bool collision_exists = box.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal);
```

```json
{
  "initializer": "box.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-ab08e141493b0f9d96cb0cc8"></a>

## ASSERT\_TRUE

**macro\_use** · `s-ab08e141493b0f9d96cb0cc8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L229">Original source, line 229</a>

Enclosing declaration: [CubeCollisionTest.LeftCenter](TestBoxShape.cpp.md#s-f33c918e1aed3b4417bfeb01)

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

<a id="s-ddd8dfbca3156b6c8de225bc"></a>

## ASSERT\_EQ

**macro\_use** · `s-ddd8dfbca3156b6c8de225bc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L230">Original source, line 230</a>

Enclosing declaration: [CubeCollisionTest.LeftCenter](TestBoxShape.cpp.md#s-f33c918e1aed3b4417bfeb01)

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

<a id="s-5088b1bfe60b359dd67aa5b4"></a>

## ASSERT\_EQ

**macro\_use** · `s-5088b1bfe60b359dd67aa5b4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L231">Original source, line 231</a>

Enclosing declaration: [CubeCollisionTest.LeftCenter](TestBoxShape.cpp.md#s-f33c918e1aed3b4417bfeb01)

```cpp
ASSERT_EQ(Vector3d(0.0, 5.0, 5.0), collision_point)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 5.0, 5.0)",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-0136e91613ef8d1ecff9014c"></a>

## ASSERT\_EQ

**macro\_use** · `s-0136e91613ef8d1ecff9014c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L232">Original source, line 232</a>

Enclosing declaration: [CubeCollisionTest.LeftCenter](TestBoxShape.cpp.md#s-f33c918e1aed3b4417bfeb01)

```cpp
ASSERT_EQ(Vector3d(-1.0, 0.0, 0.0), normal)
```

```json
{
  "arguments": [
    "Vector3d(-1.0, 0.0, 0.0)",
    "normal"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-55adf37d2949f70fb8c28d2f"></a>

## TEST\_F

**macro\_use** · `s-55adf37d2949f70fb8c28d2f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L235">Original source, line 235</a>

Enclosing declaration: [CubeCollisionTest.RightCenter](TestBoxShape.cpp.md#s-ca9d2c7dd8b38bdfe0137285)

```cpp
TEST_F(CubeCollisionTest, RightCenter)
```

```json
{
  "arguments": [
    "CubeCollisionTest",
    "RightCenter"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-ca9d2c7dd8b38bdfe0137285"></a>

## CubeCollisionTest.RightCenter

**test** · `s-ca9d2c7dd8b38bdfe0137285`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L235">Original source, line 235</a>

```cpp
TEST_F(CubeCollisionTest, RightCenter)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-f2fd813aeefd9ae63a4d0a3e"></a>

## sphere\_position

**local** · `s-f2fd813aeefd9ae63a4d0a3e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L237">Original source, line 237</a>

Enclosing declaration: [CubeCollisionTest.RightCenter](TestBoxShape.cpp.md#s-ca9d2c7dd8b38bdfe0137285)

```cpp
Vector3d sphere_position(16.0, 5.0, 5.0);
```

```json
{
  "initializer": "(16.0, 5.0, 5.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f606b5083263cf3841f45fa4"></a>

## sphere\_velocity

**local** · `s-f606b5083263cf3841f45fa4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L238">Original source, line 238</a>

Enclosing declaration: [CubeCollisionTest.RightCenter](TestBoxShape.cpp.md#s-ca9d2c7dd8b38bdfe0137285)

```cpp
Vector3d sphere_velocity(-10.0, 0.0, 0.0);
```

```json
{
  "initializer": "(-10.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-969c08256e541fb63602d9cd"></a>

## sphere\_radius

**local** · `s-969c08256e541fb63602d9cd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L239">Original source, line 239</a>

Enclosing declaration: [CubeCollisionTest.RightCenter](TestBoxShape.cpp.md#s-ca9d2c7dd8b38bdfe0137285)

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

<a id="s-c41491af9d78e32e15bfe145"></a>

## collision\_point

**local** · `s-c41491af9d78e32e15bfe145`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L241">Original source, line 241</a>

Enclosing declaration: [CubeCollisionTest.RightCenter](TestBoxShape.cpp.md#s-ca9d2c7dd8b38bdfe0137285)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-19eaf8fb2007e39f5363d03d"></a>

## collision\_time

**local** · `s-19eaf8fb2007e39f5363d03d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L242">Original source, line 242</a>

Enclosing declaration: [CubeCollisionTest.RightCenter](TestBoxShape.cpp.md#s-ca9d2c7dd8b38bdfe0137285)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-83dd00657ec373d4bcea6697"></a>

## normal

**local** · `s-83dd00657ec373d4bcea6697`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L243">Original source, line 243</a>

Enclosing declaration: [CubeCollisionTest.RightCenter](TestBoxShape.cpp.md#s-ca9d2c7dd8b38bdfe0137285)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-2cd2b75f1d48b1a853d1aa6c"></a>

## collision\_exists

**local** · `s-2cd2b75f1d48b1a853d1aa6c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L244">Original source, line 244</a>

Enclosing declaration: [CubeCollisionTest.RightCenter](TestBoxShape.cpp.md#s-ca9d2c7dd8b38bdfe0137285)

```cpp
bool collision_exists = box.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal);
```

```json
{
  "initializer": "box.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-465d6c116c04cd890cf76205"></a>

## ASSERT\_TRUE

**macro\_use** · `s-465d6c116c04cd890cf76205`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L246">Original source, line 246</a>

Enclosing declaration: [CubeCollisionTest.RightCenter](TestBoxShape.cpp.md#s-ca9d2c7dd8b38bdfe0137285)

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

<a id="s-d7f49190158a7d0820ae5146"></a>

## ASSERT\_EQ

**macro\_use** · `s-d7f49190158a7d0820ae5146`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L247">Original source, line 247</a>

Enclosing declaration: [CubeCollisionTest.RightCenter](TestBoxShape.cpp.md#s-ca9d2c7dd8b38bdfe0137285)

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

<a id="s-c94155c1d39e35634a601aa6"></a>

## ASSERT\_EQ

**macro\_use** · `s-c94155c1d39e35634a601aa6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L248">Original source, line 248</a>

Enclosing declaration: [CubeCollisionTest.RightCenter](TestBoxShape.cpp.md#s-ca9d2c7dd8b38bdfe0137285)

```cpp
ASSERT_EQ(Vector3d(10.0, 5.0, 5.0), collision_point)
```

```json
{
  "arguments": [
    "Vector3d(10.0, 5.0, 5.0)",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5bbcb93f1242810df5e63b9a"></a>

## ASSERT\_EQ

**macro\_use** · `s-5bbcb93f1242810df5e63b9a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L249">Original source, line 249</a>

Enclosing declaration: [CubeCollisionTest.RightCenter](TestBoxShape.cpp.md#s-ca9d2c7dd8b38bdfe0137285)

```cpp
ASSERT_EQ(Vector3d(1.0, 0.0, 0.0), normal)
```

```json
{
  "arguments": [
    "Vector3d(1.0, 0.0, 0.0)",
    "normal"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-37ed5ad4f17ac24b9649867b"></a>

## TEST\_F

**macro\_use** · `s-37ed5ad4f17ac24b9649867b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L252">Original source, line 252</a>

Enclosing declaration: [CubeCollisionTest.TopCenter](TestBoxShape.cpp.md#s-bd3919ab97e29c83141c54cf)

```cpp
TEST_F(CubeCollisionTest, TopCenter)
```

```json
{
  "arguments": [
    "CubeCollisionTest",
    "TopCenter"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bd3919ab97e29c83141c54cf"></a>

## CubeCollisionTest.TopCenter

**test** · `s-bd3919ab97e29c83141c54cf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L252">Original source, line 252</a>

```cpp
TEST_F(CubeCollisionTest, TopCenter)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-f4150c4e101b928370757704"></a>

## sphere\_position

**local** · `s-f4150c4e101b928370757704`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L254">Original source, line 254</a>

Enclosing declaration: [CubeCollisionTest.TopCenter](TestBoxShape.cpp.md#s-bd3919ab97e29c83141c54cf)

```cpp
Vector3d sphere_position(5.0, 16.0, 5.0);
```

```json
{
  "initializer": "(5.0, 16.0, 5.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-a3f115f5073ee82f7428ac0f"></a>

## sphere\_velocity

**local** · `s-a3f115f5073ee82f7428ac0f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L255">Original source, line 255</a>

Enclosing declaration: [CubeCollisionTest.TopCenter](TestBoxShape.cpp.md#s-bd3919ab97e29c83141c54cf)

```cpp
Vector3d sphere_velocity(0.0, -10.0, 0.0);
```

```json
{
  "initializer": "(0.0, -10.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-3ddfda44d4d63bbf61084435"></a>

## sphere\_radius

**local** · `s-3ddfda44d4d63bbf61084435`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L256">Original source, line 256</a>

Enclosing declaration: [CubeCollisionTest.TopCenter](TestBoxShape.cpp.md#s-bd3919ab97e29c83141c54cf)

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

<a id="s-b0c35390488af0bd61d83061"></a>

## collision\_point

**local** · `s-b0c35390488af0bd61d83061`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L258">Original source, line 258</a>

Enclosing declaration: [CubeCollisionTest.TopCenter](TestBoxShape.cpp.md#s-bd3919ab97e29c83141c54cf)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-47163f57ba07f6f578c32fb5"></a>

## collision\_time

**local** · `s-47163f57ba07f6f578c32fb5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L259">Original source, line 259</a>

Enclosing declaration: [CubeCollisionTest.TopCenter](TestBoxShape.cpp.md#s-bd3919ab97e29c83141c54cf)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-63d2394df4145f7ecf24cbda"></a>

## normal

**local** · `s-63d2394df4145f7ecf24cbda`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L260">Original source, line 260</a>

Enclosing declaration: [CubeCollisionTest.TopCenter](TestBoxShape.cpp.md#s-bd3919ab97e29c83141c54cf)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-041810ec3b7e4ec363da9bdd"></a>

## collision\_exists

**local** · `s-041810ec3b7e4ec363da9bdd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L261">Original source, line 261</a>

Enclosing declaration: [CubeCollisionTest.TopCenter](TestBoxShape.cpp.md#s-bd3919ab97e29c83141c54cf)

```cpp
bool collision_exists = box.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal);
```

```json
{
  "initializer": "box.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-eaec265df48d62d313662f34"></a>

## ASSERT\_TRUE

**macro\_use** · `s-eaec265df48d62d313662f34`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L263">Original source, line 263</a>

Enclosing declaration: [CubeCollisionTest.TopCenter](TestBoxShape.cpp.md#s-bd3919ab97e29c83141c54cf)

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

<a id="s-75552e0b2eeb68abcb9dcab1"></a>

## ASSERT\_EQ

**macro\_use** · `s-75552e0b2eeb68abcb9dcab1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L264">Original source, line 264</a>

Enclosing declaration: [CubeCollisionTest.TopCenter](TestBoxShape.cpp.md#s-bd3919ab97e29c83141c54cf)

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

<a id="s-6fe72ee2baaa23e0af0190fa"></a>

## ASSERT\_EQ

**macro\_use** · `s-6fe72ee2baaa23e0af0190fa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L265">Original source, line 265</a>

Enclosing declaration: [CubeCollisionTest.TopCenter](TestBoxShape.cpp.md#s-bd3919ab97e29c83141c54cf)

```cpp
ASSERT_EQ(Vector3d(5.0, 10.0, 5.0), collision_point)
```

```json
{
  "arguments": [
    "Vector3d(5.0, 10.0, 5.0)",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-0b52e2c17c04b37e7b006ae6"></a>

## ASSERT\_EQ

**macro\_use** · `s-0b52e2c17c04b37e7b006ae6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L266">Original source, line 266</a>

Enclosing declaration: [CubeCollisionTest.TopCenter](TestBoxShape.cpp.md#s-bd3919ab97e29c83141c54cf)

```cpp
ASSERT_EQ(Vector3d(0.0, 1.0, 0.0), normal)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 1.0, 0.0)",
    "normal"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e1201f9f32eb0cdcde0f7b34"></a>

## TEST\_F

**macro\_use** · `s-e1201f9f32eb0cdcde0f7b34`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L269">Original source, line 269</a>

Enclosing declaration: [CubeCollisionTest.BottomCenter](TestBoxShape.cpp.md#s-06c2b7f37d0c912291e97fce)

```cpp
TEST_F(CubeCollisionTest, BottomCenter)
```

```json
{
  "arguments": [
    "CubeCollisionTest",
    "BottomCenter"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-06c2b7f37d0c912291e97fce"></a>

## CubeCollisionTest.BottomCenter

**test** · `s-06c2b7f37d0c912291e97fce`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L269">Original source, line 269</a>

```cpp
TEST_F(CubeCollisionTest, BottomCenter)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-77ceac3db55a355992d161a4"></a>

## sphere\_position

**local** · `s-77ceac3db55a355992d161a4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L271">Original source, line 271</a>

Enclosing declaration: [CubeCollisionTest.BottomCenter](TestBoxShape.cpp.md#s-06c2b7f37d0c912291e97fce)

```cpp
Vector3d sphere_position(5.0, -6.0, 5.0);
```

```json
{
  "initializer": "(5.0, -6.0, 5.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-84ca1dbe897f4b4c241b430d"></a>

## sphere\_velocity

**local** · `s-84ca1dbe897f4b4c241b430d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L272">Original source, line 272</a>

Enclosing declaration: [CubeCollisionTest.BottomCenter](TestBoxShape.cpp.md#s-06c2b7f37d0c912291e97fce)

```cpp
Vector3d sphere_velocity(0.0, 10.0, 0.0);
```

```json
{
  "initializer": "(0.0, 10.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-c7248a91b5aa478ad901d70e"></a>

## sphere\_radius

**local** · `s-c7248a91b5aa478ad901d70e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L273">Original source, line 273</a>

Enclosing declaration: [CubeCollisionTest.BottomCenter](TestBoxShape.cpp.md#s-06c2b7f37d0c912291e97fce)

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

<a id="s-27d8915852f3b9975f4f3c3a"></a>

## collision\_point

**local** · `s-27d8915852f3b9975f4f3c3a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L275">Original source, line 275</a>

Enclosing declaration: [CubeCollisionTest.BottomCenter](TestBoxShape.cpp.md#s-06c2b7f37d0c912291e97fce)

```cpp
Vector3d collision_point;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-d73d6df32c078e4b2d7325f6"></a>

## collision\_time

**local** · `s-d73d6df32c078e4b2d7325f6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L276">Original source, line 276</a>

Enclosing declaration: [CubeCollisionTest.BottomCenter](TestBoxShape.cpp.md#s-06c2b7f37d0c912291e97fce)

```cpp
double collision_time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-b1f6f0db7150796c234968f9"></a>

## normal

**local** · `s-b1f6f0db7150796c234968f9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L277">Original source, line 277</a>

Enclosing declaration: [CubeCollisionTest.BottomCenter](TestBoxShape.cpp.md#s-06c2b7f37d0c912291e97fce)

```cpp
Vector3d normal;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-4c28e4f3df229150cd2f1a77"></a>

## collision\_exists

**local** · `s-4c28e4f3df229150cd2f1a77`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L278">Original source, line 278</a>

Enclosing declaration: [CubeCollisionTest.BottomCenter](TestBoxShape.cpp.md#s-06c2b7f37d0c912291e97fce)

```cpp
bool collision_exists = box.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal);
```

```json
{
  "initializer": "box.CollideWithSphere(sphere_position, sphere_radius, sphere_velocity, collision_point, collision_time, normal)",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-c4e3320daa36760a92dc38e7"></a>

## ASSERT\_TRUE

**macro\_use** · `s-c4e3320daa36760a92dc38e7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L280">Original source, line 280</a>

Enclosing declaration: [CubeCollisionTest.BottomCenter](TestBoxShape.cpp.md#s-06c2b7f37d0c912291e97fce)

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

<a id="s-b727baa24e4ccc60b885dbb0"></a>

## ASSERT\_EQ

**macro\_use** · `s-b727baa24e4ccc60b885dbb0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L281">Original source, line 281</a>

Enclosing declaration: [CubeCollisionTest.BottomCenter](TestBoxShape.cpp.md#s-06c2b7f37d0c912291e97fce)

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

<a id="s-dd8bcc433a98ac1ad93bfd4c"></a>

## ASSERT\_EQ

**macro\_use** · `s-dd8bcc433a98ac1ad93bfd4c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L282">Original source, line 282</a>

Enclosing declaration: [CubeCollisionTest.BottomCenter](TestBoxShape.cpp.md#s-06c2b7f37d0c912291e97fce)

```cpp
ASSERT_EQ(Vector3d(5.0, 0.0, 5.0), collision_point)
```

```json
{
  "arguments": [
    "Vector3d(5.0, 0.0, 5.0)",
    "collision_point"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-748cf114b62de3b6584d4168"></a>

## ASSERT\_EQ

**macro\_use** · `s-748cf114b62de3b6584d4168`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L283">Original source, line 283</a>

Enclosing declaration: [CubeCollisionTest.BottomCenter](TestBoxShape.cpp.md#s-06c2b7f37d0c912291e97fce)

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

<a id="s-cd512965a1c6605fb71287c3"></a>

## GetClosestPointOnBoxTest

**class** · `s-cd512965a1c6605fb71287c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L286">Original source, line 286</a>

```cpp
class GetClosestPointOnBoxTest : public ::testing::Test
```

```json
{
  "bases": [
    ": public ::testing::Test"
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-14506bc8114a38f86dd670c3"></a>

## box

**field** · `s-14506bc8114a38f86dd670c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L289">Original source, line 289</a>

Enclosing declaration: [GetClosestPointOnBoxTest](TestBoxShape.cpp.md#s-cd512965a1c6605fb71287c3)

```cpp
BoxShape box;
```

```json
{
  "access": "protected",
  "role": "declaration",
  "type": "BoxShape"
}
```

<a id="s-28a318c21014b724a9e1620b"></a>

## SetUp

**method** · `s-28a318c21014b724a9e1620b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L290">Original source, line 290</a>

Enclosing declaration: [GetClosestPointOnBoxTest](TestBoxShape.cpp.md#s-cd512965a1c6605fb71287c3)

```cpp
virtual void SetUp()
```

```json
{
  "access": "protected",
  "qualifiers": [
    "virtual"
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-1660fe0316abf818a2690ff6"></a>

## corner

**local** · `s-1660fe0316abf818a2690ff6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L292">Original source, line 292</a>

Enclosing declaration: [GetClosestPointOnBoxTest::SetUp](TestBoxShape.cpp.md#s-28a318c21014b724a9e1620b)

```cpp
Vector3d corner(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-61d5adc9e313ee3f28fddb9c"></a>

## local\_x

**local** · `s-61d5adc9e313ee3f28fddb9c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L293">Original source, line 293</a>

Enclosing declaration: [GetClosestPointOnBoxTest::SetUp](TestBoxShape.cpp.md#s-28a318c21014b724a9e1620b)

```cpp
Vector3d local_x(10.0, 0.0, 0.0);
```

```json
{
  "initializer": "(10.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-2d09844f7483fb3fd5199837"></a>

## local\_y

**local** · `s-2d09844f7483fb3fd5199837`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L294">Original source, line 294</a>

Enclosing declaration: [GetClosestPointOnBoxTest::SetUp](TestBoxShape.cpp.md#s-28a318c21014b724a9e1620b)

```cpp
Vector3d local_y(0.0, 10.0, 0.0);
```

```json
{
  "initializer": "(0.0, 10.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-b95888603e547b45acdef37d"></a>

## local\_z

**local** · `s-b95888603e547b45acdef37d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L295">Original source, line 295</a>

Enclosing declaration: [GetClosestPointOnBoxTest::SetUp](TestBoxShape.cpp.md#s-28a318c21014b724a9e1620b)

```cpp
Vector3d local_z(0.0, 0.0, 10.0);
```

```json
{
  "initializer": "(0.0, 0.0, 10.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-ca5d416da0f3b64ff0f53b2b"></a>

## TEST\_F

**macro\_use** · `s-ca5d416da0f3b64ff0f53b2b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L300">Original source, line 300</a>

Enclosing declaration: [GetClosestPointOnBoxTest.CenterOfBox](TestBoxShape.cpp.md#s-4ba5e970f02b07ac69754255)

```cpp
TEST_F(GetClosestPointOnBoxTest, CenterOfBox)
```

```json
{
  "arguments": [
    "GetClosestPointOnBoxTest",
    "CenterOfBox"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4ba5e970f02b07ac69754255"></a>

## GetClosestPointOnBoxTest.CenterOfBox

**test** · `s-4ba5e970f02b07ac69754255`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L300">Original source, line 300</a>

```cpp
TEST_F(GetClosestPointOnBoxTest, CenterOfBox)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-e159cfe1f840ea4fa05b56e6"></a>

## actual

**local** · `s-e159cfe1f840ea4fa05b56e6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L302">Original source, line 302</a>

Enclosing declaration: [GetClosestPointOnBoxTest.CenterOfBox](TestBoxShape.cpp.md#s-4ba5e970f02b07ac69754255)

```cpp
Vector3d actual = box.GetClosestPointOnBox(Vector3d(5.0, 5.0, 5.0));
```

```json
{
  "initializer": "box.GetClosestPointOnBox(Vector3d(5.0, 5.0, 5.0))",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-b3dfe6b93a06bc9a38543a28"></a>

## ASSERT\_EQ

**macro\_use** · `s-b3dfe6b93a06bc9a38543a28`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L303">Original source, line 303</a>

Enclosing declaration: [GetClosestPointOnBoxTest.CenterOfBox](TestBoxShape.cpp.md#s-4ba5e970f02b07ac69754255)

```cpp
ASSERT_EQ(Vector3d(5.0, 5.0, 5.0), actual)
```

```json
{
  "arguments": [
    "Vector3d(5.0, 5.0, 5.0)",
    "actual"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a365c876679243a787ef4a50"></a>

## TEST\_F

**macro\_use** · `s-a365c876679243a787ef4a50`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L306">Original source, line 306</a>

Enclosing declaration: [GetClosestPointOnBoxTest.TopFrontRightCorner](TestBoxShape.cpp.md#s-6ceb9bc0068eb235e18cf497)

```cpp
TEST_F(GetClosestPointOnBoxTest, TopFrontRightCorner)
```

```json
{
  "arguments": [
    "GetClosestPointOnBoxTest",
    "TopFrontRightCorner"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6ceb9bc0068eb235e18cf497"></a>

## GetClosestPointOnBoxTest.TopFrontRightCorner

**test** · `s-6ceb9bc0068eb235e18cf497`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L306">Original source, line 306</a>

```cpp
TEST_F(GetClosestPointOnBoxTest, TopFrontRightCorner)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-56c777d4da40fc63bfeff522"></a>

## actual

**local** · `s-56c777d4da40fc63bfeff522`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L308">Original source, line 308</a>

Enclosing declaration: [GetClosestPointOnBoxTest.TopFrontRightCorner](TestBoxShape.cpp.md#s-6ceb9bc0068eb235e18cf497)

```cpp
Vector3d actual = box.GetClosestPointOnBox(Vector3d(11.0, 11.0, 11.0));
```

```json
{
  "initializer": "box.GetClosestPointOnBox(Vector3d(11.0, 11.0, 11.0))",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-660b1aedbcc429883e324ad5"></a>

## ASSERT\_EQ

**macro\_use** · `s-660b1aedbcc429883e324ad5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L309">Original source, line 309</a>

Enclosing declaration: [GetClosestPointOnBoxTest.TopFrontRightCorner](TestBoxShape.cpp.md#s-6ceb9bc0068eb235e18cf497)

```cpp
ASSERT_EQ(Vector3d(10.0, 10.0, 10.0), actual)
```

```json
{
  "arguments": [
    "Vector3d(10.0, 10.0, 10.0)",
    "actual"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a575cad7bbe878baf8162179"></a>

## TEST\_F

**macro\_use** · `s-a575cad7bbe878baf8162179`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L312">Original source, line 312</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Left](TestBoxShape.cpp.md#s-25b5ab0be07f8873b2b54fb9)

```cpp
TEST_F(GetClosestPointOnBoxTest, Left)
```

```json
{
  "arguments": [
    "GetClosestPointOnBoxTest",
    "Left"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-25b5ab0be07f8873b2b54fb9"></a>

## GetClosestPointOnBoxTest.Left

**test** · `s-25b5ab0be07f8873b2b54fb9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L312">Original source, line 312</a>

```cpp
TEST_F(GetClosestPointOnBoxTest, Left)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-db0e4485d9f06fcc8454a3e8"></a>

## actual

**local** · `s-db0e4485d9f06fcc8454a3e8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L314">Original source, line 314</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Left](TestBoxShape.cpp.md#s-25b5ab0be07f8873b2b54fb9)

```cpp
Vector3d actual = box.GetClosestPointOnBox(Vector3d(-1.0, 5.0, 5.0));
```

```json
{
  "initializer": "box.GetClosestPointOnBox(Vector3d(-1.0, 5.0, 5.0))",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-2fc8e9ba45f3b9b8bf163647"></a>

## ASSERT\_EQ

**macro\_use** · `s-2fc8e9ba45f3b9b8bf163647`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L315">Original source, line 315</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Left](TestBoxShape.cpp.md#s-25b5ab0be07f8873b2b54fb9)

```cpp
ASSERT_EQ(Vector3d(0.0, 5.0, 5.0), actual)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 5.0, 5.0)",
    "actual"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8684832d4f200a2abf409e42"></a>

## TEST\_F

**macro\_use** · `s-8684832d4f200a2abf409e42`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L318">Original source, line 318</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Right](TestBoxShape.cpp.md#s-98dd11d9541ec01b580d6976)

```cpp
TEST_F(GetClosestPointOnBoxTest, Right)
```

```json
{
  "arguments": [
    "GetClosestPointOnBoxTest",
    "Right"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-98dd11d9541ec01b580d6976"></a>

## GetClosestPointOnBoxTest.Right

**test** · `s-98dd11d9541ec01b580d6976`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L318">Original source, line 318</a>

```cpp
TEST_F(GetClosestPointOnBoxTest, Right)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-623071fe352c4f451f39679b"></a>

## actual

**local** · `s-623071fe352c4f451f39679b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L320">Original source, line 320</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Right](TestBoxShape.cpp.md#s-98dd11d9541ec01b580d6976)

```cpp
Vector3d actual = box.GetClosestPointOnBox(Vector3d(11.0, 5.0, 5.0));
```

```json
{
  "initializer": "box.GetClosestPointOnBox(Vector3d(11.0, 5.0, 5.0))",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-559348ba35955f26d6ae5ea1"></a>

## ASSERT\_EQ

**macro\_use** · `s-559348ba35955f26d6ae5ea1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L321">Original source, line 321</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Right](TestBoxShape.cpp.md#s-98dd11d9541ec01b580d6976)

```cpp
ASSERT_EQ(Vector3d(10.0, 5.0, 5.0), actual)
```

```json
{
  "arguments": [
    "Vector3d(10.0, 5.0, 5.0)",
    "actual"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-de14a0009c3044e097978d14"></a>

## TEST\_F

**macro\_use** · `s-de14a0009c3044e097978d14`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L324">Original source, line 324</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Top](TestBoxShape.cpp.md#s-770fc1829a865dca313aa36c)

```cpp
TEST_F(GetClosestPointOnBoxTest, Top)
```

```json
{
  "arguments": [
    "GetClosestPointOnBoxTest",
    "Top"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-770fc1829a865dca313aa36c"></a>

## GetClosestPointOnBoxTest.Top

**test** · `s-770fc1829a865dca313aa36c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L324">Original source, line 324</a>

```cpp
TEST_F(GetClosestPointOnBoxTest, Top)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-6a7eaf55e51816bd7cca2281"></a>

## actual

**local** · `s-6a7eaf55e51816bd7cca2281`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L326">Original source, line 326</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Top](TestBoxShape.cpp.md#s-770fc1829a865dca313aa36c)

```cpp
Vector3d actual = box.GetClosestPointOnBox(Vector3d(5.0, 11.0, 5.0));
```

```json
{
  "initializer": "box.GetClosestPointOnBox(Vector3d(5.0, 11.0, 5.0))",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-ad913c1b3daf62f733978753"></a>

## ASSERT\_EQ

**macro\_use** · `s-ad913c1b3daf62f733978753`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L327">Original source, line 327</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Top](TestBoxShape.cpp.md#s-770fc1829a865dca313aa36c)

```cpp
ASSERT_EQ(Vector3d(5.0, 10.0, 5.0), actual)
```

```json
{
  "arguments": [
    "Vector3d(5.0, 10.0, 5.0)",
    "actual"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a667701fbc97ce93e774aad6"></a>

## TEST\_F

**macro\_use** · `s-a667701fbc97ce93e774aad6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L330">Original source, line 330</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Bottom](TestBoxShape.cpp.md#s-2b5260fba9461be4d1b2b15d)

```cpp
TEST_F(GetClosestPointOnBoxTest, Bottom)
```

```json
{
  "arguments": [
    "GetClosestPointOnBoxTest",
    "Bottom"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-2b5260fba9461be4d1b2b15d"></a>

## GetClosestPointOnBoxTest.Bottom

**test** · `s-2b5260fba9461be4d1b2b15d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L330">Original source, line 330</a>

```cpp
TEST_F(GetClosestPointOnBoxTest, Bottom)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-cd4ece7546355eb7814d44cb"></a>

## actual

**local** · `s-cd4ece7546355eb7814d44cb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L332">Original source, line 332</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Bottom](TestBoxShape.cpp.md#s-2b5260fba9461be4d1b2b15d)

```cpp
Vector3d actual = box.GetClosestPointOnBox(Vector3d(5.0, -1.0, 5.0));
```

```json
{
  "initializer": "box.GetClosestPointOnBox(Vector3d(5.0, -1.0, 5.0))",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-49ff623347af4ce41f794d0b"></a>

## ASSERT\_EQ

**macro\_use** · `s-49ff623347af4ce41f794d0b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L333">Original source, line 333</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Bottom](TestBoxShape.cpp.md#s-2b5260fba9461be4d1b2b15d)

```cpp
ASSERT_EQ(Vector3d(5.0, 0.0, 5.0), actual)
```

```json
{
  "arguments": [
    "Vector3d(5.0, 0.0, 5.0)",
    "actual"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-38f241b973553b6320bc9bb4"></a>

## TEST\_F

**macro\_use** · `s-38f241b973553b6320bc9bb4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L336">Original source, line 336</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Back](TestBoxShape.cpp.md#s-3662f3b6600fb1c009a6eb16)

```cpp
TEST_F(GetClosestPointOnBoxTest, Back)
```

```json
{
  "arguments": [
    "GetClosestPointOnBoxTest",
    "Back"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3662f3b6600fb1c009a6eb16"></a>

## GetClosestPointOnBoxTest.Back

**test** · `s-3662f3b6600fb1c009a6eb16`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L336">Original source, line 336</a>

```cpp
TEST_F(GetClosestPointOnBoxTest, Back)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-28407f322433d4393228814c"></a>

## actual

**local** · `s-28407f322433d4393228814c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L338">Original source, line 338</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Back](TestBoxShape.cpp.md#s-3662f3b6600fb1c009a6eb16)

```cpp
Vector3d actual = box.GetClosestPointOnBox(Vector3d(5.0, 5.0, -1.0));
```

```json
{
  "initializer": "box.GetClosestPointOnBox(Vector3d(5.0, 5.0, -1.0))",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-71d85c7f8385c1a41b45f5d4"></a>

## ASSERT\_EQ

**macro\_use** · `s-71d85c7f8385c1a41b45f5d4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L339">Original source, line 339</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Back](TestBoxShape.cpp.md#s-3662f3b6600fb1c009a6eb16)

```cpp
ASSERT_EQ(Vector3d(5.0, 5.0, 0.0), actual)
```

```json
{
  "arguments": [
    "Vector3d(5.0, 5.0, 0.0)",
    "actual"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-fe5c6711461469c93d8625ef"></a>

## TEST\_F

**macro\_use** · `s-fe5c6711461469c93d8625ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L342">Original source, line 342</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Front](TestBoxShape.cpp.md#s-285cb242c8db4f3adc3cd297)

```cpp
TEST_F(GetClosestPointOnBoxTest, Front)
```

```json
{
  "arguments": [
    "GetClosestPointOnBoxTest",
    "Front"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-285cb242c8db4f3adc3cd297"></a>

## GetClosestPointOnBoxTest.Front

**test** · `s-285cb242c8db4f3adc3cd297`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L342">Original source, line 342</a>

```cpp
TEST_F(GetClosestPointOnBoxTest, Front)
```

```json
{
  "role": "definition",
  "source_form": "TEST_F"
}
```

<a id="s-0e1a9b02e96f76642bb9bd8d"></a>

## actual

**local** · `s-0e1a9b02e96f76642bb9bd8d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L344">Original source, line 344</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Front](TestBoxShape.cpp.md#s-285cb242c8db4f3adc3cd297)

```cpp
Vector3d actual = box.GetClosestPointOnBox(Vector3d(5.0, 5.0, 11.0));
```

```json
{
  "initializer": "box.GetClosestPointOnBox(Vector3d(5.0, 5.0, 11.0))",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-99a00032c2a08e3b2bc7f353"></a>

## ASSERT\_EQ

**macro\_use** · `s-99a00032c2a08e3b2bc7f353`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestBoxShape.cpp#L345">Original source, line 345</a>

Enclosing declaration: [GetClosestPointOnBoxTest.Front](TestBoxShape.cpp.md#s-285cb242c8db4f3adc3cd297)

```cpp
ASSERT_EQ(Vector3d(5.0, 5.0, 10.0), actual)
```

```json
{
  "arguments": [
    "Vector3d(5.0, 5.0, 10.0)",
    "actual"
  ],
  "resolution": "recognized_source_form"
}
```
