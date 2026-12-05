# src/Box.h

Source SHA-256: `c12df62ee09a04437da7edb073cd86c71d67d4d3863c26fc103117f6ce97cecd`

[Catalog](../../index.md)

<a id="s-5e11ee853ebcb20403feff35"></a>

## DST\_BOX\_H

**macro\_definition** · `s-5e11ee853ebcb20403feff35`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L4">Original source, line 4</a>

```cpp
#define DST_BOX_H
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-76da55f460823bfa193642fd"></a>

## "Partition.h"

**include** · `s-76da55f460823bfa193642fd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L6">Original source, line 6</a>

```cpp
#include "Partition.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-315136d872b766d3aa3c0dd9"></a>

## "Vector3d.h"

**include** · `s-315136d872b766d3aa3c0dd9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L7">Original source, line 7</a>

```cpp
#include "Vector3d.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-aa6c16fe84fb71960b0fecdf"></a>

## "SortedSets.h"

**include** · `s-aa6c16fe84fb71960b0fecdf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L8">Original source, line 8</a>

```cpp
#include "SortedSets.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-9631029b420e54b93346f79e"></a>

## Ball

**class** · `s-9631029b420e54b93346f79e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L10">Original source, line 10</a>

```cpp
class Ball
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "class_specifier"
}
```

<a id="s-65a89a08c7a49748ef19904f"></a>

## Box

**class** · `s-65a89a08c7a49748ef19904f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L12">Original source, line 12</a>

```cpp
class Box
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-9584a2815f792869a6e2c52c"></a>

## Partition

**friend** · `s-9584a2815f792869a6e2c52c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L14">Original source, line 14</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
friend class Partition;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-5bc962a84467468e78e96a7a"></a>

## Box

**constructor** · `s-5bc962a84467468e78e96a7a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L16">Original source, line 16</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
Box( int64_t i,  int64_t j,  int64_t k, long level,Partition *p);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "i",
      "spelling": "int64_t i",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "j",
      "spelling": "int64_t j",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "k",
      "spelling": "int64_t k",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "level",
      "spelling": "long level",
      "type": "long"
    },
    {
      "default": "",
      "name": "p",
      "spelling": "Partition *p",
      "type": "Partition *"
    }
  ],
  "role": "declaration"
}
```

<a id="s-d77ea6133afdaf91f412a40c"></a>

## i

**parameter** · `s-d77ea6133afdaf91f412a40c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L16">Original source, line 16</a>

