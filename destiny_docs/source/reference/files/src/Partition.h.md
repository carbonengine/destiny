# src/Partition.h

Source SHA-256: `31bfaf15eedd3f5bf73d7f661376a06b363457c0b045f38e35517260bdc68398`

[Catalog](../../index.md)

<a id="s-7c1d45c3f3bceba5eeb3ec86"></a>

## DST\_PARTITION\_H

**macro\_definition** · `s-7c1d45c3f3bceba5eeb3ec86`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L4">Original source, line 4</a>

```cpp
#define DST_PARTITION_H
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-a7d5ea7c49e5ca4ae5860feb"></a>

## \<unordered\_map\>

**include** · `s-a7d5ea7c49e5ca4ae5860feb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L6">Original source, line 6</a>

```cpp
#include <unordered_map>
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-5f01ff570148c12e76d5bd3b"></a>

## \<vector\>

**include** · `s-5f01ff570148c12e76d5bd3b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L7">Original source, line 7</a>

```cpp
#include <vector>
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-a48f60ce275c1688254f91f7"></a>

## \<unordered\_set\>

**include** · `s-a48f60ce275c1688254f91f7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L8">Original source, line 8</a>

```cpp
#include <unordered_set>
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-f9440701b907134cbee873ab"></a>

## \<iterator\>

**include** · `s-f9440701b907134cbee873ab`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L9">Original source, line 9</a>

```cpp
#include <iterator>
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-18024998928d7430fb4e1c66"></a>

## "SortedSets.h"

**include** · `s-18024998928d7430fb4e1c66`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L11">Original source, line 11</a>

```cpp
#include "SortedSets.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-0dc3863749907b4b608b244c"></a>

## Vector3d

**struct** · `s-0dc3863749907b4b608b244c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L13">Original source, line 13</a>

```cpp
struct Vector3d
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "struct_specifier"
}
```

<a id="s-125eba8d83ecaedd6fdb8e1f"></a>

## Box

**class** · `s-125eba8d83ecaedd6fdb8e1f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L36">Original source, line 36</a>

```cpp
class Box
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "class_specifier"
}
```

```text
/*------------------------------------------------------------------------
   A Box is the building elment of a space Partition. Basically all
   of space is partitioned into a hierarchical collection of boxes.
   Each box maintains a list of Balls that intersect it.

   The partition keeps only tracks of hierarchies in which there are some
   balls, so its mostly empty space, as it should be.

   The partitition is built in the following manner:

   Space is covered by boxes and sub-boxes contained in them. The subdivision
   of space has a lower bound, which defines the maximum number of boxes
   in each space dimension for that level. We define this level with the
   2 exponent of the number of boxes and call 'mFineLevel'. The number of boxes
   in each dimension af that level is thus given by 2^mFineLevel. The set of
   boxes are centered divided equally around zero.

   On top of this fine grid, we define a number of coarser grids, that wholly
   contain the grid underneath. The subdivision exponent is defined by the
   variable 'mGridBase'. The number of division between level i and i+1
------------------------------------------------------------------------*/
```

<a id="s-0264cda2df4ae79f72959c29"></a>

## Ball

**class** · `s-0264cda2df4ae79f72959c29`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L37">Original source, line 37</a>

```cpp
class Ball
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "class_specifier"
}
```

<a id="s-14ec9e3e62ca9674bc3079bf"></a>

## StaticCollidable

**class** · `s-14ec9e3e62ca9674bc3079bf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L38">Original source, line 38</a>

```cpp
class StaticCollidable
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "class_specifier"
}
```

<a id="s-11d54d8c1369ce04d9b87d24"></a>

## Key

**class** · `s-11d54d8c1369ce04d9b87d24`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L39">Original source, line 39</a>

```cpp
class Key
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "class_specifier"
}
```

<a id="s-991f26730b11457d89c4af84"></a>

## ID

**typedef** · `s-991f26730b11457d89c4af84`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L41">Original source, line 41</a>

```cpp
typedef int64_t ID;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-338051ef8c149eabcdb1784a"></a>

## DictOfBalls

**typedef** · `s-338051ef8c149eabcdb1784a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L42">Original source, line 42</a>

```cpp
typedef std::unordered_map<ID, Ball *> DictOfBalls;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::unordered_map<ID, Ball *>"
}
```

<a id="s-b5c4b15019fd90850910480a"></a>

## VectorOfBalls

**typedef** · `s-b5c4b15019fd90850910480a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L43">Original source, line 43</a>

```cpp
typedef std::vector<Ball *> VectorOfBalls;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::vector<Ball *>"
}
```

<a id="s-4a3ed13f31fee5ca1d05b8ae"></a>

## VectorOfStaticCollidables

**typedef** · `s-4a3ed13f31fee5ca1d05b8ae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L44">Original source, line 44</a>

```cpp
typedef std::vector<StaticCollidable *> VectorOfStaticCollidables;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::vector<StaticCollidable *>"
}
```

<a id="s-007bb5cc4ec6f0aa2712d68a"></a>

## DictEntry

**typedef** · `s-007bb5cc4ec6f0aa2712d68a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L45">Original source, line 45</a>

```cpp
typedef std::pair<ID, Ball*> DictEntry;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::pair<ID, Ball*>"
}
```

<a id="s-e40ed0eeb91143f97308a1ef"></a>

## VectorOfBoxes

**typedef** · `s-e40ed0eeb91143f97308a1ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L46">Original source, line 46</a>

```cpp
typedef std::vector<Box *> VectorOfBoxes;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::vector<Box *>"
}
```

<a id="s-3a5dee944bb2b20d2e548bd7"></a>

## BoxVectorInsertor

**typedef** · `s-3a5dee944bb2b20d2e548bd7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L47">Original source, line 47</a>

```cpp
typedef std::back_insert_iterator< VectorOfBoxes > BoxVectorInsertor;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::back_insert_iterator< VectorOfBoxes >"
}
```

<a id="s-5264735caade39f8b3b270d2"></a>

## Partition

**class** · `s-5264735caade39f8b3b270d2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L49">Original source, line 49</a>

```cpp
class Partition
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "class_specifier"
}
```

<a id="s-9aecc0a1162da1b2afec3d06"></a>

## BoxAllocator

**class** · `s-9aecc0a1162da1b2afec3d06`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L50">Original source, line 50</a>

