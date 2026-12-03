# tests/TestPlane.cpp

Source SHA-256: `9db5d1d3abb21b8704bbcebc267b8f6e75933dcba8d359f7f8978cfd94f92417`

[Catalog](../../index.md)

<a id="s-a9a2e51f3aa34d874cce0424"></a>

## "StdAfx.h"

**include** · `s-a9a2e51f3aa34d874cce0424`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestPlane.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-8adbed6c0a3b9056f8079637"></a>

## TEST

**macro\_use** · `s-8adbed6c0a3b9056f8079637`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestPlane.cpp#L5">Original source, line 5</a>

Enclosing declaration: [Plane.CanCreate](TestPlane.cpp.md#s-9ea12174ceda1653dcdca4ef)

```cpp
TEST(Plane, CanCreate)
```

```json
{
  "arguments": [
    "Plane",
    "CanCreate"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-9ea12174ceda1653dcdca4ef"></a>

## Plane.CanCreate

**test** · `s-9ea12174ceda1653dcdca4ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestPlane.cpp#L5">Original source, line 5</a>

```cpp
TEST(Plane, CanCreate)
```

```json
{
  "role": "definition",
  "source_form": "TEST"
}
```

<a id="s-7952bc2c4cbf2def338295fd"></a>

## point

**local** · `s-7952bc2c4cbf2def338295fd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestPlane.cpp#L7">Original source, line 7</a>

Enclosing declaration: [Plane.CanCreate](TestPlane.cpp.md#s-9ea12174ceda1653dcdca4ef)

```cpp
Vector3d point(1.0, 2.0, 3.0);
```

```json
{
  "initializer": "(1.0, 2.0, 3.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-fbd25f836ef1c0a19b91829a"></a>

## normal

**local** · `s-fbd25f836ef1c0a19b91829a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestPlane.cpp#L8">Original source, line 8</a>

Enclosing declaration: [Plane.CanCreate](TestPlane.cpp.md#s-9ea12174ceda1653dcdca4ef)

```cpp
Vector3d normal(0.0, 1.0, 0.0);
```

```json
{
  "initializer": "(0.0, 1.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-c9802b581e50dada0d9bc75d"></a>

## plane

**local** · `s-c9802b581e50dada0d9bc75d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestPlane.cpp#L9">Original source, line 9</a>

Enclosing declaration: [Plane.CanCreate](TestPlane.cpp.md#s-9ea12174ceda1653dcdca4ef)

```cpp
Planed plane(point, normal);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(point, normal)",
  "parenthesized_spelling": "(point, normal)",
  "role": "declaration",
  "type": "Planed",
  "value_declaration_evidence": [
    "s-7952bc2c4cbf2def338295fd",
    "s-fbd25f836ef1c0a19b91829a"
  ]
}
```

<a id="s-fa3457f9e8f1152f0bdb6f4c"></a>

## ASSERT\_EQ

**macro\_use** · `s-fa3457f9e8f1152f0bdb6f4c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestPlane.cpp#L10">Original source, line 10</a>

Enclosing declaration: [Plane.CanCreate](TestPlane.cpp.md#s-9ea12174ceda1653dcdca4ef)

```cpp
ASSERT_EQ(2.0, plane.d)
```

```json
{
  "arguments": [
    "2.0",
    "plane.d"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-f2eaabd79717b636abade06b"></a>

## ASSERT\_EQ

**macro\_use** · `s-f2eaabd79717b636abade06b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/tests/TestPlane.cpp#L11">Original source, line 11</a>

Enclosing declaration: [Plane.CanCreate](TestPlane.cpp.md#s-9ea12174ceda1653dcdca4ef)

```cpp
ASSERT_EQ(normal, plane.normal)
```

```json
{
  "arguments": [
    "normal",
    "plane.normal"
  ],
  "resolution": "recognized_source_form"
}
```
