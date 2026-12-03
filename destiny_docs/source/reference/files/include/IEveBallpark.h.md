# include/IEveBallpark.h

Source SHA-256: `5dc182b40553fc2f21e0f264331fe3e71975f8470bc031cf8ba49f8fc560ef25`

[Catalog](../../index.md)

<a id="s-5e314b815684d5f78658ef6e"></a>

## IEveBallpark\_H

**macro\_definition** · `s-5e314b815684d5f78658ef6e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L4">Original source, line 4</a>

```cpp
#define IEveBallpark_H
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-3b02002cc8fc673ddc2154f6"></a>

## "IEveReferencePoint.h"

**include** · `s-3b02002cc8fc673ddc2154f6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L6">Original source, line 6</a>

```cpp
#include "IEveReferencePoint.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-8bf1fb935e861fe09c685b38"></a>

## Vector3

**struct** · `s-8bf1fb935e861fe09c685b38`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L10">Original source, line 10</a>

```cpp
struct Vector3
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "struct_specifier"
}
```

```text
// Forward declarations.
```

```text
// Can't include these in interfaces.
```

<a id="s-f75d68ab3b2a8cc8d47f8b47"></a>

## Vector3d

**struct** · `s-f75d68ab3b2a8cc8d47f8b47`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L11">Original source, line 11</a>

```cpp
struct Vector3d
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "struct_specifier"
}
```

<a id="s-a1392ceba270b0ed54c62375"></a>

## BLUE\_INTERFACE

**macro\_use** · `s-a1392ceba270b0ed54c62375`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L13">Original source, line 13</a>

Enclosing declaration: [IEveBallpark](IEveBallpark.h.md#s-c2bd9f8c78a8b6872e782b15)

```cpp
BLUE_INTERFACE(IEveBallpark)
```

```json
{
  "arguments": [
    "IEveBallpark"
  ],
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-c2bd9f8c78a8b6872e782b15"></a>

## IEveBallpark

**struct** · `s-c2bd9f8c78a8b6872e782b15`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L13">Original source, line 13</a>

```cpp
BLUE_INTERFACE(IEveBallpark) : IEveReferencePoint
```

```json
{
  "bases": [
    ": IEveReferencePoint"
  ],
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "BLUE_INTERFACE"
}
```

<a id="s-8a7bf5db3aff3deec2dc1c6c"></a>

## Delta

**method** · `s-8a7bf5db3aff3deec2dc1c6c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L15">Original source, line 15</a>

Enclosing declaration: [IEveBallpark](IEveBallpark.h.md#s-c2bd9f8c78a8b6872e782b15)

```cpp
virtual void Delta(
		Vector3* ref,
		Vector3* refSmooth,
		Be::Time time
		) = 0;
```

```json
{
  "access": "unspecified",
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "parameters": [
    {
      "default": "",
      "name": "ref",
      "spelling": "Vector3* ref",
      "type": "Vector3*"
    },
    {
      "default": "",
      "name": "refSmooth",
      "spelling": "Vector3* refSmooth",
      "type": "Vector3*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "Be::Time time",
      "type": "Be::Time"
    }
  ],
  "qualifiers": [
    "virtual"
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-7b86ed47890cbb518d3d941e"></a>

## ref

**parameter** · `s-7b86ed47890cbb518d3d941e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L16">Original source, line 16</a>

Enclosing declaration: [IEveBallpark::Delta](IEveBallpark.h.md#s-8a7bf5db3aff3deec2dc1c6c)

```cpp
Vector3* ref
```

```json
{
  "access": "unspecified",
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3"
}
```

<a id="s-98e15eb6703a49e3a740f363"></a>

## refSmooth

**parameter** · `s-98e15eb6703a49e3a740f363`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L17">Original source, line 17</a>

Enclosing declaration: [IEveBallpark::Delta](IEveBallpark.h.md#s-8a7bf5db3aff3deec2dc1c6c)

```cpp
Vector3* refSmooth
```

```json
{
  "access": "unspecified",
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3"
}
```

<a id="s-241b37c26bb7022bc3e5c93f"></a>

## time

**parameter** · `s-241b37c26bb7022bc3e5c93f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L18">Original source, line 18</a>

Enclosing declaration: [IEveBallpark::Delta](IEveBallpark.h.md#s-8a7bf5db3aff3deec2dc1c6c)

```cpp
Be::Time time
```

```json
{
  "access": "unspecified",
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Be::Time"
}
```

<a id="s-2b593d2817dd63f55fb52606"></a>

## DeltaVel

**method** · `s-2b593d2817dd63f55fb52606`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L21">Original source, line 21</a>

Enclosing declaration: [IEveBallpark](IEveBallpark.h.md#s-c2bd9f8c78a8b6872e782b15)

```cpp
virtual void DeltaVel(
		Vector3* vel,
		Be::Time time
		) = 0;
```

```json
{
  "access": "unspecified",
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "parameters": [
    {
      "default": "",
      "name": "vel",
      "spelling": "Vector3* vel",
      "type": "Vector3*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "Be::Time time",
      "type": "Be::Time"
    }
  ],
  "qualifiers": [
    "virtual"
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-3366aada088bce42352cbbc5"></a>

## vel

**parameter** · `s-3366aada088bce42352cbbc5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L22">Original source, line 22</a>

Enclosing declaration: [IEveBallpark::DeltaVel](IEveBallpark.h.md#s-2b593d2817dd63f55fb52606)

```cpp
Vector3* vel
```

```json
{
  "access": "unspecified",
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3"
}
```

<a id="s-2b2fe4b674d31b27e7ca39f4"></a>

## time

**parameter** · `s-2b2fe4b674d31b27e7ca39f4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L23">Original source, line 23</a>

Enclosing declaration: [IEveBallpark::DeltaVel](IEveBallpark.h.md#s-2b593d2817dd63f55fb52606)

```cpp
Be::Time time
```

```json
{
  "access": "unspecified",
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Be::Time"
}
```

<a id="s-155d1c4d7c8b8f39d4fa547c"></a>

## GetUnitBase

**method** · `s-155d1c4d7c8b8f39d4fa547c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L26">Original source, line 26</a>

Enclosing declaration: [IEveBallpark](IEveBallpark.h.md#s-c2bd9f8c78a8b6872e782b15)

```cpp
virtual float GetUnitBase(
		) = 0;
```

```json
{
  "access": "unspecified",
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "qualifiers": [
    "virtual"
  ],
  "role": "declaration",
  "type": "float"
}
```

<a id="s-f8d4b7743044ef43f728af1a"></a>

## SetUnitBase

**method** · `s-f8d4b7743044ef43f728af1a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L29">Original source, line 29</a>

Enclosing declaration: [IEveBallpark](IEveBallpark.h.md#s-c2bd9f8c78a8b6872e782b15)

```cpp
virtual void SetUnitBase(
		float unit
		) = 0;
```

```json
{
  "access": "unspecified",
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "parameters": [
    {
      "default": "",
      "name": "unit",
      "spelling": "float unit",
      "type": "float"
    }
  ],
  "qualifiers": [
    "virtual"
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-482ce2d5de13d51d187bc1b3"></a>

## unit

**parameter** · `s-482ce2d5de13d51d187bc1b3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveBallpark.h#L30">Original source, line 30</a>

Enclosing declaration: [IEveBallpark::SetUnitBase](IEveBallpark.h.md#s-f8d4b7743044ef43f728af1a)

```cpp
float unit
```

```json
{
  "access": "unspecified",
  "conditions": [
    {
      "directive": "#ifndef IEveBallpark_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "float"
}
```