```cpp
class BoxAllocator
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-fce558acfc592ba01aecfb20"></a>

## BoxAllocator

**constructor** · `s-fce558acfc592ba01aecfb20`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L53">Original source, line 53</a>

Enclosing declaration: [BoxAllocator](Partition.h.md#s-9aecc0a1162da1b2afec3d06)

```cpp
BoxAllocator();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration"
}
```

<a id="s-819a563f641bc3517dcaf460"></a>

## ~BoxAllocator

**destructor** · `s-819a563f641bc3517dcaf460`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L55">Original source, line 55</a>

Enclosing declaration: [BoxAllocator](Partition.h.md#s-9aecc0a1162da1b2afec3d06)

```cpp
~BoxAllocator();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration"
}
```

<a id="s-62a834b9c95be7dd479025f0"></a>

## GetNewBox

**method** · `s-62a834b9c95be7dd479025f0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L57">Original source, line 57</a>

Enclosing declaration: [BoxAllocator](Partition.h.md#s-9aecc0a1162da1b2afec3d06)

```cpp
Box *GetNewBox(int64_t i,  int64_t j,  int64_t k, long level, Partition *p);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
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
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-7b0360b3a16091227341f892"></a>

## i

**parameter** · `s-7b0360b3a16091227341f892`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L57">Original source, line 57</a>

Enclosing declaration: [BoxAllocator::GetNewBox](Partition.h.md#s-62a834b9c95be7dd479025f0)

```cpp
int64_t i
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-d90b9a88f1c394e7ebb25095"></a>

## j

**parameter** · `s-d90b9a88f1c394e7ebb25095`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L57">Original source, line 57</a>

Enclosing declaration: [BoxAllocator::GetNewBox](Partition.h.md#s-62a834b9c95be7dd479025f0)

```cpp
int64_t j
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-4dcc41a35f49bd3089619c9e"></a>

## k

**parameter** · `s-4dcc41a35f49bd3089619c9e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L57">Original source, line 57</a>

Enclosing declaration: [BoxAllocator::GetNewBox](Partition.h.md#s-62a834b9c95be7dd479025f0)

```cpp
int64_t k
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-68648fc351dd4b98c79290dd"></a>

## level

**parameter** · `s-68648fc351dd4b98c79290dd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L57">Original source, line 57</a>

Enclosing declaration: [BoxAllocator::GetNewBox](Partition.h.md#s-62a834b9c95be7dd479025f0)

```cpp
long level
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "long"
}
```

<a id="s-e14844c8450975464bdc071f"></a>

## p

**parameter** · `s-e14844c8450975464bdc071f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L57">Original source, line 57</a>

Enclosing declaration: [BoxAllocator::GetNewBox](Partition.h.md#s-62a834b9c95be7dd479025f0)

```cpp
Partition *p
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Partition"
}
```

<a id="s-8a010e8496d87c9f561374b5"></a>

## ReleaseBox

**method** · `s-8a010e8496d87c9f561374b5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L59">Original source, line 59</a>

Enclosing declaration: [BoxAllocator](Partition.h.md#s-9aecc0a1162da1b2afec3d06)

```cpp
void ReleaseBox(Box *box);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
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

<a id="s-1b53f911b00ad07d9da8646c"></a>

## box

**parameter** · `s-1b53f911b00ad07d9da8646c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L59">Original source, line 59</a>

Enclosing declaration: [BoxAllocator::ReleaseBox](Partition.h.md#s-8a010e8496d87c9f561374b5)

```cpp
Box *box
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-8958c974ddc62fb380a44cf7"></a>

## chunkSize

**field** · `s-8958c974ddc62fb380a44cf7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L62">Original source, line 62</a>

Enclosing declaration: [BoxAllocator](Partition.h.md#s-9aecc0a1162da1b2afec3d06)

```cpp
unsigned chunkSize;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "unsigned"
}
```

<a id="s-cd63d3602c66fe9c0d89d9a5"></a>

## freeBoxes

**field** · `s-cd63d3602c66fe9c0d89d9a5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L63">Original source, line 63</a>

Enclosing declaration: [BoxAllocator](Partition.h.md#s-9aecc0a1162da1b2afec3d06)

```cpp
std::vector<void *> freeBoxes;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::vector<void *>"
}
```

<a id="s-0a15a5aacc20180f6b8ee482"></a>

## Key

**class** · `s-0a15a5aacc20180f6b8ee482`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L66">Original source, line 66</a>

```cpp
class Key
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-32fe6ee66dbf7cfc9e3dd73a"></a>

## Key

**constructor** · `s-32fe6ee66dbf7cfc9e3dd73a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L69">Original source, line 69</a>

Enclosing declaration: [Key](Partition.h.md#s-0a15a5aacc20180f6b8ee482)

```cpp
Key():ix(0),iy(0),iz(0),n(0)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition"
}
```

<a id="s-94b0d343029d346db74b0cd9"></a>

## Key

**constructor** · `s-94b0d343029d346db74b0cd9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L70">Original source, line 70</a>

Enclosing declaration: [Key](Partition.h.md#s-0a15a5aacc20180f6b8ee482)

```cpp
Key(int64_t i,int64_t j,int64_t k,int64_t N):ix(i),iy(j),iz(k),n(N)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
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
      "name": "N",
      "spelling": "int64_t N",
      "type": "int64_t"
    }
  ],
  "role": "definition"
}
```

<a id="s-ccc92aa144b2f802049d522e"></a>

## i

**parameter** · `s-ccc92aa144b2f802049d522e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L70">Original source, line 70</a>

Enclosing declaration: [Key::Key](Partition.h.md#s-94b0d343029d346db74b0cd9)

```cpp
int64_t i
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-34ff24184ddf4066ed66e10a"></a>

## j

**parameter** · `s-34ff24184ddf4066ed66e10a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L70">Original source, line 70</a>

Enclosing declaration: [Key::Key](Partition.h.md#s-94b0d343029d346db74b0cd9)

```cpp
int64_t j
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-cdf1cd00e0faa34216b9b584"></a>

## k

**parameter** · `s-cdf1cd00e0faa34216b9b584`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L70">Original source, line 70</a>

Enclosing declaration: [Key::Key](Partition.h.md#s-94b0d343029d346db74b0cd9)

```cpp
int64_t k
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-4361c42315d6a9ca4c29b32d"></a>

## N

**parameter** · `s-4361c42315d6a9ca4c29b32d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L70">Original source, line 70</a>

Enclosing declaration: [Key::Key](Partition.h.md#s-94b0d343029d346db74b0cd9)

```cpp
int64_t N
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-02b3e933b559fb01c393e0dc"></a>

## operator ==

**operator** · `s-02b3e933b559fb01c393e0dc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L71">Original source, line 71</a>

Enclosing declaration: [Key](Partition.h.md#s-0a15a5aacc20180f6b8ee482)

```cpp
bool operator == ( const Key& k) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "k",
      "spelling": "const Key& k",
      "type": "const Key&"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-c3fe9a5bd901b01c9fc7a099"></a>

## k

**parameter** · `s-c3fe9a5bd901b01c9fc7a099`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L71">Original source, line 71</a>

Enclosing declaration: [Key::operator ==](Partition.h.md#s-02b3e933b559fb01c393e0dc)

```cpp
const Key& k
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Key"
}
```

<a id="s-7fc13b11ad2c93b2424f6d38"></a>

## operator \<

**operator** · `s-7fc13b11ad2c93b2424f6d38`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L73">Original source, line 73</a>

Enclosing declaration: [Key](Partition.h.md#s-0a15a5aacc20180f6b8ee482)

```cpp
bool operator < (const Key& k) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "k",
      "spelling": "const Key& k",
      "type": "const Key&"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "bool"
}
```

```text
//less than operator
```

<a id="s-43a086c6a479b48789b3b443"></a>

## k

**parameter** · `s-43a086c6a479b48789b3b443`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L73">Original source, line 73</a>

Enclosing declaration: [Key::operator \<](Partition.h.md#s-7fc13b11ad2c93b2424f6d38)

```cpp
const Key& k
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Key"
}
```

<a id="s-9e812074d2611a7b6b17a2ef"></a>

## ix

**field** · `s-9e812074d2611a7b6b17a2ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L82">Original source, line 82</a>

Enclosing declaration: [Key](Partition.h.md#s-0a15a5aacc20180f6b8ee482)

```cpp
int64_t ix;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-1f036e21fe89418a84e2549d"></a>

## iy

**field** · `s-1f036e21fe89418a84e2549d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L83">Original source, line 83</a>

Enclosing declaration: [Key](Partition.h.md#s-0a15a5aacc20180f6b8ee482)

```cpp
int64_t iy;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-fb62a7a93e4929c7e279d43d"></a>

## iz

**field** · `s-fb62a7a93e4929c7e279d43d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L84">Original source, line 84</a>

Enclosing declaration: [Key](Partition.h.md#s-0a15a5aacc20180f6b8ee482)

```cpp
int64_t iz;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-9b69a37986ce782303f8816b"></a>

## n

**field** · `s-9b69a37986ce782303f8816b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L85">Original source, line 85</a>

Enclosing declaration: [Key](Partition.h.md#s-0a15a5aacc20180f6b8ee482)

```cpp
int64_t n;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-b52fbff69cbd3ee108dbe7ff"></a>

## Clamp

**method** · `s-b52fbff69cbd3ee108dbe7ff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L87">Original source, line 87</a>

Enclosing declaration: [Key](Partition.h.md#s-0a15a5aacc20180f6b8ee482)

```cpp
void Clamp()
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-65d9056b343da4a03f91a0e6"></a>

## KeyHash

**struct** · `s-65d9056b343da4a03f91a0e6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L104">Original source, line 104</a>

```cpp
struct KeyHash
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "struct_specifier"
}
```

<a id="s-01678b074cfa0f069ca9ffd4"></a>

## operator\(\)

**operator** · `s-01678b074cfa0f069ca9ffd4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L106">Original source, line 106</a>

Enclosing declaration: [KeyHash](Partition.h.md#s-65d9056b343da4a03f91a0e6)

```cpp
size_t operator()(const Key& key) const noexcept
```

```json
{
  "access": "public",
  "callable_suffix": "const noexcept",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "key",
      "spelling": "const Key& key",
      "type": "const Key&"
    }
  ],
  "qualifiers": [
    "const",
    "noexcept"
  ],
  "role": "definition",
  "type": "size_t"
}
```

<a id="s-7666a9f57534572377112fb6"></a>

## key

**parameter** · `s-7666a9f57534572377112fb6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L106">Original source, line 106</a>

Enclosing declaration: [KeyHash::operator\(\)](Partition.h.md#s-01678b074cfa0f069ca9ffd4)

```cpp
const Key& key
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Key"
}
```

<a id="s-03393a871c4f54fdd52ac123"></a>

## seed

**local** · `s-03393a871c4f54fdd52ac123`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L108">Original source, line 108</a>

Enclosing declaration: [KeyHash::operator\(\)](Partition.h.md#s-01678b074cfa0f069ca9ffd4)

```cpp
size_t seed = 0;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-f86dea678f88b51199b57983"></a>

## combine

**local** · `s-f86dea678f88b51199b57983`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L109">Original source, line 109</a>

Enclosing declaration: [KeyHash::operator\(\)](Partition.h.md#s-01678b074cfa0f069ca9ffd4)

```cpp
const auto combine = [&seed](int64_t value)
        {
            const size_t valueHash = std::hash<int64_t>{}(value);
            seed ^= valueHash + static_cast<size_t>(0x9e3779b9U) + (seed << 6) + (seed >> 2);
        };
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "[&seed](int64_t value)\n        {\n            const size_t valueHash = std::hash<int64_t>{}(value);\n            seed ^= valueHash + static_cast<size_t>(0x9e3779b9U) + (seed << 6) + (seed >> 2);\n        }",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-915d42d23aba12e7ba1e1a72"></a>

## \<lambda@109:30\>

**lambda** · `s-915d42d23aba12e7ba1e1a72`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L109">Original source, line 109</a>

Enclosing declaration: [KeyHash::operator\(\)::combine](Partition.h.md#s-f86dea678f88b51199b57983)

```cpp
[&seed](int64_t value)
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-fac842c6e1af0fed7fb8a02a"></a>

## value

**parameter** · `s-fac842c6e1af0fed7fb8a02a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L109">Original source, line 109</a>

Enclosing declaration: [KeyHash::operator\(\)::combine::\<lambda@109:30\>](Partition.h.md#s-915d42d23aba12e7ba1e1a72)

```cpp
int64_t value
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-049e05e359f30001cdeb2921"></a>

## valueHash

**local** · `s-049e05e359f30001cdeb2921`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L111">Original source, line 111</a>

Enclosing declaration: [KeyHash::operator\(\)::combine::\<lambda@109:30\>](Partition.h.md#s-915d42d23aba12e7ba1e1a72)

```cpp
const size_t valueHash = std::hash<int64_t>{}(value);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "std::hash<int64_t>{}(value)",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-4a9850345dc099112d2a6fe4"></a>

## MapOfBoxes

**typedef** · `s-4a9850345dc099112d2a6fe4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L123">Original source, line 123</a>

```cpp
typedef std::unordered_map<Key, Box*, KeyHash> MapOfBoxes;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::unordered_map<Key, Box*, KeyHash>"
}
```

<a id="s-9f646a61db5aac6499ca8dfd"></a>

## Partition

**class** · `s-9f646a61db5aac6499ca8dfd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L126">Original source, line 126</a>

```cpp
class Partition
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-0e1edd7542b18e29b5172d91"></a>

## Box

**friend** · `s-0e1edd7542b18e29b5172d91`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L128">Original source, line 128</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
friend Box;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-ff3a2ff51844e08541751e25"></a>

## Partition

**constructor** · `s-ff3a2ff51844e08541751e25`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L130">Original source, line 130</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
Partition();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration"
}
```

<a id="s-6db3273a99cb02a0c02029b5"></a>

## GetBoxKey

**method** · `s-6db3273a99cb02a0c02029b5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L133">Original source, line 133</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
void GetBoxKey(const Vector3d& pos, long level, int64_t& ix, int64_t& iy, int64_t& iz);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "pos",
      "spelling": "const Vector3d& pos",
      "type": "const Vector3d&"
    },
    {
      "default": "",
      "name": "level",
      "spelling": "long level",
      "type": "long"
    },
    {
      "default": "",
      "name": "ix",
      "spelling": "int64_t& ix",
      "type": "int64_t&"
    },
    {
      "default": "",
      "name": "iy",
      "spelling": "int64_t& iy",
      "type": "int64_t&"
    },
    {
      "default": "",
      "name": "iz",
      "spelling": "int64_t& iz",
      "type": "int64_t&"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

```text
// GetBoxKey outputs the key (ix, iy, iz) for a box at the given level which contains pos.
```

<a id="s-fc89aacdf4b9630dc096d858"></a>

## pos

**parameter** · `s-fc89aacdf4b9630dc096d858`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L133">Original source, line 133</a>

Enclosing declaration: [Partition::GetBoxKey](Partition.h.md#s-6db3273a99cb02a0c02029b5)

```cpp
const Vector3d& pos
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-1a4fd68980c33ac9a42832c9"></a>

## level

**parameter** · `s-1a4fd68980c33ac9a42832c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L133">Original source, line 133</a>

Enclosing declaration: [Partition::GetBoxKey](Partition.h.md#s-6db3273a99cb02a0c02029b5)

```cpp
long level
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "long"
}
```

<a id="s-db1788a7ce9d541f5d7d1472"></a>

## ix

**parameter** · `s-db1788a7ce9d541f5d7d1472`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L133">Original source, line 133</a>

Enclosing declaration: [Partition::GetBoxKey](Partition.h.md#s-6db3273a99cb02a0c02029b5)

```cpp
int64_t& ix
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-016e8ec97d3cdbcfa790f0bb"></a>

## iy

**parameter** · `s-016e8ec97d3cdbcfa790f0bb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L133">Original source, line 133</a>

Enclosing declaration: [Partition::GetBoxKey](Partition.h.md#s-6db3273a99cb02a0c02029b5)

```cpp
int64_t& iy
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-999f909baf843f052e180847"></a>

## iz

**parameter** · `s-999f909baf843f052e180847`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L133">Original source, line 133</a>

Enclosing declaration: [Partition::GetBoxKey](Partition.h.md#s-6db3273a99cb02a0c02029b5)

```cpp
int64_t& iz
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-7bb0cc84b05680e93500f8d2"></a>

## GetBox

**method** · `s-7bb0cc84b05680e93500f8d2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L139">Original source, line 139</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
Box* GetBox(int64_t ,  int64_t , int64_t ,  long level);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "",
      "spelling": "int64_t",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "",
      "spelling": "int64_t",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "",
      "spelling": "int64_t",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "level",
      "spelling": "long level",
      "type": "long"
    }
  ],
  "role": "declaration",
  "type": "Box"
}
```

```text
//
```

```text
// GetBox(i,j,k,l) returns a box for the given grid coordinate at the given level
```

```text
// creating one if it didn't exist
```

```text
//
```

<a id="s-c1592277113a00e4d6d74a68"></a>

## \<unnamed\>

**parameter** · `s-c1592277113a00e4d6d74a68`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L139">Original source, line 139</a>

Enclosing declaration: [Partition::GetBox](Partition.h.md#s-7bb0cc84b05680e93500f8d2)

```cpp
int64_t
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-60ff76e863e6085ec570c17f"></a>

## \<unnamed\>

**parameter** · `s-60ff76e863e6085ec570c17f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L139">Original source, line 139</a>

Enclosing declaration: [Partition::GetBox](Partition.h.md#s-7bb0cc84b05680e93500f8d2)

```cpp
int64_t
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-07ea061856b692793e514abf"></a>

## \<unnamed\>

**parameter** · `s-07ea061856b692793e514abf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L139">Original source, line 139</a>

Enclosing declaration: [Partition::GetBox](Partition.h.md#s-7bb0cc84b05680e93500f8d2)

```cpp
int64_t
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-8055ab875702e98a50401e73"></a>

## level

**parameter** · `s-8055ab875702e98a50401e73`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L139">Original source, line 139</a>

Enclosing declaration: [Partition::GetBox](Partition.h.md#s-7bb0cc84b05680e93500f8d2)

```cpp
long level
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "long"
}
```

<a id="s-130e99f49d45c9fe44306d0d"></a>

## CheckBox

**method** · `s-130e99f49d45c9fe44306d0d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L144">Original source, line 144</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
Box *CheckBox(int64_t ix, int64_t iy, int64_t iz,  long level);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "ix",
      "spelling": "int64_t ix",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "iy",
      "spelling": "int64_t iy",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "iz",
      "spelling": "int64_t iz",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "level",
      "spelling": "long level",
      "type": "long"
    }
  ],
  "role": "declaration",
  "type": "Box"
}
```

```text
//
```

```text
// CheckBox returns a box for the given grid coordinate at the given level
```

```text
// if and only if it already exists
```

```text
//
```

<a id="s-40db4de52a91c612ac41695f"></a>

## ix

**parameter** · `s-40db4de52a91c612ac41695f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L144">Original source, line 144</a>

Enclosing declaration: [Partition::CheckBox](Partition.h.md#s-130e99f49d45c9fe44306d0d)

```cpp
int64_t ix
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-ca751bb1801ff18c98827168"></a>

## iy

**parameter** · `s-ca751bb1801ff18c98827168`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L144">Original source, line 144</a>

Enclosing declaration: [Partition::CheckBox](Partition.h.md#s-130e99f49d45c9fe44306d0d)

```cpp
int64_t iy
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-2f2d71d54697e25c904404f4"></a>

## iz

**parameter** · `s-2f2d71d54697e25c904404f4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L144">Original source, line 144</a>

Enclosing declaration: [Partition::CheckBox](Partition.h.md#s-130e99f49d45c9fe44306d0d)

```cpp
int64_t iz
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-879535a5e81998f65191b088"></a>

## level

**parameter** · `s-879535a5e81998f65191b088`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L144">Original source, line 144</a>

Enclosing declaration: [Partition::CheckBox](Partition.h.md#s-130e99f49d45c9fe44306d0d)

```cpp
long level
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "long"
}
```

<a id="s-e4f6c53e0bdb5a48046bb8bf"></a>

## GetBox

**method** · `s-e4f6c53e0bdb5a48046bb8bf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L149">Original source, line 149</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
Box* GetBox(double radius, const Vector3d& pos, bool create=true);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "radius",
      "spelling": "double radius",
      "type": "double"
    },
    {
      "default": "",
      "name": "pos",
      "spelling": "const Vector3d& pos",
      "type": "const Vector3d&"
    },
    {
      "default": "true",
      "name": "create",
      "spelling": "bool create=true",
      "type": "bool"
    }
  ],
  "role": "declaration",
  "type": "Box"
}
```

```text
//
```

```text
// GetBox(r,p) returns a box for the given 3D position and the level corresponding to radius
```

```text
// creating one if it didn't exist
```

```text
//
```

<a id="s-c6ce4bcb21b893f825d3cc28"></a>

## radius

**parameter** · `s-c6ce4bcb21b893f825d3cc28`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L149">Original source, line 149</a>

Enclosing declaration: [Partition::GetBox](Partition.h.md#s-e4f6c53e0bdb5a48046bb8bf)

```cpp
double radius
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-111b13e94c8c1a5b0a369932"></a>

## pos

**parameter** · `s-111b13e94c8c1a5b0a369932`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L149">Original source, line 149</a>

Enclosing declaration: [Partition::GetBox](Partition.h.md#s-e4f6c53e0bdb5a48046bb8bf)

```cpp
const Vector3d& pos
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-e572a976394cf26e8f2782c2"></a>

## create

**parameter** · `s-e572a976394cf26e8f2782c2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L149">Original source, line 149</a>

Enclosing declaration: [Partition::GetBox](Partition.h.md#s-e4f6c53e0bdb5a48046bb8bf)

```cpp
bool create=true
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "default": "true",
  "type": "bool"
}
```

<a id="s-0501d19ca84eb9893f6bc980"></a>

## GetExistingTopBox

**method** · `s-0501d19ca84eb9893f6bc980`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L155">Original source, line 155</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
Box* GetExistingTopBox(const Vector3d& pos);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "pos",
      "spelling": "const Vector3d& pos",
      "type": "const Vector3d&"
    }
  ],
  "role": "declaration",
  "type": "Box"
}
```

```text
//
```

```text
// GetExistingTopBox(p) returns the topmost box for the given 3D position
```

```text
// if and only if it already exists
```

```text
//
```

<a id="s-3251ed3d8d6b04ba00105b62"></a>

## pos

**parameter** · `s-3251ed3d8d6b04ba00105b62`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L155">Original source, line 155</a>

Enclosing declaration: [Partition::GetExistingTopBox](Partition.h.md#s-0501d19ca84eb9893f6bc980)

```cpp
const Vector3d& pos
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-6421d72756f75850d7e09605"></a>

## GetOffsetBox

**method** · `s-6421d72756f75850d7e09605`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L161">Original source, line 161</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
Box* GetOffsetBox(Box *box,int64_t i,int64_t j,int64_t k);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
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
    },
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
    }
  ],
  "role": "declaration",
  "type": "Box"
}
```

```text
//
```

```text
// GetOffsetBox() and CheckOffsetBox() are similar to the the GetBox() and CheckBox() functions above
```

```text
// except the indices are interpreted as offsets from the box provided.
```

```text
//
```

<a id="s-7b1609686b085f53688d5ee1"></a>

## box

**parameter** · `s-7b1609686b085f53688d5ee1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L161">Original source, line 161</a>

Enclosing declaration: [Partition::GetOffsetBox](Partition.h.md#s-6421d72756f75850d7e09605)

```cpp
Box *box
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-ca00d8c2a50004991fc76583"></a>

## i

**parameter** · `s-ca00d8c2a50004991fc76583`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L161">Original source, line 161</a>

Enclosing declaration: [Partition::GetOffsetBox](Partition.h.md#s-6421d72756f75850d7e09605)

```cpp
int64_t i
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-0a84d10f60c8eaaa06a0d218"></a>

## j

**parameter** · `s-0a84d10f60c8eaaa06a0d218`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L161">Original source, line 161</a>

Enclosing declaration: [Partition::GetOffsetBox](Partition.h.md#s-6421d72756f75850d7e09605)

```cpp
int64_t j
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-5cc3a3aa25cfe07c1b180e80"></a>

## k

**parameter** · `s-5cc3a3aa25cfe07c1b180e80`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L161">Original source, line 161</a>

Enclosing declaration: [Partition::GetOffsetBox](Partition.h.md#s-6421d72756f75850d7e09605)

```cpp
int64_t k
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-5aaf9c9d8e32ffecdd4b3160"></a>

## CheckOffsetBox

**method** · `s-5aaf9c9d8e32ffecdd4b3160`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L162">Original source, line 162</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
Box* CheckOffsetBox(Box *box,int64_t i,int64_t j,int64_t k);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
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
    },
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
    }
  ],
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-7043fa9d513312ecbf81d375"></a>

## box

**parameter** · `s-7043fa9d513312ecbf81d375`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L162">Original source, line 162</a>

Enclosing declaration: [Partition::CheckOffsetBox](Partition.h.md#s-5aaf9c9d8e32ffecdd4b3160)

```cpp
Box *box
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-76a6cfba31bd2330e92fb117"></a>

## i

**parameter** · `s-76a6cfba31bd2330e92fb117`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L162">Original source, line 162</a>

Enclosing declaration: [Partition::CheckOffsetBox](Partition.h.md#s-5aaf9c9d8e32ffecdd4b3160)

```cpp
int64_t i
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-e34fa59ab56479a2374cab6d"></a>

## j

**parameter** · `s-e34fa59ab56479a2374cab6d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L162">Original source, line 162</a>

Enclosing declaration: [Partition::CheckOffsetBox](Partition.h.md#s-5aaf9c9d8e32ffecdd4b3160)

```cpp
int64_t j
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-6eff1893b846daa88d78ae27"></a>

## k

**parameter** · `s-6eff1893b846daa88d78ae27`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L162">Original source, line 162</a>

Enclosing declaration: [Partition::CheckOffsetBox](Partition.h.md#s-5aaf9c9d8e32ffecdd4b3160)

```cpp
int64_t k
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-4415f1b295cb216f55e46718"></a>

## GetBoxCenter

**method** · `s-4415f1b295cb216f55e46718`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L165">Original source, line 165</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
void GetBoxCenter(int level,  Vector3d& pos);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "level",
      "spelling": "int level",
      "type": "int"
    },
    {
      "default": "",
      "name": "pos",
      "spelling": "Vector3d& pos",
      "type": "Vector3d&"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

```text
// Returns the center of the box corresponding to given coordinate for given level
```

<a id="s-649eda178067c5135eaafad9"></a>

## level

**parameter** · `s-649eda178067c5135eaafad9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L165">Original source, line 165</a>

Enclosing declaration: [Partition::GetBoxCenter](Partition.h.md#s-4415f1b295cb216f55e46718)

```cpp
int level
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int"
}
```

<a id="s-806e8cf72518bfd06d83ff2a"></a>

## pos

**parameter** · `s-806e8cf72518bfd06d83ff2a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L165">Original source, line 165</a>

Enclosing declaration: [Partition::GetBoxCenter](Partition.h.md#s-4415f1b295cb216f55e46718)

```cpp
Vector3d& pos
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-2989ff090d898d7557b35e74"></a>

## GetSize

**method** · `s-2989ff090d898d7557b35e74`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L168">Original source, line 168</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
int GetSize();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "int"
}
```

```text
// returns the total number of boxes in the partition
```

<a id="s-ec6bbb1c90947282b79e0bfb"></a>

## GetTopmost

**method** · `s-ec6bbb1c90947282b79e0bfb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L171">Original source, line 171</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
Box* GetTopmost(Box *box);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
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
  "type": "Box"
}
```

```text
// Given a box, returns the topmost box of the partition
```

<a id="s-9708a818d74374fc200882e2"></a>

## box

**parameter** · `s-9708a818d74374fc200882e2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L171">Original source, line 171</a>

Enclosing declaration: [Partition::GetTopmost](Partition.h.md#s-ec6bbb1c90947282b79e0bfb)

```cpp
Box *box
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-56039ed97f8c983025bdd0f5"></a>

## ClearTraversalFlag

**method** · `s-56039ed97f8c983025bdd0f5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L174">Original source, line 174</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
void ClearTraversalFlag();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

```text
// Clears the traversal flag for all topmost boxes
```

<a id="s-074783922afdc2e7cb4e285b"></a>

## DumpPartition

**method** · `s-074783922afdc2e7cb4e285b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L177">Original source, line 177</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
void DumpPartition();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

```text
// Debug function that logs the current content of all partitions
```

<a id="s-151d1ced3344e1cc361ec516"></a>

## GetActiveBoxes

**method** · `s-151d1ced3344e1cc361ec516`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L180">Original source, line 180</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
PyObject *GetActiveBoxes(int level);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "level",
      "spelling": "int level",
      "type": "int"
    }
  ],
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Returns the coordinates of all active boxes of a given level as Python list
```

<a id="s-f967979f0cfd6736a94d47ba"></a>

## level

**parameter** · `s-f967979f0cfd6736a94d47ba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L180">Original source, line 180</a>

Enclosing declaration: [Partition::GetActiveBoxes](Partition.h.md#s-151d1ced3344e1cc361ec516)

```cpp
int level
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int"
}
```

<a id="s-0fd9de35b511520133dda39d"></a>

## GetProximityCandidates

**method** · `s-0fd9de35b511520133dda39d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L183">Original source, line 183</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
void GetProximityCandidates(Ball* ball, VectorOfBalls& uni, VectorOfStaticCollidables& uniStat, bool isMaster);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "ball",
      "spelling": "Ball* ball",
      "type": "Ball*"
    },
    {
      "default": "",
      "name": "uni",
      "spelling": "VectorOfBalls& uni",
      "type": "VectorOfBalls&"
    },
    {
      "default": "",
      "name": "uniStat",
      "spelling": "VectorOfStaticCollidables& uniStat",
      "type": "VectorOfStaticCollidables&"
    },
    {
      "default": "",
      "name": "isMaster",
      "spelling": "bool isMaster",
      "type": "bool"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

```text
// Gets nearby balls that are pertinent to proximity sensors
```

<a id="s-c79bbeae1c7df3b1c9a43186"></a>

## ball

**parameter** · `s-c79bbeae1c7df3b1c9a43186`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L183">Original source, line 183</a>

Enclosing declaration: [Partition::GetProximityCandidates](Partition.h.md#s-0fd9de35b511520133dda39d)

```cpp
Ball* ball
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Ball"
}
```

<a id="s-5209dab9d7424385fd22fc75"></a>

## uni

**parameter** · `s-5209dab9d7424385fd22fc75`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L183">Original source, line 183</a>

Enclosing declaration: [Partition::GetProximityCandidates](Partition.h.md#s-0fd9de35b511520133dda39d)

```cpp
VectorOfBalls& uni
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "VectorOfBalls"
}
```

<a id="s-ae046d31083dacd5e295059f"></a>

## uniStat

**parameter** · `s-ae046d31083dacd5e295059f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L183">Original source, line 183</a>

Enclosing declaration: [Partition::GetProximityCandidates](Partition.h.md#s-0fd9de35b511520133dda39d)

```cpp
VectorOfStaticCollidables& uniStat
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "VectorOfStaticCollidables"
}
```

<a id="s-6e8cb8ebf340b45fc2f2a7a5"></a>

## isMaster

**parameter** · `s-6e8cb8ebf340b45fc2f2a7a5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L183">Original source, line 183</a>

Enclosing declaration: [Partition::GetProximityCandidates](Partition.h.md#s-0fd9de35b511520133dda39d)

```cpp
bool isMaster
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "bool"
}
```

<a id="s-52b369f73b68d85f7705b7bb"></a>

## GetCollisionCandidates

**method** · `s-52b369f73b68d85f7705b7bb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L186">Original source, line 186</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
void GetCollisionCandidates(Ball* ball, VectorOfBalls& uni, VectorOfStaticCollidables& uniStat, bool isMaster);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "ball",
      "spelling": "Ball* ball",
      "type": "Ball*"
    },
    {
      "default": "",
      "name": "uni",
      "spelling": "VectorOfBalls& uni",
      "type": "VectorOfBalls&"
    },
    {
      "default": "",
      "name": "uniStat",
      "spelling": "VectorOfStaticCollidables& uniStat",
      "type": "VectorOfStaticCollidables&"
    },
    {
      "default": "",
      "name": "isMaster",
      "spelling": "bool isMaster",
      "type": "bool"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

```text
// Gets nearby balls that are pertinent to collision detection
```

<a id="s-26e951653b1a18ab42f96510"></a>

## ball

**parameter** · `s-26e951653b1a18ab42f96510`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L186">Original source, line 186</a>

Enclosing declaration: [Partition::GetCollisionCandidates](Partition.h.md#s-52b369f73b68d85f7705b7bb)

```cpp
Ball* ball
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Ball"
}
```

<a id="s-99dae8bd4ecc21b9c39a2e6e"></a>

## uni

**parameter** · `s-99dae8bd4ecc21b9c39a2e6e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L186">Original source, line 186</a>

Enclosing declaration: [Partition::GetCollisionCandidates](Partition.h.md#s-52b369f73b68d85f7705b7bb)

```cpp
VectorOfBalls& uni
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "VectorOfBalls"
}
```

<a id="s-19397adc6316f7e31e7ca2b9"></a>

## uniStat

**parameter** · `s-19397adc6316f7e31e7ca2b9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L186">Original source, line 186</a>

Enclosing declaration: [Partition::GetCollisionCandidates](Partition.h.md#s-52b369f73b68d85f7705b7bb)

```cpp
VectorOfStaticCollidables& uniStat
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "VectorOfStaticCollidables"
}
```

<a id="s-53a178be3805a57d855d1f97"></a>

## isMaster

**parameter** · `s-53a178be3805a57d855d1f97`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L186">Original source, line 186</a>

Enclosing declaration: [Partition::GetCollisionCandidates](Partition.h.md#s-52b369f73b68d85f7705b7bb)

```cpp
bool isMaster
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "bool"
}
```

<a id="s-7d32d399d9270543fe95de97"></a>

## mLevels

**field** · `s-7d32d399d9270543fe95de97`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L189">Original source, line 189</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
std::vector<MapOfBoxes> mLevels;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::vector<MapOfBoxes>"
}
```

```text
// vector containing partitions for different levels. Zero is the coarsest level
```

<a id="s-573718a8db848dce8f4400be"></a>

## mLevelWidth

**field** · `s-573718a8db848dce8f4400be`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L190">Original source, line 190</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
std::vector<double> mLevelWidth;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::vector<double>"
}
```

```text
// size of partition boxes for each level
```

<a id="s-a6d37394632bf2cefbe4c795"></a>

## mLevelGrid

**field** · `s-a6d37394632bf2cefbe4c795`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L191">Original source, line 191</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
std::vector<int64_t> mLevelGrid;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::vector<int64_t>"
}
```

```text
// number of grid partitions for each level
```

<a id="s-4bcfbd7c8fcc09dee5d2b800"></a>

## mNumberOfLevels

**field** · `s-4bcfbd7c8fcc09dee5d2b800`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L193">Original source, line 193</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
int mNumberOfLevels;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "int"
}
```

<a id="s-ea27957cef5ee8e63f5e467c"></a>

## NearbyCriteria

**struct** · `s-ea27957cef5ee8e63f5e467c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L195">Original source, line 195</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
struct NearbyCriteria
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "struct_specifier"
}
```

<a id="s-3d5d6a780d86e2e7db900fe3"></a>

## NearbyCriteria

**constructor** · `s-3d5d6a780d86e2e7db900fe3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L196">Original source, line 196</a>

