# tests/TestVector3d.cpp

Source SHA-256: `7bf10ccf4a0d05daf45aed07c75de958b4c146f6bb1d1704d3164a02a28e6a7f`

[Catalog](../../index.md)

<a id="s-74baa9bbfbbae7d72e9acb7c"></a>

## "StdAfx.h"

**include** · `s-74baa9bbfbbae7d72e9acb7c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-7e7512e33138566579a550f7"></a>

## TEST

**macro\_use** · `s-7e7512e33138566579a550f7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L5">Original source, line 5</a>

Enclosing declaration: [Vector3d.InitializesToZero](TestVector3d.cpp.md#s-f3e85b731e819cb8fdb71abd)

```cpp
TEST( Vector3d, InitializesToZero )
```

```json
{
  "arguments": [
    "Vector3d",
    "InitializesToZero"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-f3e85b731e819cb8fdb71abd"></a>

## Vector3d.InitializesToZero

**test** · `s-f3e85b731e819cb8fdb71abd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L5">Original source, line 5</a>

```cpp
TEST( Vector3d, InitializesToZero )
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-8a9e6d4f74008c4ed7a91490"></a>

## v

**local** · `s-8a9e6d4f74008c4ed7a91490`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L7">Original source, line 7</a>

Enclosing declaration: [Vector3d.InitializesToZero](TestVector3d.cpp.md#s-f3e85b731e819cb8fdb71abd)

```cpp
Vector3d v;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-81c96483d459b57d88de23f8"></a>

## ASSERT\_EQ

**macro\_use** · `s-81c96483d459b57d88de23f8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L8">Original source, line 8</a>

Enclosing declaration: [Vector3d.InitializesToZero](TestVector3d.cpp.md#s-f3e85b731e819cb8fdb71abd)

```cpp
ASSERT_EQ(v.x, 0.0)
```

```json
{
  "arguments": [
    "v.x",
    "0.0"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7f0e38c10875afa5e677487e"></a>

## ASSERT\_EQ

**macro\_use** · `s-7f0e38c10875afa5e677487e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L9">Original source, line 9</a>

Enclosing declaration: [Vector3d.InitializesToZero](TestVector3d.cpp.md#s-f3e85b731e819cb8fdb71abd)

```cpp
ASSERT_EQ(v.y, 0.0)
```

```json
{
  "arguments": [
    "v.y",
    "0.0"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4be7b8c273b417ae5606db22"></a>

## ASSERT\_EQ

**macro\_use** · `s-4be7b8c273b417ae5606db22`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L10">Original source, line 10</a>

Enclosing declaration: [Vector3d.InitializesToZero](TestVector3d.cpp.md#s-f3e85b731e819cb8fdb71abd)

```cpp
ASSERT_EQ(v.z, 0.0)
```

```json
{
  "arguments": [
    "v.z",
    "0.0"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-77119cbd84c23c8bbd0a5390"></a>

## TEST

**macro\_use** · `s-77119cbd84c23c8bbd0a5390`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L13">Original source, line 13</a>

Enclosing declaration: [Vector3d.Subtraction](TestVector3d.cpp.md#s-de4fa31244f202cd63371121)

```cpp
TEST( Vector3d, Subtraction )
```

```json
{
  "arguments": [
    "Vector3d",
    "Subtraction"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-de4fa31244f202cd63371121"></a>

## Vector3d.Subtraction

**test** · `s-de4fa31244f202cd63371121`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L13">Original source, line 13</a>

```cpp
TEST( Vector3d, Subtraction )
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-f860e556e134776bb1f94260"></a>

## a

**local** · `s-f860e556e134776bb1f94260`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L15">Original source, line 15</a>

Enclosing declaration: [Vector3d.Subtraction](TestVector3d.cpp.md#s-de4fa31244f202cd63371121)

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

<a id="s-d3835b00fda59a866e2b271e"></a>

## b

**local** · `s-d3835b00fda59a866e2b271e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L16">Original source, line 16</a>

Enclosing declaration: [Vector3d.Subtraction](TestVector3d.cpp.md#s-de4fa31244f202cd63371121)

```cpp
Vector3d b(0.0, 1.0, 2.0);
```

```json
{
  "initializer": "(0.0, 1.0, 2.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e49848e36deb6350c3a6da15"></a>

## ASSERT\_EQ

**macro\_use** · `s-e49848e36deb6350c3a6da15`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L19">Original source, line 19</a>

Enclosing declaration: [Vector3d.Subtraction](TestVector3d.cpp.md#s-de4fa31244f202cd63371121)

```cpp
ASSERT_EQ(a - b, Vector3d(1.0, 1.0, 1.0))
```

```json
{
  "arguments": [
    "a - b",
    "Vector3d(1.0, 1.0, 1.0)"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-d0379922e26485a2faa37661"></a>

## TEST

**macro\_use** · `s-d0379922e26485a2faa37661`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L22">Original source, line 22</a>

Enclosing declaration: [Vector3dCrossProduct.ParallelVectors](TestVector3d.cpp.md#s-27d0be257665f6f7bf9514f6)

```cpp
TEST( Vector3dCrossProduct, ParallelVectors )
```

```json
{
  "arguments": [
    "Vector3dCrossProduct",
    "ParallelVectors"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-27d0be257665f6f7bf9514f6"></a>

## Vector3dCrossProduct.ParallelVectors

**test** · `s-27d0be257665f6f7bf9514f6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L22">Original source, line 22</a>

```cpp
TEST( Vector3dCrossProduct, ParallelVectors )
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-4c497f16ca5d6cbfd999d74e"></a>

## a

**local** · `s-4c497f16ca5d6cbfd999d74e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L24">Original source, line 24</a>

Enclosing declaration: [Vector3dCrossProduct.ParallelVectors](TestVector3d.cpp.md#s-27d0be257665f6f7bf9514f6)

```cpp
Vector3d a(2.0, 4.0, 6.0);
```

```json
{
  "initializer": "(2.0, 4.0, 6.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-61ba44354f5d2fd61339b3e5"></a>

## b

**local** · `s-61ba44354f5d2fd61339b3e5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L25">Original source, line 25</a>

Enclosing declaration: [Vector3dCrossProduct.ParallelVectors](TestVector3d.cpp.md#s-27d0be257665f6f7bf9514f6)

```cpp
Vector3d b(1.0, 2.0, 3.0);
```

```json
{
  "initializer": "(1.0, 2.0, 3.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-4a17466afa4b6f7294a62fae"></a>

## ASSERT\_EQ

**macro\_use** · `s-4a17466afa4b6f7294a62fae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L27">Original source, line 27</a>

Enclosing declaration: [Vector3dCrossProduct.ParallelVectors](TestVector3d.cpp.md#s-27d0be257665f6f7bf9514f6)

```cpp
ASSERT_EQ(a.Cross(b), Vector3d(0.0, 0.0, 0.0))
```

```json
{
  "arguments": [
    "a.Cross(b)",
    "Vector3d(0.0, 0.0, 0.0)"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b38dd599a183e6949605fd00"></a>

## TEST

**macro\_use** · `s-b38dd599a183e6949605fd00`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L30">Original source, line 30</a>

Enclosing declaration: [Vector3dCrossProduct.OrthogonalVectors](TestVector3d.cpp.md#s-ba606efc3d13ad89c8d3a378)

```cpp
TEST( Vector3dCrossProduct, OrthogonalVectors )
```

```json
{
  "arguments": [
    "Vector3dCrossProduct",
    "OrthogonalVectors"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-ba606efc3d13ad89c8d3a378"></a>

## Vector3dCrossProduct.OrthogonalVectors

**test** · `s-ba606efc3d13ad89c8d3a378`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L30">Original source, line 30</a>

```cpp
TEST( Vector3dCrossProduct, OrthogonalVectors )
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-4ebb7ee03d7eee2875cb48ca"></a>

## a

**local** · `s-4ebb7ee03d7eee2875cb48ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L32">Original source, line 32</a>

Enclosing declaration: [Vector3dCrossProduct.OrthogonalVectors](TestVector3d.cpp.md#s-ba606efc3d13ad89c8d3a378)

```cpp
Vector3d a(1.0, 0.0, 0.0);
```

```json
{
  "initializer": "(1.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-734721da044a15bcf91ede8c"></a>

## b

**local** · `s-734721da044a15bcf91ede8c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L33">Original source, line 33</a>

Enclosing declaration: [Vector3dCrossProduct.OrthogonalVectors](TestVector3d.cpp.md#s-ba606efc3d13ad89c8d3a378)

```cpp
Vector3d b(0.0, 1.0, 0.0);
```

```json
{
  "initializer": "(0.0, 1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-bbd97381330a6fd1a49eac37"></a>

## ASSERT\_EQ

**macro\_use** · `s-bbd97381330a6fd1a49eac37`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestVector3d.cpp#L35">Original source, line 35</a>

Enclosing declaration: [Vector3dCrossProduct.OrthogonalVectors](TestVector3d.cpp.md#s-ba606efc3d13ad89c8d3a378)

```cpp
ASSERT_EQ(a.Cross(b), Vector3d(0.0, 0.0, 1.0))
```

```json
{
  "arguments": [
    "a.Cross(b)",
    "Vector3d(0.0, 0.0, 1.0)"
  ],
  "resolution": "recognized_source_form"
}
```
