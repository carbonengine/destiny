# src/AABB.h

Source SHA-256: `30c9e27ac95c8109ae978cbd0d31e3d1da42cfca59af7aa5099606994773f24d`

[Catalog](../../index.md)

<a id="s-146bb6b6347d0c89a5fd316e"></a>

## \_AABB\_H\_

**macro\_definition** · `s-146bb6b6347d0c89a5fd316e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L4">Original source, line 4</a>

```cpp
#define _AABB_H_
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-4ea67da32a5978e30454a22d"></a>

## "Vector3d.h"

**include** · `s-4ea67da32a5978e30454a22d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L5">Original source, line 5</a>

```cpp
#include "Vector3d.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-8ca649189b09fad9ceb7ccae"></a>

## AABB

**class** · `s-8ca649189b09fad9ceb7ccae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L7">Original source, line 7</a>

```cpp
class AABB
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-7e9a7d216dfe45ace0172e08"></a>

## AABB

**constructor** · `s-7e9a7d216dfe45ace0172e08`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L10">Original source, line 10</a>

Enclosing declaration: [AABB](AABB.h.md#s-8ca649189b09fad9ceb7ccae)

```cpp
AABB();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration"
}
```

<a id="s-6f758015e23f80905179352f"></a>

## AABB

**macro\_use** · `s-6f758015e23f80905179352f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L10">Original source, line 10</a>

Enclosing declaration: [AABB::AABB](AABB.h.md#s-7e9a7d216dfe45ace0172e08)

```cpp
AABB()
```

```json
{
  "arguments": [
    ""
  ],
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "external_candidate"
}
```

<a id="s-ac86d75fac2d181b900e43c1"></a>

## AABB

**constructor** · `s-ac86d75fac2d181b900e43c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L11">Original source, line 11</a>

Enclosing declaration: [AABB](AABB.h.md#s-8ca649189b09fad9ceb7ccae)

```cpp
AABB(Vector3d low, Vector3d high);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "low",
      "spelling": "Vector3d low",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "high",
      "spelling": "Vector3d high",
      "type": "Vector3d"
    }
  ],
  "role": "declaration"
}
```

<a id="s-878f237add7efd99a260ff14"></a>

## AABB

**macro\_use** · `s-878f237add7efd99a260ff14`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L11">Original source, line 11</a>

Enclosing declaration: [AABB::AABB](AABB.h.md#s-ac86d75fac2d181b900e43c1)

```cpp
AABB(Vector3d low, Vector3d high)
```

```json
{
  "arguments": [
    "Vector3d low",
    "Vector3d high"
  ],
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "external_candidate"
}
```

<a id="s-c7408b9d013c0aa4ab6bfaed"></a>

## low

**parameter** · `s-c7408b9d013c0aa4ab6bfaed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L11">Original source, line 11</a>

Enclosing declaration: [AABB::AABB](AABB.h.md#s-ac86d75fac2d181b900e43c1)

```cpp
Vector3d low
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-5f260eaa36707b0afe77c3c3"></a>

## high

**parameter** · `s-5f260eaa36707b0afe77c3c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L11">Original source, line 11</a>

Enclosing declaration: [AABB::AABB](AABB.h.md#s-ac86d75fac2d181b900e43c1)

```cpp
Vector3d high
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-3acfcb210d45a2ded6bdfbcd"></a>

## Update

**method** · `s-3acfcb210d45a2ded6bdfbcd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L12">Original source, line 12</a>

Enclosing declaration: [AABB](AABB.h.md#s-8ca649189b09fad9ceb7ccae)

```cpp
void Update(const Vector3d& vertex);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "vertex",
      "spelling": "const Vector3d& vertex",
      "type": "const Vector3d&"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-f10aca2f83b044147c8e3775"></a>

## vertex

**parameter** · `s-f10aca2f83b044147c8e3775`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L12">Original source, line 12</a>

Enclosing declaration: [AABB::Update](AABB.h.md#s-3acfcb210d45a2ded6bdfbcd)

```cpp
const Vector3d& vertex
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-c78443d05a9e55d6eda081c9"></a>

## CanExcludeCollision

**method** · `s-c78443d05a9e55d6eda081c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L13">Original source, line 13</a>

Enclosing declaration: [AABB](AABB.h.md#s-8ca649189b09fad9ceb7ccae)

```cpp
bool CanExcludeCollision(const Vector3d& p0, const Vector3d& p1, double radius);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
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
      "spelling": "double radius",
      "type": "double"
    }
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-4d4e90350cd0a4d94fd992f0"></a>

## p0

**parameter** · `s-4d4e90350cd0a4d94fd992f0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L13">Original source, line 13</a>

Enclosing declaration: [AABB::CanExcludeCollision](AABB.h.md#s-c78443d05a9e55d6eda081c9)

```cpp
const Vector3d& p0
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-64e779aabd784906ad7e89b6"></a>

## p1

**parameter** · `s-64e779aabd784906ad7e89b6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L13">Original source, line 13</a>

Enclosing declaration: [AABB::CanExcludeCollision](AABB.h.md#s-c78443d05a9e55d6eda081c9)

```cpp
const Vector3d& p1
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-916739491cb6d65d048d4121"></a>

## radius

**parameter** · `s-916739491cb6d65d048d4121`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L13">Original source, line 13</a>

Enclosing declaration: [AABB::CanExcludeCollision](AABB.h.md#s-c78443d05a9e55d6eda081c9)

```cpp
double radius
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-183807f3dd31d6cc6296f397"></a>

## GetLongestWidth

**method** · `s-183807f3dd31d6cc6296f397`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L14">Original source, line 14</a>

Enclosing declaration: [AABB](AABB.h.md#s-8ca649189b09fad9ceb7ccae)

```cpp
double GetLongestWidth();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-d2f8fb6e1a4a5fef93ac5df3"></a>

## mLowCorner

**field** · `s-d2f8fb6e1a4a5fef93ac5df3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L15">Original source, line 15</a>

Enclosing declaration: [AABB](AABB.h.md#s-8ca649189b09fad9ceb7ccae)

```cpp
Vector3d mLowCorner;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-208fa6d7dd0d02597180ab5f"></a>

## mHighCorner

**field** · `s-208fa6d7dd0d02597180ab5f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/AABB.h#L16">Original source, line 16</a>

Enclosing declaration: [AABB](AABB.h.md#s-8ca649189b09fad9ceb7ccae)

```cpp
Vector3d mHighCorner;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _AABB_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```