Enclosing declaration: [Partition::NearbyCriteria](Partition.h.md#s-ea27957cef5ee8e63f5e467c)

```cpp
NearbyCriteria(int casenum=0)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "0",
      "name": "casenum",
      "spelling": "int casenum=0",
      "type": "int"
    }
  ],
  "role": "definition"
}
```

<a id="s-228e3b8278db1338e5e96fc5"></a>

## casenum

**parameter** · `s-228e3b8278db1338e5e96fc5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L196">Original source, line 196</a>

Enclosing declaration: [Partition::NearbyCriteria::NearbyCriteria](Partition.h.md#s-3d5d6a780d86e2e7db900fe3)

```cpp
int casenum=0
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "default": "0",
  "type": "int"
}
```

<a id="s-74f9157220757530fe106108"></a>

## EXCLUDE\_FIXED\_BALLS

**field** · `s-74f9157220757530fe106108`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L204">Original source, line 204</a>

Enclosing declaration: [Partition::NearbyCriteria](Partition.h.md#s-ea27957cef5ee8e63f5e467c)

```cpp
unsigned int EXCLUDE_FIXED_BALLS      : 1;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "unsigned int"
}
```

<a id="s-dc39551e36dbece1fdfef3c5"></a>

## EXCLUDE\_INERT\_BALLS

**field** · `s-dc39551e36dbece1fdfef3c5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L205">Original source, line 205</a>

