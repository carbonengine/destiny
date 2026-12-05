# src/SortedSets.h

Source SHA-256: `8d1482f2204b28d7bc16827b460432708d0ef4e36eb95faeae37c88618326cfc`

[Catalog](../../index.md)

<a id="s-c290dcbc5949995dc16c5ff2"></a>

## DST\_SORTEDSETS\_H

**macro\_definition** · `s-c290dcbc5949995dc16c5ff2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L4">Original source, line 4</a>

```cpp
#define DST_SORTEDSETS_H
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-841e963b9f7423a8f494e856"></a>

## \<set\>

**include** · `s-841e963b9f7423a8f494e856`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L6">Original source, line 6</a>

```cpp
#include <set>
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-31073f076a92852fe0dcba82"></a>

## Box

**class** · `s-31073f076a92852fe0dcba82`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L8">Original source, line 8</a>

```cpp
class Box
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "class_specifier"
}
```

<a id="s-3606f313179b5c84d3cac437"></a>

## Ball

**class** · `s-3606f313179b5c84d3cac437`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L9">Original source, line 9</a>

```cpp
class Ball
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "class_specifier"
}
```

<a id="s-d8c0679d9480575f7ca3f48f"></a>

## StaticCollidable

**class** · `s-d8c0679d9480575f7ca3f48f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L10">Original source, line 10</a>

```cpp
class StaticCollidable
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "class_specifier"
}
```

<a id="s-32d832bc0ea6b27f58da81d2"></a>

## BoxSortComparer

**class** · `s-32d832bc0ea6b27f58da81d2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L12">Original source, line 12</a>

```cpp
class BoxSortComparer
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-3bd64c3305a99bdf1444d761"></a>

## operator \(\)

**operator** · `s-3bd64c3305a99bdf1444d761`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L15">Original source, line 15</a>

Enclosing declaration: [BoxSortComparer](SortedSets.h.md#s-32d832bc0ea6b27f58da81d2)

```cpp
bool operator () (const Box* x, const Box* y) const;
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "x",
      "spelling": "const Box* x",
      "type": "const Box*"
    },
    {
      "default": "",
      "name": "y",
      "spelling": "const Box* y",
      "type": "const Box*"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-9e5106cd275b18167bc4695d"></a>

## x

**parameter** · `s-9e5106cd275b18167bc4695d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L15">Original source, line 15</a>

Enclosing declaration: [BoxSortComparer::operator \(\)](SortedSets.h.md#s-3bd64c3305a99bdf1444d761)

```cpp
const Box* x
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-8cd5bd05edb710babc95bfe9"></a>

## y

**parameter** · `s-8cd5bd05edb710babc95bfe9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L15">Original source, line 15</a>

Enclosing declaration: [BoxSortComparer::operator \(\)](SortedSets.h.md#s-3bd64c3305a99bdf1444d761)

```cpp
const Box* y
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-49f0dbd1a1e1c6c01ee31ec2"></a>

## SortedSetOfBoxes

**typedef** · `s-49f0dbd1a1e1c6c01ee31ec2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L17">Original source, line 17</a>

```cpp
typedef std::set<Box*, BoxSortComparer> SortedSetOfBoxes;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::set<Box*, BoxSortComparer>"
}
```

<a id="s-c6f5d571b38635884b448c05"></a>

## BallSortComparer

**class** · `s-c6f5d571b38635884b448c05`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L19">Original source, line 19</a>

```cpp
class BallSortComparer
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-1313041053f02c6a6ab21e88"></a>

## operator \(\)

**operator** · `s-1313041053f02c6a6ab21e88`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L22">Original source, line 22</a>

Enclosing declaration: [BallSortComparer](SortedSets.h.md#s-c6f5d571b38635884b448c05)

```cpp
bool operator () (const Ball* x, const Ball* y) const;
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "x",
      "spelling": "const Ball* x",
      "type": "const Ball*"
    },
    {
      "default": "",
      "name": "y",
      "spelling": "const Ball* y",
      "type": "const Ball*"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-6a2a7b26c6a257baa4e2bf1c"></a>

## x

**parameter** · `s-6a2a7b26c6a257baa4e2bf1c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L22">Original source, line 22</a>

Enclosing declaration: [BallSortComparer::operator \(\)](SortedSets.h.md#s-1313041053f02c6a6ab21e88)

```cpp
const Ball* x
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Ball"
}
```

<a id="s-a0a129dd9c8f588aabd23f57"></a>

## y

**parameter** · `s-a0a129dd9c8f588aabd23f57`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L22">Original source, line 22</a>

Enclosing declaration: [BallSortComparer::operator \(\)](SortedSets.h.md#s-1313041053f02c6a6ab21e88)

```cpp
const Ball* y
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Ball"
}
```

<a id="s-fa40fc3482f68ad1f748e111"></a>

## SortedSetOfBalls

**typedef** · `s-fa40fc3482f68ad1f748e111`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L24">Original source, line 24</a>

```cpp
typedef std::set<Ball*, BallSortComparer> SortedSetOfBalls;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::set<Ball*, BallSortComparer>"
}
```

<a id="s-1cb465a47f3209652f49687c"></a>

## StaticCollidableSortComparer

**class** · `s-1cb465a47f3209652f49687c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L26">Original source, line 26</a>

```cpp
class StaticCollidableSortComparer
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-e657695df62389f2159b2404"></a>

## operator \(\)

**operator** · `s-e657695df62389f2159b2404`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L29">Original source, line 29</a>

Enclosing declaration: [StaticCollidableSortComparer](SortedSets.h.md#s-1cb465a47f3209652f49687c)

```cpp
bool operator () (const StaticCollidable* x, const StaticCollidable* y) const;
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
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
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-79c8d1df67ec3f5b0b29003a"></a>

## x

**parameter** · `s-79c8d1df67ec3f5b0b29003a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L29">Original source, line 29</a>

Enclosing declaration: [StaticCollidableSortComparer::operator \(\)](SortedSets.h.md#s-e657695df62389f2159b2404)

```cpp
const StaticCollidable* x
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "StaticCollidable"
}
```

<a id="s-f58b0bde39e5c287e1920f40"></a>

## y

**parameter** · `s-f58b0bde39e5c287e1920f40`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L29">Original source, line 29</a>

Enclosing declaration: [StaticCollidableSortComparer::operator \(\)](SortedSets.h.md#s-e657695df62389f2159b2404)

```cpp
const StaticCollidable* y
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "StaticCollidable"
}
```

<a id="s-c03bf2698902fa9831303614"></a>

## SortedSetOfStaticCollidables

**typedef** · `s-c03bf2698902fa9831303614`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/SortedSets.h#L31">Original source, line 31</a>

```cpp
typedef std::set<StaticCollidable*, StaticCollidableSortComparer> SortedSetOfStaticCollidables;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_SORTEDSETS_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::set<StaticCollidable*, StaticCollidableSortComparer>"
}
```