Enclosing declaration: [Box::Box](Box.h.md#s-5bc962a84467468e78e96a7a)

```cpp
int64_t i
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-3c4426a7993f449c2dbbd867"></a>

## j

**parameter** · `s-3c4426a7993f449c2dbbd867`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L16">Original source, line 16</a>

Enclosing declaration: [Box::Box](Box.h.md#s-5bc962a84467468e78e96a7a)

```cpp
int64_t j
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-16a3cf1805cf6b8c5a431b3a"></a>

## k

**parameter** · `s-16a3cf1805cf6b8c5a431b3a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L16">Original source, line 16</a>

Enclosing declaration: [Box::Box](Box.h.md#s-5bc962a84467468e78e96a7a)

```cpp
int64_t k
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-9995a3d23dd0b7338ecdc232"></a>

## level

**parameter** · `s-9995a3d23dd0b7338ecdc232`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L16">Original source, line 16</a>

Enclosing declaration: [Box::Box](Box.h.md#s-5bc962a84467468e78e96a7a)

```cpp
long level
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "long"
}
```

<a id="s-a84d7f5230e2cce2ee3236bb"></a>

## p

**parameter** · `s-a84d7f5230e2cce2ee3236bb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L16">Original source, line 16</a>

Enclosing declaration: [Box::Box](Box.h.md#s-5bc962a84467468e78e96a7a)

```cpp
Partition *p
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Partition"
}
```

<a id="s-96148de7ac8f0b51e5434548"></a>

## ~Box

**destructor** · `s-96148de7ac8f0b51e5434548`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L17">Original source, line 17</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
~Box();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration"
}
```

<a id="s-dad4768e0eb1eb6f0d664a4a"></a>

## RemoveChildren

**method** · `s-dad4768e0eb1eb6f0d664a4a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L19">Original source, line 19</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
void RemoveChildren(Box *box);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "box",
      "spelling": "Box *box",
      "type": "Box *"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-13fe80257880e98ef9ffaf8f"></a>

## box

**parameter** · `s-13fe80257880e98ef9ffaf8f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L19">Original source, line 19</a>

Enclosing declaration: [Box::RemoveChildren](Box.h.md#s-dad4768e0eb1eb6f0d664a4a)

```cpp
Box *box
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-9f90a08f4d90458a19be7769"></a>

## AddChildren

**method** · `s-9f90a08f4d90458a19be7769`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L20">Original source, line 20</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
void AddChildren(Box *box);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "box",
      "spelling": "Box *box",
      "type": "Box *"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-98b36d58938db8d4946356f4"></a>

## box

**parameter** · `s-98b36d58938db8d4946356f4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L20">Original source, line 20</a>

Enclosing declaration: [Box::AddChildren](Box.h.md#s-9f90a08f4d90458a19be7769)

```cpp
Box *box
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-b82a411747b0ff2b4211ac42"></a>

## RemoveBall

**method** · `s-b82a411747b0ff2b4211ac42`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L21">Original source, line 21</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
void RemoveBall(Ball *ball);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "ball",
      "spelling": "Ball *ball",
      "type": "Ball *"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-81acbb976c10688d012c205b"></a>

## ball

**parameter** · `s-81acbb976c10688d012c205b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L21">Original source, line 21</a>

Enclosing declaration: [Box::RemoveBall](Box.h.md#s-b82a411747b0ff2b4211ac42)

```cpp
Ball *ball
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Ball"
}
```

<a id="s-51157007af3c9a9a4f8d205f"></a>

## RemoveStaticCollidable

**method** · `s-51157007af3c9a9a4f8d205f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L22">Original source, line 22</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
void RemoveStaticCollidable(StaticCollidable *collidable);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "collidable",
      "spelling": "StaticCollidable *collidable",
      "type": "StaticCollidable *"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-a3511ee7010a00258cd7faff"></a>

## collidable

**parameter** · `s-a3511ee7010a00258cd7faff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L22">Original source, line 22</a>

Enclosing declaration: [Box::RemoveStaticCollidable](Box.h.md#s-51157007af3c9a9a4f8d205f)

```cpp
StaticCollidable *collidable
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "StaticCollidable"
}
```

<a id="s-850a2ef1a7b9595c013d8116"></a>

## AddBall

**method** · `s-850a2ef1a7b9595c013d8116`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L23">Original source, line 23</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
void AddBall(Ball *ball);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "ball",
      "spelling": "Ball *ball",
      "type": "Ball *"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-4b3f804ee727ee91fee6f4f6"></a>

## ball

**parameter** · `s-4b3f804ee727ee91fee6f4f6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L23">Original source, line 23</a>

Enclosing declaration: [Box::AddBall](Box.h.md#s-850a2ef1a7b9595c013d8116)

```cpp
Ball *ball
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Ball"
}
```

<a id="s-dd22f3b5631a87c35d3c1120"></a>

## AddStaticCollidable

**method** · `s-dd22f3b5631a87c35d3c1120`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L24">Original source, line 24</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
void AddStaticCollidable(StaticCollidable* collidable);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "collidable",
      "spelling": "StaticCollidable* collidable",
      "type": "StaticCollidable*"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-6d2d07264d856278e8942026"></a>

## collidable

**parameter** · `s-6d2d07264d856278e8942026`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L24">Original source, line 24</a>

Enclosing declaration: [Box::AddStaticCollidable](Box.h.md#s-dd22f3b5631a87c35d3c1120)

```cpp
StaticCollidable* collidable
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "StaticCollidable"
}
```

<a id="s-19aa0a873e874f1f3c6222b0"></a>

## Traverse

**method** · `s-19aa0a873e874f1f3c6222b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L25">Original source, line 25</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
void Traverse(long seed);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "seed",
      "spelling": "long seed",
      "type": "long"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-8d60b8e8dcd17ecd9de634b9"></a>

## seed

**parameter** · `s-8d60b8e8dcd17ecd9de634b9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L25">Original source, line 25</a>

Enclosing declaration: [Box::Traverse](Box.h.md#s-19aa0a873e874f1f3c6222b0)

```cpp
long seed
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "long"
}
```

<a id="s-e5a6b7ae13026f2b5d7c1276"></a>

## NearbyBubbles

**method** · `s-e5a6b7ae13026f2b5d7c1276`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L26">Original source, line 26</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
long NearbyBubbles();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "long"
}
```

<a id="s-600a5c386e1b862b4517f214"></a>

## SetObject

**method** · `s-600a5c386e1b862b4517f214`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L27">Original source, line 27</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
void SetObject(PyObject *object);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "object",
      "spelling": "PyObject *object",
      "type": "PyObject *"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-2ce27c1f0599c9fb79a89c1c"></a>

## object

**parameter** · `s-2ce27c1f0599c9fb79a89c1c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L27">Original source, line 27</a>

Enclosing declaration: [Box::SetObject](Box.h.md#s-600a5c386e1b862b4517f214)

```cpp
PyObject *object
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "PyObject"
}
```

<a id="s-0121adf0f3c33f2aa528d852"></a>

## operator ==

**operator** · `s-0121adf0f3c33f2aa528d852`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L28">Original source, line 28</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
bool operator == ( const Box& v) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "v",
      "spelling": "const Box& v",
      "type": "const Box&"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-49f56110b40385b8131265a3"></a>

## v

**parameter** · `s-49f56110b40385b8131265a3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L28">Original source, line 28</a>

Enclosing declaration: [Box::operator ==](Box.h.md#s-0121adf0f3c33f2aa528d852)

```cpp
const Box& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-6d01ca45509b27f1d0fae667"></a>

## SetParent

**method** · `s-6d01ca45509b27f1d0fae667`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L30">Original source, line 30</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
void SetParent();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-ac1222c795fbe0fba2487b02"></a>

## lo

**field** · `s-ac1222c795fbe0fba2487b02`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L33">Original source, line 33</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
Vector3d lo;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// Bouding vectors of this box
```

<a id="s-af75787fe0dc21d234649ba5"></a>

## hi

**field** · `s-af75787fe0dc21d234649ba5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L34">Original source, line 34</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
Vector3d hi;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-8b51092c4aa68523cb4b4975"></a>

## mKey

**field** · `s-8b51092c4aa68523cb4b4975`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L37">Original source, line 37</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
Key mKey;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Key"
}
```

```text
// key into map of box
```

<a id="s-669febb1b988c1e5aea7a81a"></a>

## balls

**field** · `s-669febb1b988c1e5aea7a81a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L40">Original source, line 40</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
SortedSetOfBalls balls;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "SortedSetOfBalls"
}
```

```text
// balls contained in this box at this level
```

<a id="s-ef96637ea1ad5b88cca5e401"></a>

## mStaticCollidables

**field** · `s-ef96637ea1ad5b88cca5e401`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L43">Original source, line 43</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
SortedSetOfStaticCollidables mStaticCollidables;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "SortedSetOfStaticCollidables"
}
```

```text
// Static collidable objects contained in this box at this level
```

<a id="s-1021f858882320a4f79b3401"></a>

## mChildren

**field** · `s-1021f858882320a4f79b3401`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L46">Original source, line 46</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
SortedSetOfBoxes mChildren;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "SortedSetOfBoxes"
}
```

```text
// Boxes underneath this one in the partition
```

<a id="s-baf4faa444e660e6135fb879"></a>

## mParent

**field** · `s-baf4faa444e660e6135fb879`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L49">Original source, line 49</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
Box *mParent;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Box"
}
```

```text
// my parent in the partition hierarchy
```

<a id="s-b7b3c962e9f8f1e3dd0dc1fe"></a>

## mObject

**field** · `s-b7b3c962e9f8f1e3dd0dc1fe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L52">Original source, line 52</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
PyObject *mObject;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Generic python pointer
```

<a id="s-2dc6c03acce33ddd65d777fe"></a>

## mPartition

**field** · `s-2dc6c03acce33ddd65d777fe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L55">Original source, line 55</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
Partition *mPartition;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Partition"
}
```

<a id="s-569e0ad2504f82c6a628fec3"></a>

## mLevel

**field** · `s-569e0ad2504f82c6a628fec3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L59">Original source, line 59</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
long mLevel;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "long"
}
```

```text
// my own level
```

<a id="s-5fe8a7939779b674f62ca67d"></a>

## mBubble

**field** · `s-5fe8a7939779b674f62ca67d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L62">Original source, line 62</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
long mBubble;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "long"
}
```

```text
// Traversal flag used to divide partition into bubbles
```

<a id="s-26d5bb40cae5d5b397cb9049"></a>

## mHandled

**field** · `s-26d5bb40cae5d5b397cb9049`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L65">Original source, line 65</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
bool mHandled;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "bool"
}
```

```text
// Flag used for optimization when finding nearby balls
```

<a id="s-acf4385e274a63c40e474d62"></a>

## ReleaseBox

**method** · `s-acf4385e274a63c40e474d62`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.h#L69">Original source, line 69</a>

Enclosing declaration: [Box](Box.h.md#s-65a89a08c7a49748ef19904f)

```cpp
void ReleaseBox();
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef DST_BOX_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

```text
//Release the box from its partition allocator, whence it came
```