Enclosing declaration: [Partition::NearbyCriteria](Partition.h.md#s-ea27957cef5ee8e63f5e467c)

```cpp
unsigned int EXCLUDE_INERT_BALLS      : 1;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "unsigned int"
}
```

<a id="s-e55a5a5354c1ae3b78af3405"></a>

## EXCLUDE\_MISSILES

**field** · `s-e55a5a5354c1ae3b78af3405`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L206">Original source, line 206</a>

Enclosing declaration: [Partition::NearbyCriteria](Partition.h.md#s-ea27957cef5ee8e63f5e467c)

```cpp
unsigned int EXCLUDE_MISSILES         : 1;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "unsigned int"
}
```

<a id="s-eb66e6cb0dc7718dbcece129"></a>

## EXCLUDE\_CLOAKED

**field** · `s-eb66e6cb0dc7718dbcece129`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L207">Original source, line 207</a>

Enclosing declaration: [Partition::NearbyCriteria](Partition.h.md#s-ea27957cef5ee8e63f5e467c)

```cpp
unsigned int EXCLUDE_CLOAKED          : 1;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "unsigned int"
}
```

<a id="s-c2b5b3488d0e13f00f25bc10"></a>

## EXCLUDE\_HARMONICS\_TEST

**field** · `s-c2b5b3488d0e13f00f25bc10`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L208">Original source, line 208</a>

Enclosing declaration: [Partition::NearbyCriteria](Partition.h.md#s-ea27957cef5ee8e63f5e467c)

```cpp
unsigned int EXCLUDE_HARMONICS_TEST   : 1;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "unsigned int"
}
```

<a id="s-4a6df8490f33510c9e8e7a7b"></a>

## GetNearbyBalls

**method** · `s-4a6df8490f33510c9e8e7a7b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L211">Original source, line 211</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
void GetNearbyBalls(Ball* ball, VectorOfBalls& uni, VectorOfStaticCollidables& uniStat, bool isMaster, NearbyCriteria filter);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "ball",
      "spelling": "Ball* ball",
      "type": "Ball*"
    },
    {
      "default": "",
      "name": "uni",
      "spelling": "VectorOfBalls& uni",
      "type": "VectorOfBalls&"
    },
    {
      "default": "",
      "name": "uniStat",
      "spelling": "VectorOfStaticCollidables& uniStat",
      "type": "VectorOfStaticCollidables&"
    },
    {
      "default": "",
      "name": "isMaster",
      "spelling": "bool isMaster",
      "type": "bool"
    },
    {
      "default": "",
      "name": "filter",
      "spelling": "NearbyCriteria filter",
      "type": "NearbyCriteria"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

```text
// Get collidables that are 'close', according to the criteria specified in 'filter'
```

<a id="s-d159bd596fa02f069590572b"></a>

## ball

**parameter** · `s-d159bd596fa02f069590572b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L211">Original source, line 211</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.h.md#s-4a6df8490f33510c9e8e7a7b)

```cpp
Ball* ball
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Ball"
}
```

<a id="s-9bf6ce85771c2d9996fc302e"></a>

## uni

**parameter** · `s-9bf6ce85771c2d9996fc302e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L211">Original source, line 211</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.h.md#s-4a6df8490f33510c9e8e7a7b)

```cpp
VectorOfBalls& uni
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "VectorOfBalls"
}
```

<a id="s-fb92cb757d99ea47ec009fc4"></a>

## uniStat

**parameter** · `s-fb92cb757d99ea47ec009fc4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L211">Original source, line 211</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.h.md#s-4a6df8490f33510c9e8e7a7b)

```cpp
VectorOfStaticCollidables& uniStat
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "VectorOfStaticCollidables"
}
```

<a id="s-426257d08392da1866288568"></a>

## isMaster

**parameter** · `s-426257d08392da1866288568`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L211">Original source, line 211</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.h.md#s-4a6df8490f33510c9e8e7a7b)

```cpp
bool isMaster
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "bool"
}
```

<a id="s-59da476673d31a9254691c28"></a>

## filter

**parameter** · `s-59da476673d31a9254691c28`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L211">Original source, line 211</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.h.md#s-4a6df8490f33510c9e8e7a7b)

```cpp
NearbyCriteria filter
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "NearbyCriteria"
}
```

<a id="s-37d9818043d9c4931fe789b9"></a>

## ExplodeChildren

**method** · `s-37d9818043d9c4931fe789b9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L215">Original source, line 215</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
void ExplodeChildren(SortedSetOfBoxes &children, BoxVectorInsertor &ins);
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "children",
      "spelling": "SortedSetOfBoxes &children",
      "type": "SortedSetOfBoxes &"
    },
    {
      "default": "",
      "name": "ins",
      "spelling": "BoxVectorInsertor &ins",
      "type": "BoxVectorInsertor &"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-5ca4aeee405b0ebe17a82d7b"></a>

## children

**parameter** · `s-5ca4aeee405b0ebe17a82d7b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L215">Original source, line 215</a>

Enclosing declaration: [Partition::ExplodeChildren](Partition.h.md#s-37d9818043d9c4931fe789b9)

```cpp
SortedSetOfBoxes &children
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "SortedSetOfBoxes"
}
```

<a id="s-0dfb59610419ccf39e76c9ca"></a>

## ins

**parameter** · `s-0dfb59610419ccf39e76c9ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L215">Original source, line 215</a>

Enclosing declaration: [Partition::ExplodeChildren](Partition.h.md#s-37d9818043d9c4931fe789b9)

```cpp
BoxVectorInsertor &ins
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "BoxVectorInsertor"
}
```

<a id="s-4ac7cb651bb8671750f8c063"></a>

## mGridUnit

**field** · `s-4ac7cb651bb8671750f8c063`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L217">Original source, line 217</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
double mGridUnit;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-86021a319823446f485efa74"></a>

## mBoxAllocator

**field** · `s-86021a319823446f485efa74`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.h#L218">Original source, line 218</a>

Enclosing declaration: [Partition](Partition.h.md#s-9f646a61db5aac6499ca8dfd)

```cpp
BoxAllocator mBoxAllocator;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef DST_PARTITION_H",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "BoxAllocator"
}
```
