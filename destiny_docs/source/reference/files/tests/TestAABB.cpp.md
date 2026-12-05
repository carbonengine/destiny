# tests/TestAABB.cpp

Source SHA-256: `f7c7b5333819824115fe4016c6a1cc68204bf2dc40ab063f273c8b13865e991e`

[Catalog](../../index.md)

<a id="s-219be757e240474bad67ad96"></a>

## "StdAfx.h"

**include** · `s-219be757e240474bad67ad96`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-b3b3e6f25329f42813f36249"></a>

## TEST

**macro\_use** · `s-b3b3e6f25329f42813f36249`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L5">Original source, line 5</a>

Enclosing declaration: [Constructor.DefaultConstructor](TestAABB.cpp.md#s-f6ce8bb20ca3250dabe2b9bf)

```cpp
TEST(Constructor, DefaultConstructor)
```

```json
{
  "arguments": [
    "Constructor",
    "DefaultConstructor"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-f6ce8bb20ca3250dabe2b9bf"></a>

## Constructor.DefaultConstructor

**test** · `s-f6ce8bb20ca3250dabe2b9bf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L5">Original source, line 5</a>

```cpp
TEST(Constructor, DefaultConstructor)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-ae8424a9db3b44e8afce3feb"></a>

## b

**local** · `s-ae8424a9db3b44e8afce3feb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L7">Original source, line 7</a>

Enclosing declaration: [Constructor.DefaultConstructor](TestAABB.cpp.md#s-f6ce8bb20ca3250dabe2b9bf)

```cpp
AABB b;
```

```json
{
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-308b35e08d693ae361663cc9"></a>

## ASSERT\_EQ

**macro\_use** · `s-308b35e08d693ae361663cc9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L8">Original source, line 8</a>

Enclosing declaration: [Constructor.DefaultConstructor](TestAABB.cpp.md#s-f6ce8bb20ca3250dabe2b9bf)

```cpp
ASSERT_EQ(Vector3d(0.0, 0.0, 0.0), b.mLowCorner)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 0.0, 0.0)",
    "b.mLowCorner"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5de4140d8e0f8b320bddd29c"></a>

## ASSERT\_EQ

**macro\_use** · `s-5de4140d8e0f8b320bddd29c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L9">Original source, line 9</a>

Enclosing declaration: [Constructor.DefaultConstructor](TestAABB.cpp.md#s-f6ce8bb20ca3250dabe2b9bf)

```cpp
ASSERT_EQ(Vector3d(0.0, 0.0, 0.0), b.mHighCorner)
```

```json
{
  "arguments": [
    "Vector3d(0.0, 0.0, 0.0)",
    "b.mHighCorner"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-90193d4c915100c4d6985be9"></a>

## TEST

**macro\_use** · `s-90193d4c915100c4d6985be9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L12">Original source, line 12</a>

Enclosing declaration: [Constructor.ConstructorWithParameters](TestAABB.cpp.md#s-df2e82c21b946bc4b86e1a02)

```cpp
TEST(Constructor, ConstructorWithParameters)
```

```json
{
  "arguments": [
    "Constructor",
    "ConstructorWithParameters"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-df2e82c21b946bc4b86e1a02"></a>

## Constructor.ConstructorWithParameters

**test** · `s-df2e82c21b946bc4b86e1a02`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L12">Original source, line 12</a>

```cpp
TEST(Constructor, ConstructorWithParameters)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-39108bdf60f93cb27bc704c1"></a>

## b

**local** · `s-39108bdf60f93cb27bc704c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L14">Original source, line 14</a>

Enclosing declaration: [Constructor.ConstructorWithParameters](TestAABB.cpp.md#s-df2e82c21b946bc4b86e1a02)

```cpp
AABB b(Vector3d(1.0, 2.0, 3.0), Vector3d(4.0, 5.0, 6.0));
```

```json
{
  "initializer": "(Vector3d(1.0, 2.0, 3.0), Vector3d(4.0, 5.0, 6.0))",
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-f25a27f6026f45427497a255"></a>

## ASSERT\_EQ

**macro\_use** · `s-f25a27f6026f45427497a255`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L15">Original source, line 15</a>

Enclosing declaration: [Constructor.ConstructorWithParameters](TestAABB.cpp.md#s-df2e82c21b946bc4b86e1a02)

```cpp
ASSERT_EQ(Vector3d(1.0, 2.0, 3.0), b.mLowCorner)
```

```json
{
  "arguments": [
    "Vector3d(1.0, 2.0, 3.0)",
    "b.mLowCorner"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-edfc88fb1e3f8762307c3824"></a>

## ASSERT\_EQ

**macro\_use** · `s-edfc88fb1e3f8762307c3824`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L16">Original source, line 16</a>

Enclosing declaration: [Constructor.ConstructorWithParameters](TestAABB.cpp.md#s-df2e82c21b946bc4b86e1a02)

```cpp
ASSERT_EQ(Vector3d(4.0, 5.0, 6.0), b.mHighCorner)
```

```json
{
  "arguments": [
    "Vector3d(4.0, 5.0, 6.0)",
    "b.mHighCorner"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5c230f4175f45ed8db369253"></a>

## TEST

**macro\_use** · `s-5c230f4175f45ed8db369253`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L19">Original source, line 19</a>

Enclosing declaration: [Update.High](TestAABB.cpp.md#s-3781f6060506e93bfeb92564)

```cpp
TEST(Update, High)
```

```json
{
  "arguments": [
    "Update",
    "High"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3781f6060506e93bfeb92564"></a>

## Update.High

**test** · `s-3781f6060506e93bfeb92564`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L19">Original source, line 19</a>

```cpp
TEST(Update, High)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-40ce1190fb1b6dca96fd1be0"></a>

## b

**local** · `s-40ce1190fb1b6dca96fd1be0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L21">Original source, line 21</a>

Enclosing declaration: [Update.High](TestAABB.cpp.md#s-3781f6060506e93bfeb92564)

```cpp
AABB b;
```

```json
{
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-ec5edb91cd1de660f6b9a185"></a>

## ASSERT\_EQ

**macro\_use** · `s-ec5edb91cd1de660f6b9a185`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L23">Original source, line 23</a>

Enclosing declaration: [Update.High](TestAABB.cpp.md#s-3781f6060506e93bfeb92564)

```cpp
ASSERT_EQ(Vector3d(1.0, 2.0, 3.0), b.mHighCorner)
```

```json
{
  "arguments": [
    "Vector3d(1.0, 2.0, 3.0)",
    "b.mHighCorner"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-14520383736e99086f94de49"></a>

## TEST

**macro\_use** · `s-14520383736e99086f94de49`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L26">Original source, line 26</a>

Enclosing declaration: [Update.Low](TestAABB.cpp.md#s-e807ad20724d4f753a3ff352)

```cpp
TEST(Update, Low)
```

```json
{
  "arguments": [
    "Update",
    "Low"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e807ad20724d4f753a3ff352"></a>

## Update.Low

**test** · `s-e807ad20724d4f753a3ff352`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L26">Original source, line 26</a>

```cpp
TEST(Update, Low)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-f36fba2aad58c598a32a173b"></a>

## b

**local** · `s-f36fba2aad58c598a32a173b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L28">Original source, line 28</a>

Enclosing declaration: [Update.Low](TestAABB.cpp.md#s-e807ad20724d4f753a3ff352)

```cpp
AABB b;
```

```json
{
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-186ca5b7f4647b8e8f99b65e"></a>

## ASSERT\_EQ

**macro\_use** · `s-186ca5b7f4647b8e8f99b65e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L30">Original source, line 30</a>

Enclosing declaration: [Update.Low](TestAABB.cpp.md#s-e807ad20724d4f753a3ff352)

```cpp
ASSERT_EQ(Vector3d(-1.0, -2.0, -3.0), b.mLowCorner)
```

```json
{
  "arguments": [
    "Vector3d(-1.0, -2.0, -3.0)",
    "b.mLowCorner"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-928b4f7349513b22842b67a8"></a>

## TEST

**macro\_use** · `s-928b4f7349513b22842b67a8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L33">Original source, line 33</a>

Enclosing declaration: [Update.HighIgnore](TestAABB.cpp.md#s-42f7d140cde1520c03d4e83e)

```cpp
TEST(Update, HighIgnore)
```

```json
{
  "arguments": [
    "Update",
    "HighIgnore"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-42f7d140cde1520c03d4e83e"></a>

## Update.HighIgnore

**test** · `s-42f7d140cde1520c03d4e83e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L33">Original source, line 33</a>

```cpp
TEST(Update, HighIgnore)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-7780afe14d7af1cffdf98445"></a>

## b

**local** · `s-7780afe14d7af1cffdf98445`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L35">Original source, line 35</a>

Enclosing declaration: [Update.HighIgnore](TestAABB.cpp.md#s-42f7d140cde1520c03d4e83e)

```cpp
AABB b(Vector3d(0.0, 0.0, 0.0), Vector3d(5.0, 5.0, 5.0));
```

```json
{
  "initializer": "(Vector3d(0.0, 0.0, 0.0), Vector3d(5.0, 5.0, 5.0))",
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-6263395b0951d54d366e2edc"></a>

## ASSERT\_EQ

**macro\_use** · `s-6263395b0951d54d366e2edc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L37">Original source, line 37</a>

Enclosing declaration: [Update.HighIgnore](TestAABB.cpp.md#s-42f7d140cde1520c03d4e83e)

```cpp
ASSERT_EQ(Vector3d(5.0, 5.0, 5.0), b.mHighCorner)
```

```json
{
  "arguments": [
    "Vector3d(5.0, 5.0, 5.0)",
    "b.mHighCorner"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3060fea69534504e3730f546"></a>

## TEST

**macro\_use** · `s-3060fea69534504e3730f546`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L40">Original source, line 40</a>

Enclosing declaration: [Update.LowIgnore](TestAABB.cpp.md#s-8d428542cf7d42d99b86e681)

```cpp
TEST(Update, LowIgnore)
```

```json
{
  "arguments": [
    "Update",
    "LowIgnore"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8d428542cf7d42d99b86e681"></a>

## Update.LowIgnore

**test** · `s-8d428542cf7d42d99b86e681`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L40">Original source, line 40</a>

```cpp
TEST(Update, LowIgnore)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-27f4e61b88d73f35fabeea22"></a>

## b

**local** · `s-27f4e61b88d73f35fabeea22`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L42">Original source, line 42</a>

Enclosing declaration: [Update.LowIgnore](TestAABB.cpp.md#s-8d428542cf7d42d99b86e681)

```cpp
AABB b(Vector3d(-5.0, -5.0, -5.0), Vector3d(0.0, 0.0, 0.0));
```

```json
{
  "initializer": "(Vector3d(-5.0, -5.0, -5.0), Vector3d(0.0, 0.0, 0.0))",
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-16653a1f3166bef5ac46ddad"></a>

## ASSERT\_EQ

**macro\_use** · `s-16653a1f3166bef5ac46ddad`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L44">Original source, line 44</a>

Enclosing declaration: [Update.LowIgnore](TestAABB.cpp.md#s-8d428542cf7d42d99b86e681)

```cpp
ASSERT_EQ(Vector3d(-5.0, -5.0, -5.0), b.mLowCorner)
```

```json
{
  "arguments": [
    "Vector3d(-5.0, -5.0, -5.0)",
    "b.mLowCorner"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-c60619e24bb3e48be3a3ca19"></a>

## TEST

**macro\_use** · `s-c60619e24bb3e48be3a3ca19`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L47">Original source, line 47</a>

Enclosing declaration: [CanExcludeCollision.ExcludeReturnsFalseWhenRadiusIntersects](TestAABB.cpp.md#s-69638046f80266e7628c545f)

```cpp
TEST(CanExcludeCollision, ExcludeReturnsFalseWhenRadiusIntersects)
```

```json
{
  "arguments": [
    "CanExcludeCollision",
    "ExcludeReturnsFalseWhenRadiusIntersects"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-69638046f80266e7628c545f"></a>

## CanExcludeCollision.ExcludeReturnsFalseWhenRadiusIntersects

**test** · `s-69638046f80266e7628c545f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L47">Original source, line 47</a>

```cpp
TEST(CanExcludeCollision, ExcludeReturnsFalseWhenRadiusIntersects)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-d9e2f8146c89af2019f2c18d"></a>

## aabb

**local** · `s-d9e2f8146c89af2019f2c18d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L49">Original source, line 49</a>

Enclosing declaration: [CanExcludeCollision.ExcludeReturnsFalseWhenRadiusIntersects](TestAABB.cpp.md#s-69638046f80266e7628c545f)

```cpp
AABB aabb(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0));
```

```json
{
  "initializer": "(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0))",
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-5692be08c63573f3a2ef4c88"></a>

## p0

**local** · `s-5692be08c63573f3a2ef4c88`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L50">Original source, line 50</a>

Enclosing declaration: [CanExcludeCollision.ExcludeReturnsFalseWhenRadiusIntersects](TestAABB.cpp.md#s-69638046f80266e7628c545f)

```cpp
Vector3d p0(-1.0, -1.0, 0.0);
```

```json
{
  "initializer": "(-1.0, -1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-3da79d72d2d7eaf4b23758a4"></a>

## p1

**local** · `s-3da79d72d2d7eaf4b23758a4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L51">Original source, line 51</a>

Enclosing declaration: [CanExcludeCollision.ExcludeReturnsFalseWhenRadiusIntersects](TestAABB.cpp.md#s-69638046f80266e7628c545f)

```cpp
Vector3d p1(-1.0, 1.0, 0.0);
```

```json
{
  "initializer": "(-1.0, 1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-66a8a5ebc775ddb2da33fbc0"></a>

## radius

**local** · `s-66a8a5ebc775ddb2da33fbc0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L52">Original source, line 52</a>

Enclosing declaration: [CanExcludeCollision.ExcludeReturnsFalseWhenRadiusIntersects](TestAABB.cpp.md#s-69638046f80266e7628c545f)

```cpp
double radius = 1.0;
```

```json
{
  "initializer": "1.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-0ff08b6da4aa9493904c2465"></a>

## ASSERT\_FALSE

**macro\_use** · `s-0ff08b6da4aa9493904c2465`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L53">Original source, line 53</a>

Enclosing declaration: [CanExcludeCollision.ExcludeReturnsFalseWhenRadiusIntersects](TestAABB.cpp.md#s-69638046f80266e7628c545f)

```cpp
ASSERT_FALSE(aabb.CanExcludeCollision(p0, p1, radius))
```

```json
{
  "arguments": [
    "aabb.CanExcludeCollision(p0, p1, radius)"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a6088b93b48dafc75d1b7bef"></a>

## TEST

**macro\_use** · `s-a6088b93b48dafc75d1b7bef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L56">Original source, line 56</a>

Enclosing declaration: [CanExcludeCollision.ExcludeLeft](TestAABB.cpp.md#s-d007e8d0adc9a8997b095703)

```cpp
TEST(CanExcludeCollision, ExcludeLeft)
```

```json
{
  "arguments": [
    "CanExcludeCollision",
    "ExcludeLeft"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-d007e8d0adc9a8997b095703"></a>

## CanExcludeCollision.ExcludeLeft

**test** · `s-d007e8d0adc9a8997b095703`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L56">Original source, line 56</a>

```cpp
TEST(CanExcludeCollision, ExcludeLeft)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-84f4600481d416f59aca4d2f"></a>

## aabb

**local** · `s-84f4600481d416f59aca4d2f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L58">Original source, line 58</a>

Enclosing declaration: [CanExcludeCollision.ExcludeLeft](TestAABB.cpp.md#s-d007e8d0adc9a8997b095703)

```cpp
AABB aabb(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0));
```

```json
{
  "initializer": "(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0))",
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-c69de015e3f8860d5a7d4733"></a>

## p0

**local** · `s-c69de015e3f8860d5a7d4733`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L59">Original source, line 59</a>

Enclosing declaration: [CanExcludeCollision.ExcludeLeft](TestAABB.cpp.md#s-d007e8d0adc9a8997b095703)

```cpp
Vector3d p0(-1.0, -1.0, 0.0);
```

```json
{
  "initializer": "(-1.0, -1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-c12b0b3b48585afa708fa4f4"></a>

## p1

**local** · `s-c12b0b3b48585afa708fa4f4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L60">Original source, line 60</a>

Enclosing declaration: [CanExcludeCollision.ExcludeLeft](TestAABB.cpp.md#s-d007e8d0adc9a8997b095703)

```cpp
Vector3d p1(-1.0, 1.0, 0.0);
```

```json
{
  "initializer": "(-1.0, 1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-1bbd176ec8589fc88885b65c"></a>

## radius

**local** · `s-1bbd176ec8589fc88885b65c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L61">Original source, line 61</a>

Enclosing declaration: [CanExcludeCollision.ExcludeLeft](TestAABB.cpp.md#s-d007e8d0adc9a8997b095703)

```cpp
double radius = 0.5;
```

```json
{
  "initializer": "0.5",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4da202dd5efb832e4d35a37b"></a>

## ASSERT\_TRUE

**macro\_use** · `s-4da202dd5efb832e4d35a37b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L62">Original source, line 62</a>

Enclosing declaration: [CanExcludeCollision.ExcludeLeft](TestAABB.cpp.md#s-d007e8d0adc9a8997b095703)

```cpp
ASSERT_TRUE(aabb.CanExcludeCollision(p0, p1, radius))
```

```json
{
  "arguments": [
    "aabb.CanExcludeCollision(p0, p1, radius)"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-1aed213e951b9b58d8f41f75"></a>

## TEST

**macro\_use** · `s-1aed213e951b9b58d8f41f75`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L65">Original source, line 65</a>

Enclosing declaration: [CanExcludeCollision.ExcludeRight](TestAABB.cpp.md#s-471270761d9c4436e41fba7b)

```cpp
TEST(CanExcludeCollision, ExcludeRight)
```

```json
{
  "arguments": [
    "CanExcludeCollision",
    "ExcludeRight"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-471270761d9c4436e41fba7b"></a>

## CanExcludeCollision.ExcludeRight

**test** · `s-471270761d9c4436e41fba7b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L65">Original source, line 65</a>

```cpp
TEST(CanExcludeCollision, ExcludeRight)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-755ad3b8c4f6241fe61230f6"></a>

## aabb

**local** · `s-755ad3b8c4f6241fe61230f6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L67">Original source, line 67</a>

Enclosing declaration: [CanExcludeCollision.ExcludeRight](TestAABB.cpp.md#s-471270761d9c4436e41fba7b)

```cpp
AABB aabb(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0));
```

```json
{
  "initializer": "(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0))",
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-4b59fa1cc2bbaca259e8a6ab"></a>

## p0

**local** · `s-4b59fa1cc2bbaca259e8a6ab`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L68">Original source, line 68</a>

Enclosing declaration: [CanExcludeCollision.ExcludeRight](TestAABB.cpp.md#s-471270761d9c4436e41fba7b)

```cpp
Vector3d p0(2.0, -1.0, 0.0);
```

```json
{
  "initializer": "(2.0, -1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-efe0d0fac64becd9157eeb90"></a>

## p1

**local** · `s-efe0d0fac64becd9157eeb90`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L69">Original source, line 69</a>

Enclosing declaration: [CanExcludeCollision.ExcludeRight](TestAABB.cpp.md#s-471270761d9c4436e41fba7b)

```cpp
Vector3d p1(2.0, 1.0, 0.0);
```

```json
{
  "initializer": "(2.0, 1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-0030424c69333a46764a0c6d"></a>

## radius

**local** · `s-0030424c69333a46764a0c6d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L70">Original source, line 70</a>

Enclosing declaration: [CanExcludeCollision.ExcludeRight](TestAABB.cpp.md#s-471270761d9c4436e41fba7b)

```cpp
double radius = 0.5;
```

```json
{
  "initializer": "0.5",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-1de83c52838606a3fd76cfc6"></a>

## ASSERT\_TRUE

**macro\_use** · `s-1de83c52838606a3fd76cfc6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L71">Original source, line 71</a>

Enclosing declaration: [CanExcludeCollision.ExcludeRight](TestAABB.cpp.md#s-471270761d9c4436e41fba7b)

```cpp
ASSERT_TRUE(aabb.CanExcludeCollision(p0, p1, radius))
```

```json
{
  "arguments": [
    "aabb.CanExcludeCollision(p0, p1, radius)"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8b55cb427c5f43ccca5d7cd8"></a>

## TEST

**macro\_use** · `s-8b55cb427c5f43ccca5d7cd8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L74">Original source, line 74</a>

Enclosing declaration: [CanExcludeCollision.ExcludeTop](TestAABB.cpp.md#s-261448c2c57186c9f9f93b52)

```cpp
TEST(CanExcludeCollision, ExcludeTop)
```

```json
{
  "arguments": [
    "CanExcludeCollision",
    "ExcludeTop"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-261448c2c57186c9f9f93b52"></a>

## CanExcludeCollision.ExcludeTop

**test** · `s-261448c2c57186c9f9f93b52`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L74">Original source, line 74</a>

```cpp
TEST(CanExcludeCollision, ExcludeTop)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-a0e8dd89ab5b17986aa578a7"></a>

## aabb

**local** · `s-a0e8dd89ab5b17986aa578a7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L76">Original source, line 76</a>

Enclosing declaration: [CanExcludeCollision.ExcludeTop](TestAABB.cpp.md#s-261448c2c57186c9f9f93b52)

```cpp
AABB aabb(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0));
```

```json
{
  "initializer": "(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0))",
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-e723d0c85dc979e2a5629f34"></a>

## p0

**local** · `s-e723d0c85dc979e2a5629f34`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L77">Original source, line 77</a>

Enclosing declaration: [CanExcludeCollision.ExcludeTop](TestAABB.cpp.md#s-261448c2c57186c9f9f93b52)

```cpp
Vector3d p0(-1.0, 2.0, 0.0);
```

```json
{
  "initializer": "(-1.0, 2.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-4b17a7e293f58249a3e240ff"></a>

## p1

**local** · `s-4b17a7e293f58249a3e240ff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L78">Original source, line 78</a>

Enclosing declaration: [CanExcludeCollision.ExcludeTop](TestAABB.cpp.md#s-261448c2c57186c9f9f93b52)

```cpp
Vector3d p1(1.0, 2.0, 0.0);
```

```json
{
  "initializer": "(1.0, 2.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-733c23af70ab09c4bce9f730"></a>

## radius

**local** · `s-733c23af70ab09c4bce9f730`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L79">Original source, line 79</a>

Enclosing declaration: [CanExcludeCollision.ExcludeTop](TestAABB.cpp.md#s-261448c2c57186c9f9f93b52)

```cpp
double radius = 0.5;
```

```json
{
  "initializer": "0.5",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-5c1bbdb2e163c85ac8db17a5"></a>

## ASSERT\_TRUE

**macro\_use** · `s-5c1bbdb2e163c85ac8db17a5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L80">Original source, line 80</a>

Enclosing declaration: [CanExcludeCollision.ExcludeTop](TestAABB.cpp.md#s-261448c2c57186c9f9f93b52)

```cpp
ASSERT_TRUE(aabb.CanExcludeCollision(p0, p1, radius))
```

```json
{
  "arguments": [
    "aabb.CanExcludeCollision(p0, p1, radius)"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-dc54f2d8edf009e1ca0b1448"></a>

## TEST

**macro\_use** · `s-dc54f2d8edf009e1ca0b1448`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L83">Original source, line 83</a>

Enclosing declaration: [CanExcludeCollision.ExcludeBottom](TestAABB.cpp.md#s-0e22524bd9ee2d694541fc3a)

```cpp
TEST(CanExcludeCollision, ExcludeBottom)
```

```json
{
  "arguments": [
    "CanExcludeCollision",
    "ExcludeBottom"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-0e22524bd9ee2d694541fc3a"></a>

## CanExcludeCollision.ExcludeBottom

**test** · `s-0e22524bd9ee2d694541fc3a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L83">Original source, line 83</a>

```cpp
TEST(CanExcludeCollision, ExcludeBottom)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-8ab07d8473c559ad6d7475dd"></a>

## aabb

**local** · `s-8ab07d8473c559ad6d7475dd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L85">Original source, line 85</a>

Enclosing declaration: [CanExcludeCollision.ExcludeBottom](TestAABB.cpp.md#s-0e22524bd9ee2d694541fc3a)

```cpp
AABB aabb(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0));
```

```json
{
  "initializer": "(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0))",
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-39142a823606f19358f7521e"></a>

## p0

**local** · `s-39142a823606f19358f7521e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L86">Original source, line 86</a>

Enclosing declaration: [CanExcludeCollision.ExcludeBottom](TestAABB.cpp.md#s-0e22524bd9ee2d694541fc3a)

```cpp
Vector3d p0(-1.0, -1.0, 0.0);
```

```json
{
  "initializer": "(-1.0, -1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-bc1f080a1e248a06a4dbb498"></a>

## p1

**local** · `s-bc1f080a1e248a06a4dbb498`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L87">Original source, line 87</a>

Enclosing declaration: [CanExcludeCollision.ExcludeBottom](TestAABB.cpp.md#s-0e22524bd9ee2d694541fc3a)

```cpp
Vector3d p1(1.0, -1.0, 0.0);
```

```json
{
  "initializer": "(1.0, -1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-8149202e2f762bde8a855157"></a>

## radius

**local** · `s-8149202e2f762bde8a855157`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L88">Original source, line 88</a>

Enclosing declaration: [CanExcludeCollision.ExcludeBottom](TestAABB.cpp.md#s-0e22524bd9ee2d694541fc3a)

```cpp
double radius = 0.5;
```

```json
{
  "initializer": "0.5",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-316310e709c591cdc7037346"></a>

## ASSERT\_TRUE

**macro\_use** · `s-316310e709c591cdc7037346`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L89">Original source, line 89</a>

Enclosing declaration: [CanExcludeCollision.ExcludeBottom](TestAABB.cpp.md#s-0e22524bd9ee2d694541fc3a)

```cpp
ASSERT_TRUE(aabb.CanExcludeCollision(p0, p1, radius))
```

```json
{
  "arguments": [
    "aabb.CanExcludeCollision(p0, p1, radius)"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b71d4e16700303af6abeb332"></a>

## TEST

**macro\_use** · `s-b71d4e16700303af6abeb332`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L92">Original source, line 92</a>

Enclosing declaration: [CanExcludeCollision.ExcludeFront](TestAABB.cpp.md#s-dab9f895ff3fadfa6167d05a)

```cpp
TEST(CanExcludeCollision, ExcludeFront)
```

```json
{
  "arguments": [
    "CanExcludeCollision",
    "ExcludeFront"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-dab9f895ff3fadfa6167d05a"></a>

## CanExcludeCollision.ExcludeFront

**test** · `s-dab9f895ff3fadfa6167d05a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L92">Original source, line 92</a>

```cpp
TEST(CanExcludeCollision, ExcludeFront)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-fa01b74906a26da692107972"></a>

## aabb

**local** · `s-fa01b74906a26da692107972`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L94">Original source, line 94</a>

Enclosing declaration: [CanExcludeCollision.ExcludeFront](TestAABB.cpp.md#s-dab9f895ff3fadfa6167d05a)

```cpp
AABB aabb(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0));
```

```json
{
  "initializer": "(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0))",
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-b199fe216b66a1b5e0676341"></a>

## p0

**local** · `s-b199fe216b66a1b5e0676341`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L95">Original source, line 95</a>

Enclosing declaration: [CanExcludeCollision.ExcludeFront](TestAABB.cpp.md#s-dab9f895ff3fadfa6167d05a)

```cpp
Vector3d p0(-1.0, 0.0, 2.0);
```

```json
{
  "initializer": "(-1.0, 0.0, 2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-248ea54b7ce1553dc85bff32"></a>

## p1

**local** · `s-248ea54b7ce1553dc85bff32`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L96">Original source, line 96</a>

Enclosing declaration: [CanExcludeCollision.ExcludeFront](TestAABB.cpp.md#s-dab9f895ff3fadfa6167d05a)

```cpp
Vector3d p1(1.0, 0.0, 2.0);
```

```json
{
  "initializer": "(1.0, 0.0, 2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-198eb430847872d4a1684ed3"></a>

## radius

**local** · `s-198eb430847872d4a1684ed3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L97">Original source, line 97</a>

Enclosing declaration: [CanExcludeCollision.ExcludeFront](TestAABB.cpp.md#s-dab9f895ff3fadfa6167d05a)

```cpp
double radius = 0.5;
```

```json
{
  "initializer": "0.5",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-a9b1ea1acb4bac40cdadae71"></a>

## ASSERT\_TRUE

**macro\_use** · `s-a9b1ea1acb4bac40cdadae71`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L98">Original source, line 98</a>

Enclosing declaration: [CanExcludeCollision.ExcludeFront](TestAABB.cpp.md#s-dab9f895ff3fadfa6167d05a)

```cpp
ASSERT_TRUE(aabb.CanExcludeCollision(p0, p1, radius))
```

```json
{
  "arguments": [
    "aabb.CanExcludeCollision(p0, p1, radius)"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-43eade95a392c40667140868"></a>

## TEST

**macro\_use** · `s-43eade95a392c40667140868`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L101">Original source, line 101</a>

Enclosing declaration: [CanExcludeCollision.ExcludeBack](TestAABB.cpp.md#s-7e2e1eb7bff887d683b20d43)

```cpp
TEST(CanExcludeCollision, ExcludeBack)
```

```json
{
  "arguments": [
    "CanExcludeCollision",
    "ExcludeBack"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7e2e1eb7bff887d683b20d43"></a>

## CanExcludeCollision.ExcludeBack

**test** · `s-7e2e1eb7bff887d683b20d43`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L101">Original source, line 101</a>

```cpp
TEST(CanExcludeCollision, ExcludeBack)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-7ebbc64db9d1040a1117b4ca"></a>

## aabb

**local** · `s-7ebbc64db9d1040a1117b4ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L103">Original source, line 103</a>

Enclosing declaration: [CanExcludeCollision.ExcludeBack](TestAABB.cpp.md#s-7e2e1eb7bff887d683b20d43)

```cpp
AABB aabb(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0));
```

```json
{
  "initializer": "(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0))",
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-812abd10067c385e7c363738"></a>

## p0

**local** · `s-812abd10067c385e7c363738`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L104">Original source, line 104</a>

Enclosing declaration: [CanExcludeCollision.ExcludeBack](TestAABB.cpp.md#s-7e2e1eb7bff887d683b20d43)

```cpp
Vector3d p0(-1.0, 0.0, -1.0);
```

```json
{
  "initializer": "(-1.0, 0.0, -1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-8bb7879fb155b9dd7db4185e"></a>

## p1

**local** · `s-8bb7879fb155b9dd7db4185e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L105">Original source, line 105</a>

Enclosing declaration: [CanExcludeCollision.ExcludeBack](TestAABB.cpp.md#s-7e2e1eb7bff887d683b20d43)

```cpp
Vector3d p1(1.0, 0.0, -1.0);
```

```json
{
  "initializer": "(1.0, 0.0, -1.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-13c4f81a54e38defc0caec6c"></a>

## radius

**local** · `s-13c4f81a54e38defc0caec6c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L106">Original source, line 106</a>

Enclosing declaration: [CanExcludeCollision.ExcludeBack](TestAABB.cpp.md#s-7e2e1eb7bff887d683b20d43)

```cpp
double radius = 0.5;
```

```json
{
  "initializer": "0.5",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-b681439e0d504f99411b19fe"></a>

## ASSERT\_TRUE

**macro\_use** · `s-b681439e0d504f99411b19fe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L107">Original source, line 107</a>

Enclosing declaration: [CanExcludeCollision.ExcludeBack](TestAABB.cpp.md#s-7e2e1eb7bff887d683b20d43)

```cpp
ASSERT_TRUE(aabb.CanExcludeCollision(p0, p1, radius))
```

```json
{
  "arguments": [
    "aabb.CanExcludeCollision(p0, p1, radius)"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e130dfaced7282338e7fcc3a"></a>

## TEST

**macro\_use** · `s-e130dfaced7282338e7fcc3a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L110">Original source, line 110</a>

Enclosing declaration: [CanExcludeCollision.InsideBox](TestAABB.cpp.md#s-df96197fbbfb7ae2136b6af0)

```cpp
TEST(CanExcludeCollision, InsideBox)
```

```json
{
  "arguments": [
    "CanExcludeCollision",
    "InsideBox"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-df96197fbbfb7ae2136b6af0"></a>

## CanExcludeCollision.InsideBox

**test** · `s-df96197fbbfb7ae2136b6af0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L110">Original source, line 110</a>

```cpp
TEST(CanExcludeCollision, InsideBox)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-47c30584e4e5849159824eea"></a>

## aabb

**local** · `s-47c30584e4e5849159824eea`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L112">Original source, line 112</a>

Enclosing declaration: [CanExcludeCollision.InsideBox](TestAABB.cpp.md#s-df96197fbbfb7ae2136b6af0)

```cpp
AABB aabb(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0));
```

```json
{
  "initializer": "(Vector3d(0.0, 0.0, 0.0), Vector3d(1.0, 1.0, 1.0))",
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-60f7c1cbead83509b5456c1e"></a>

## p0

**local** · `s-60f7c1cbead83509b5456c1e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L113">Original source, line 113</a>

Enclosing declaration: [CanExcludeCollision.InsideBox](TestAABB.cpp.md#s-df96197fbbfb7ae2136b6af0)

```cpp
Vector3d p0(0.5, 0.5, 0.5);
```

```json
{
  "initializer": "(0.5, 0.5, 0.5)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-04a8a8de502a10f956643767"></a>

## p1

**local** · `s-04a8a8de502a10f956643767`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L114">Original source, line 114</a>

Enclosing declaration: [CanExcludeCollision.InsideBox](TestAABB.cpp.md#s-df96197fbbfb7ae2136b6af0)

```cpp
Vector3d p1(0.5, 0.5, 0.5);
```

```json
{
  "initializer": "(0.5, 0.5, 0.5)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-1cc0dbe7f33a1955cd9f4158"></a>

## radius

**local** · `s-1cc0dbe7f33a1955cd9f4158`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L115">Original source, line 115</a>

Enclosing declaration: [CanExcludeCollision.InsideBox](TestAABB.cpp.md#s-df96197fbbfb7ae2136b6af0)

```cpp
double radius = 0.5;
```

```json
{
  "initializer": "0.5",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-cf0a518d5a780c7824ef470c"></a>

## ASSERT\_FALSE

**macro\_use** · `s-cf0a518d5a780c7824ef470c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L116">Original source, line 116</a>

Enclosing declaration: [CanExcludeCollision.InsideBox](TestAABB.cpp.md#s-df96197fbbfb7ae2136b6af0)

```cpp
ASSERT_FALSE(aabb.CanExcludeCollision(p0, p1, radius))
```

```json
{
  "arguments": [
    "aabb.CanExcludeCollision(p0, p1, radius)"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-03d8622024879ef76f5cc070"></a>

## TEST

**macro\_use** · `s-03d8622024879ef76f5cc070`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L119">Original source, line 119</a>

Enclosing declaration: [GetLongestWidth.ZeroSize](TestAABB.cpp.md#s-c20a28163d83366e2a988b7c)

```cpp
TEST(GetLongestWidth, ZeroSize)
```

```json
{
  "arguments": [
    "GetLongestWidth",
    "ZeroSize"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-c20a28163d83366e2a988b7c"></a>

## GetLongestWidth.ZeroSize

**test** · `s-c20a28163d83366e2a988b7c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L119">Original source, line 119</a>

```cpp
TEST(GetLongestWidth, ZeroSize)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-04abe02ea90fc0b7b14d6df1"></a>

## aabb

**local** · `s-04abe02ea90fc0b7b14d6df1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L121">Original source, line 121</a>

Enclosing declaration: [GetLongestWidth.ZeroSize](TestAABB.cpp.md#s-c20a28163d83366e2a988b7c)

```cpp
AABB aabb;
```

```json
{
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-89acdc320b14363578ffc8ca"></a>

## ASSERT\_EQ

**macro\_use** · `s-89acdc320b14363578ffc8ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L122">Original source, line 122</a>

Enclosing declaration: [GetLongestWidth.ZeroSize](TestAABB.cpp.md#s-c20a28163d83366e2a988b7c)

```cpp
ASSERT_EQ(0.0, aabb.GetLongestWidth())
```

```json
{
  "arguments": [
    "0.0",
    "aabb.GetLongestWidth()"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5deda04366527812dda4b30b"></a>

## TEST

**macro\_use** · `s-5deda04366527812dda4b30b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L125">Original source, line 125</a>

Enclosing declaration: [GetLongestWidth.XAxisIsLongest](TestAABB.cpp.md#s-02246bf925a88198c557f8f1)

```cpp
TEST(GetLongestWidth, XAxisIsLongest)
```

```json
{
  "arguments": [
    "GetLongestWidth",
    "XAxisIsLongest"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-02246bf925a88198c557f8f1"></a>

## GetLongestWidth.XAxisIsLongest

**test** · `s-02246bf925a88198c557f8f1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L125">Original source, line 125</a>

```cpp
TEST(GetLongestWidth, XAxisIsLongest)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-a978611b59da49efc8f3e045"></a>

## aabb

**local** · `s-a978611b59da49efc8f3e045`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L127">Original source, line 127</a>

Enclosing declaration: [GetLongestWidth.XAxisIsLongest](TestAABB.cpp.md#s-02246bf925a88198c557f8f1)

```cpp
AABB aabb(Vector3d(-0.5, -0.5, -0.5), Vector3d(1.0, 0.5, 0.5));
```

```json
{
  "initializer": "(Vector3d(-0.5, -0.5, -0.5), Vector3d(1.0, 0.5, 0.5))",
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-3d42ba7fbd57b549e073751b"></a>

## ASSERT\_EQ

**macro\_use** · `s-3d42ba7fbd57b549e073751b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L128">Original source, line 128</a>

Enclosing declaration: [GetLongestWidth.XAxisIsLongest](TestAABB.cpp.md#s-02246bf925a88198c557f8f1)

```cpp
ASSERT_EQ(1.5, aabb.GetLongestWidth())
```

```json
{
  "arguments": [
    "1.5",
    "aabb.GetLongestWidth()"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b3fec999dfc997a9815efe24"></a>

## TEST

**macro\_use** · `s-b3fec999dfc997a9815efe24`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L131">Original source, line 131</a>

Enclosing declaration: [GetLongestWidth.YAxisIsLongest](TestAABB.cpp.md#s-4ffe4177d64ac0206b45df35)

```cpp
TEST(GetLongestWidth, YAxisIsLongest)
```

```json
{
  "arguments": [
    "GetLongestWidth",
    "YAxisIsLongest"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4ffe4177d64ac0206b45df35"></a>

## GetLongestWidth.YAxisIsLongest

**test** · `s-4ffe4177d64ac0206b45df35`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L131">Original source, line 131</a>

```cpp
TEST(GetLongestWidth, YAxisIsLongest)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-901110db565997fea174de52"></a>

## aabb

**local** · `s-901110db565997fea174de52`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L133">Original source, line 133</a>

Enclosing declaration: [GetLongestWidth.YAxisIsLongest](TestAABB.cpp.md#s-4ffe4177d64ac0206b45df35)

```cpp
AABB aabb(Vector3d(-0.5, -0.5, -0.5), Vector3d(0.5, 1.0, 0.5));
```

```json
{
  "initializer": "(Vector3d(-0.5, -0.5, -0.5), Vector3d(0.5, 1.0, 0.5))",
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-a20327eafa5f1f046a108e5f"></a>

## ASSERT\_EQ

**macro\_use** · `s-a20327eafa5f1f046a108e5f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L134">Original source, line 134</a>

Enclosing declaration: [GetLongestWidth.YAxisIsLongest](TestAABB.cpp.md#s-4ffe4177d64ac0206b45df35)

```cpp
ASSERT_EQ(1.5, aabb.GetLongestWidth())
```

```json
{
  "arguments": [
    "1.5",
    "aabb.GetLongestWidth()"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-1def2043b217a77220d23b96"></a>

## TEST

**macro\_use** · `s-1def2043b217a77220d23b96`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L137">Original source, line 137</a>

Enclosing declaration: [GetLongestWidth.ZAxisIsLongest](TestAABB.cpp.md#s-c8d12608429cef36dbe1bfd6)

```cpp
TEST(GetLongestWidth, ZAxisIsLongest)
```

```json
{
  "arguments": [
    "GetLongestWidth",
    "ZAxisIsLongest"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-c8d12608429cef36dbe1bfd6"></a>

## GetLongestWidth.ZAxisIsLongest

**test** · `s-c8d12608429cef36dbe1bfd6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L137">Original source, line 137</a>

```cpp
TEST(GetLongestWidth, ZAxisIsLongest)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-7a79445eacabfdfe87ab6797"></a>

## aabb

**local** · `s-7a79445eacabfdfe87ab6797`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L139">Original source, line 139</a>

Enclosing declaration: [GetLongestWidth.ZAxisIsLongest](TestAABB.cpp.md#s-c8d12608429cef36dbe1bfd6)

```cpp
AABB aabb(Vector3d(-0.5, -0.5, -0.5), Vector3d(0.5, 0.5, 1.0));
```

```json
{
  "initializer": "(Vector3d(-0.5, -0.5, -0.5), Vector3d(0.5, 0.5, 1.0))",
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-b167204c0c4721053d839f3a"></a>

## ASSERT\_EQ

**macro\_use** · `s-b167204c0c4721053d839f3a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestAABB.cpp#L140">Original source, line 140</a>

Enclosing declaration: [GetLongestWidth.ZAxisIsLongest](TestAABB.cpp.md#s-c8d12608429cef36dbe1bfd6)

```cpp
ASSERT_EQ(1.5, aabb.GetLongestWidth())
```

```json
{
  "arguments": [
    "1.5",
    "aabb.GetLongestWidth()"
  ],
  "resolution": "recognized_source_form"
}
```
