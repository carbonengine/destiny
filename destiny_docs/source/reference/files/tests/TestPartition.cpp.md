# tests/TestPartition.cpp

Source SHA-256: `5a79644d159a425515a3464322473e05160c472dc6b65c769c2f2d27440ff8f6`

[Catalog](../../index.md)

<a id="s-f38a45f4e8a64fe98089ad0c"></a>

## "StdAfx.h"

**include** · `s-f38a45f4e8a64fe98089ad0c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestPartition.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2026 CCP ehf.
```

<a id="s-2f5550f7c973df06c6b83e77"></a>

## TEST

**macro\_use** · `s-2f5550f7c973df06c6b83e77`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestPartition.cpp#L5">Original source, line 5</a>

Enclosing declaration: [PartitionKeyHash.SeparatesCoordinatesThatPreviouslyCollided](TestPartition.cpp.md#s-3d2ddbd4e269c729698925c1)

```cpp
TEST(PartitionKeyHash, SeparatesCoordinatesThatPreviouslyCollided)
```

```json
{
  "arguments": [
    "PartitionKeyHash",
    "SeparatesCoordinatesThatPreviouslyCollided"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3d2ddbd4e269c729698925c1"></a>

## PartitionKeyHash.SeparatesCoordinatesThatPreviouslyCollided

**test** · `s-3d2ddbd4e269c729698925c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestPartition.cpp#L5">Original source, line 5</a>

```cpp
TEST(PartitionKeyHash, SeparatesCoordinatesThatPreviouslyCollided)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-65baf2dafdf9993e439b27c2"></a>

## first

**local** · `s-65baf2dafdf9993e439b27c2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestPartition.cpp#L7">Original source, line 7</a>

Enclosing declaration: [PartitionKeyHash.SeparatesCoordinatesThatPreviouslyCollided](TestPartition.cpp.md#s-3d2ddbd4e269c729698925c1)

```cpp
const Key first(1, 0, 0, 16);
```

```json
{
  "initializer": "(1, 0, 0, 16)",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "Key"
}
```

<a id="s-c304b75fca836bc4a336be46"></a>

## second

**local** · `s-c304b75fca836bc4a336be46`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestPartition.cpp#L8">Original source, line 8</a>

Enclosing declaration: [PartitionKeyHash.SeparatesCoordinatesThatPreviouslyCollided](TestPartition.cpp.md#s-3d2ddbd4e269c729698925c1)

```cpp
const Key second(0, 2, 0, 16);
```

```json
{
  "initializer": "(0, 2, 0, 16)",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "Key"
}
```

<a id="s-11117fab987a42b16a220196"></a>

## EXPECT\_NE

**macro\_use** · `s-11117fab987a42b16a220196`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestPartition.cpp#L12">Original source, line 12</a>

Enclosing declaration: [PartitionKeyHash.SeparatesCoordinatesThatPreviouslyCollided](TestPartition.cpp.md#s-3d2ddbd4e269c729698925c1)

```cpp
EXPECT_NE(KeyHash{}(first), KeyHash{}(second))
```

```json
{
  "arguments": [
    "KeyHash{}(first)",
    "KeyHash{}(second)"
  ],
  "resolution": "recognized_source_form"
}
```
