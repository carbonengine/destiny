# include/IEveReferencePoint.h

Source SHA-256: `04a1ee635807fd0dfdd5f0e5439cebef4e41bbe46155b935fd39446143b023ec`

[Catalog](../../index.md)

<a id="s-088b307601c129b16b28ffe1"></a>

## IEveReferencePoint\_H

**macro\_definition** · `s-088b307601c129b16b28ffe1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveReferencePoint.h#L4">Original source, line 4</a>

```cpp
#define IEveReferencePoint_H
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef IEveReferencePoint_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-5ad785694592c6fc5197a746"></a>

## Vector3d

**struct** · `s-5ad785694592c6fc5197a746`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveReferencePoint.h#L8">Original source, line 8</a>

```cpp
struct Vector3d
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef IEveReferencePoint_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "struct_specifier"
}
```

```text
// Forward declaration.
```

```text
// Can't include these in interfaces.
```

<a id="s-f56f7020893bb86d975889fd"></a>

## BLUE\_INTERFACE

**macro\_use** · `s-f56f7020893bb86d975889fd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveReferencePoint.h#L10">Original source, line 10</a>

Enclosing declaration: [IEveReferencePoint](IEveReferencePoint.h.md#s-399cfd20a909c9a43162b6ed)

```cpp
BLUE_INTERFACE(IEveReferencePoint)
```

```json
{
  "arguments": [
    "IEveReferencePoint"
  ],
  "conditions": [
    {
      "directive": "#ifndef IEveReferencePoint_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-399cfd20a909c9a43162b6ed"></a>

## IEveReferencePoint

**struct** · `s-399cfd20a909c9a43162b6ed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveReferencePoint.h#L10">Original source, line 10</a>

```cpp
BLUE_INTERFACE(IEveReferencePoint) : IRoot
```

```json
{
  "bases": [
    ": IRoot"
  ],
  "conditions": [
    {
      "directive": "#ifndef IEveReferencePoint_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "BLUE_INTERFACE"
}
```

<a id="s-589bdaa51ae197ae766b9bd5"></a>

## GetReferencePoint

**method** · `s-589bdaa51ae197ae766b9bd5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveReferencePoint.h#L12">Original source, line 12</a>

Enclosing declaration: [IEveReferencePoint](IEveReferencePoint.h.md#s-399cfd20a909c9a43162b6ed)

```cpp
virtual	Vector3d* GetReferencePoint(Vector3d* out, Be::Time time) = 0;
```

```json
{
  "access": "unspecified",
  "conditions": [
    {
      "directive": "#ifndef IEveReferencePoint_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "parameters": [
    {
      "default": "",
      "name": "out",
      "spelling": "Vector3d* out",
      "type": "Vector3d*"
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
  "type": "Vector3d"
}
```

<a id="s-237de723faf7cf86ab002258"></a>

## out

**parameter** · `s-237de723faf7cf86ab002258`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveReferencePoint.h#L12">Original source, line 12</a>

Enclosing declaration: [IEveReferencePoint::GetReferencePoint](IEveReferencePoint.h.md#s-589bdaa51ae197ae766b9bd5)

```cpp
Vector3d* out
```

```json
{
  "access": "unspecified",
  "conditions": [
    {
      "directive": "#ifndef IEveReferencePoint_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-8e4d0561570916f7ed58f59b"></a>

## time

**parameter** · `s-8e4d0561570916f7ed58f59b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/include/IEveReferencePoint.h#L12">Original source, line 12</a>

Enclosing declaration: [IEveReferencePoint::GetReferencePoint](IEveReferencePoint.h.md#s-589bdaa51ae197ae766b9bd5)

```cpp
Be::Time time
```

```json
{
  "access": "unspecified",
  "conditions": [
    {
      "directive": "#ifndef IEveReferencePoint_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Be::Time"
}
```
