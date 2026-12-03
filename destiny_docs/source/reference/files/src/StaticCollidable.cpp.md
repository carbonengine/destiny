# src/StaticCollidable.cpp

Source SHA-256: `752a22a1adbdca6f60bd2607e4442eb4469729549f9dc8a8612012ab363d374a`

[Catalog](../../index.md)

<a id="s-8c81545a501266f338dba8ef"></a>

## "StdAfx.h"

**include** · `s-8c81545a501266f338dba8ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-f19157668d9a36f0fc6674cc"></a>

## "StaticCollidable.h"

**include** · `s-f19157668d9a36f0fc6674cc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.cpp#L4">Original source, line 4</a>

```cpp
#include "StaticCollidable.h"
```

<a id="s-6ccd1681feb82d89227c36dd"></a>

## StaticCollidable::StaticCollidable

**constructor** · `s-6ccd1681feb82d89227c36dd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.cpp#L7">Original source, line 7</a>

```cpp
StaticCollidable::StaticCollidable():
	mParentBallId(0)
```

```json
{
  "role": "definition"
}
```

<a id="s-8203874825a359451eaf94f2"></a>

## StaticCollidable::ClearBoxes

**method** · `s-8203874825a359451eaf94f2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.cpp#L16">Original source, line 16</a>

```cpp
void StaticCollidable::ClearBoxes()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// ClearBoxes Deletes links to all boxes
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-1498eb941f7bd633ab8bd675"></a>

## StaticCollidable::DeleteFromBoxes

**method** · `s-1498eb941f7bd633ab8bd675`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.cpp#L25">Original source, line 25</a>

```cpp
void StaticCollidable::DeleteFromBoxes()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// DeleteFromBoxes removes the collidable from all its boxes and clears the box list
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-f9dc7a4803139c3cdb7cb4ec"></a>

## it

**local** · `s-f9dc7a4803139c3cdb7cb4ec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.cpp#L27">Original source, line 27</a>

Enclosing declaration: [StaticCollidable::DeleteFromBoxes](StaticCollidable.cpp.md#s-1498eb941f7bd633ab8bd675)

```cpp
SortedSetOfBoxes::iterator it;
```

```json
{
  "role": "declaration",
  "type": "SortedSetOfBoxes::iterator"
}
```

<a id="s-fc762c9a8e2127c5430aacc9"></a>

## box

**local** · `s-fc762c9a8e2127c5430aacc9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.cpp#L28">Original source, line 28</a>

Enclosing declaration: [StaticCollidable::DeleteFromBoxes](StaticCollidable.cpp.md#s-1498eb941f7bd633ab8bd675)

```cpp
Box* box;
```

```json
{
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-01a15ab3b0d195ec08e8ce5d"></a>

## StaticCollidable::InsertInBox

**method** · `s-01a15ab3b0d195ec08e8ce5d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.cpp#L41">Original source, line 41</a>

```cpp
void StaticCollidable::InsertInBox(Box *box)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "box",
      "spelling": "Box *box",
      "type": "Box *"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-0b6575ee0586f6181fa83088"></a>

## box

**parameter** · `s-0b6575ee0586f6181fa83088`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.cpp#L41">Original source, line 41</a>

Enclosing declaration: [StaticCollidable::InsertInBox](StaticCollidable.cpp.md#s-01a15ab3b0d195ec08e8ce5d)

```cpp
Box *box
```

```json
{
  "type": "Box"
}
```

<a id="s-106b59cd9a170fb474411ca6"></a>

## StaticCollidable::GetInflatedRadius

**method** · `s-106b59cd9a170fb474411ca6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.cpp#L50">Original source, line 50</a>

```cpp
double StaticCollidable::GetInflatedRadius(double dt)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "dt",
      "spelling": "double dt",
      "type": "double"
    }
  ],
  "role": "definition",
  "type": "double"
}
```

<a id="s-73f4ff6d616aa779105b699e"></a>

## dt

**parameter** · `s-73f4ff6d616aa779105b699e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.cpp#L50">Original source, line 50</a>

Enclosing declaration: [StaticCollidable::GetInflatedRadius](StaticCollidable.cpp.md#s-106b59cd9a170fb474411ca6)

```cpp
double dt
```

```json
{
  "type": "double"
}
```

<a id="s-708ec62ca66ccbaa36de38e2"></a>

## StaticCollidableSortComparer::operator \(\)

**operator** · `s-708ec62ca66ccbaa36de38e2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.cpp#L55">Original source, line 55</a>

```cpp
bool StaticCollidableSortComparer::operator () (const StaticCollidable* x, const StaticCollidable* y) const
```

```json
{
  "callable_suffix": "const",
  "parameters": [
    {
      "default": "",
      "name": "x",
      "spelling": "const StaticCollidable* x",
      "type": "const StaticCollidable*"
    },
    {
      "default": "",
      "name": "y",
      "spelling": "const StaticCollidable* y",
      "type": "const StaticCollidable*"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-afcba2887056b1012d5365bb"></a>

## x

**parameter** · `s-afcba2887056b1012d5365bb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.cpp#L55">Original source, line 55</a>

Enclosing declaration: [StaticCollidableSortComparer::operator \(\)](StaticCollidable.cpp.md#s-708ec62ca66ccbaa36de38e2)

```cpp
const StaticCollidable* x
```

```json
{
  "type": "StaticCollidable"
}
```

<a id="s-3ddbc9fd626747101b7c0438"></a>

## y

**parameter** · `s-3ddbc9fd626747101b7c0438`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.cpp#L55">Original source, line 55</a>

Enclosing declaration: [StaticCollidableSortComparer::operator \(\)](StaticCollidable.cpp.md#s-708ec62ca66ccbaa36de38e2)

```cpp
const StaticCollidable* y
```

```json
{
  "type": "StaticCollidable"
}
```
