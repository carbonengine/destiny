# src/Partitionable.h

Source SHA-256: `f7c8d7c6172877c2b8f1873092634508c7d2b2e53ffd83e955bff20f1ffd3785`

[Catalog](../../index.md)

<a id="s-9a5fa6d2f2b25b3275097710"></a>

## \_PARTITIONABLE\_H\_

**macro\_definition** · `s-9a5fa6d2f2b25b3275097710`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L4">Original source, line 4</a>

```cpp
#define _PARTITIONABLE_H_
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-60135df0596e79ca229b1b89"></a>

## "Vector3d.h"

**include** · `s-60135df0596e79ca229b1b89`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L6">Original source, line 6</a>

```cpp
#include "Vector3d.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-2a0543cf6a627abd6e7a5394"></a>

## "SortedSets.h"

**include** · `s-2a0543cf6a627abd6e7a5394`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L7">Original source, line 7</a>

```cpp
#include "SortedSets.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-9f12f3e31e9729727a91b218"></a>

## Box

**class** · `s-9f12f3e31e9729727a91b218`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L9">Original source, line 9</a>

```cpp
class Box
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "class_specifier"
}
```

<a id="s-a62e29522bbf67f85eb7e48e"></a>

## Ballpark

**class** · `s-a62e29522bbf67f85eb7e48e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L10">Original source, line 10</a>

```cpp
class Ballpark
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "class_specifier"
}
```

<a id="s-0a6a2fa2e38fbc59194faf75"></a>

## ID

**typedef** · `s-0a6a2fa2e38fbc59194faf75`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L12">Original source, line 12</a>

```cpp
typedef int64_t ID;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-ae3bc1b7115f3add63e688e7"></a>

## Partitionable

**class** · `s-ae3bc1b7115f3add63e688e7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L14">Original source, line 14</a>

```cpp
class Partitionable
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-bbd587a40d2f04e81b85d844"></a>

## Partitionable

**constructor** · `s-bbd587a40d2f04e81b85d844`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L17">Original source, line 17</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
Partitionable();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration"
}
```

<a id="s-9c13b53992296218d4672b38"></a>

## ClearBoxes

**method** · `s-9c13b53992296218d4672b38`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L19">Original source, line 19</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
virtual void ClearBoxes() = 0;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "qualifiers": [
    "virtual"
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-6004815782a01d6d6be52017"></a>

## DeleteFromBoxes

**method** · `s-6004815782a01d6d6be52017`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L20">Original source, line 20</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
virtual void DeleteFromBoxes() = 0;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "qualifiers": [
    "virtual"
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-effde70b98b83389eaca961a"></a>

## InsertInBox

**method** · `s-effde70b98b83389eaca961a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L21">Original source, line 21</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
virtual void InsertInBox(Box *box) = 0;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "parameters": [
    {
      "default": "",
      "name": "box",
      "spelling": "Box *box",
      "type": "Box *"
    }
  ],
  "qualifiers": [
    "virtual"
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-6e84a4fdc8b5676f7bb03ed1"></a>

## box

**parameter** · `s-6e84a4fdc8b5676f7bb03ed1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L21">Original source, line 21</a>

Enclosing declaration: [Partitionable::InsertInBox](Partitionable.h.md#s-effde70b98b83389eaca961a)

```cpp
Box *box
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-266d96827a868ecdd5204f52"></a>

## GetBoundingRadius

**method** · `s-266d96827a868ecdd5204f52`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L22">Original source, line 22</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
virtual float GetBoundingRadius() = 0;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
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

<a id="s-ac16a60942fbdde6a8c60bc3"></a>

## GetInflatedRadius

**method** · `s-ac16a60942fbdde6a8c60bc3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L23">Original source, line 23</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
virtual double GetInflatedRadius(double dt) = 0;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "parameters": [
    {
      "default": "",
      "name": "dt",
      "spelling": "double dt",
      "type": "double"
    }
  ],
  "qualifiers": [
    "virtual"
  ],
  "role": "declaration",
  "type": "double"
}
```

```text
// Get the radius of the largest sphere the object can occupy during the timestep
```

<a id="s-f6fbcdaef2e238523484f4ec"></a>

## dt

**parameter** · `s-f6fbcdaef2e238523484f4ec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L23">Original source, line 23</a>

Enclosing declaration: [Partitionable::GetInflatedRadius](Partitionable.h.md#s-ac16a60942fbdde6a8c60bc3)

```cpp
double dt
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-a9a5157bdce5faa7c1ddcda6"></a>

## SetBoxActive

**method** · `s-a9a5157bdce5faa7c1ddcda6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L24">Original source, line 24</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
virtual void SetBoxActive(int boxId, bool isActive) = 0;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "parameters": [
    {
      "default": "",
      "name": "boxId",
      "spelling": "int boxId",
      "type": "int"
    },
    {
      "default": "",
      "name": "isActive",
      "spelling": "bool isActive",
      "type": "bool"
    }
  ],
  "qualifiers": [
    "virtual"
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-87f6bb053a75602004c6563b"></a>

## boxId

**parameter** · `s-87f6bb053a75602004c6563b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L24">Original source, line 24</a>

Enclosing declaration: [Partitionable::SetBoxActive](Partitionable.h.md#s-a9a5157bdce5faa7c1ddcda6)

```cpp
int boxId
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int"
}
```

<a id="s-1cbb08c207d8998396e81141"></a>

## isActive

**parameter** · `s-1cbb08c207d8998396e81141`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L24">Original source, line 24</a>

Enclosing declaration: [Partitionable::SetBoxActive](Partitionable.h.md#s-a9a5157bdce5faa7c1ddcda6)

```cpp
bool isActive
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "bool"
}
```

<a id="s-8f26549ab2924cd8d5f83c3f"></a>

## InsertInBoxes

**method** · `s-8f26549ab2924cd8d5f83c3f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L25">Original source, line 25</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
virtual void InsertInBoxes(Box* box1, Box* top, long newBubbleId) = 0;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "parameters": [
    {
      "default": "",
      "name": "box1",
      "spelling": "Box* box1",
      "type": "Box*"
    },
    {
      "default": "",
      "name": "top",
      "spelling": "Box* top",
      "type": "Box*"
    },
    {
      "default": "",
      "name": "newBubbleId",
      "spelling": "long newBubbleId",
      "type": "long"
    }
  ],
  "qualifiers": [
    "virtual"
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-41b544cf2d33b151d9b8ffd3"></a>

## box1

**parameter** · `s-41b544cf2d33b151d9b8ffd3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L25">Original source, line 25</a>

Enclosing declaration: [Partitionable::InsertInBoxes](Partitionable.h.md#s-8f26549ab2924cd8d5f83c3f)

```cpp
Box* box1
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-74318d1d00bc2faf37effd7b"></a>

## top

**parameter** · `s-74318d1d00bc2faf37effd7b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L25">Original source, line 25</a>

Enclosing declaration: [Partitionable::InsertInBoxes](Partitionable.h.md#s-8f26549ab2924cd8d5f83c3f)

```cpp
Box* top
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-22a2dec5c48afb8c57f442bb"></a>

## newBubbleId

**parameter** · `s-22a2dec5c48afb8c57f442bb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L25">Original source, line 25</a>

Enclosing declaration: [Partitionable::InsertInBoxes](Partitionable.h.md#s-8f26549ab2924cd8d5f83c3f)

```cpp
long newBubbleId
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "long"
}
```

<a id="s-6d256e1e41ff9699e5d38a82"></a>

## mId

**field** · `s-6d256e1e41ff9699e5d38a82`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L27">Original source, line 27</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
ID mId;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-5a96733a0094e784293140de"></a>

## mHandled

**field** · `s-5a96733a0094e784293140de`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L28">Original source, line 28</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
bool mHandled;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-b558d871fe54ad89f705ecff"></a>

## mNewPos

**field** · `s-b558d871fe54ad89f705ecff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L30">Original source, line 30</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
Vector3d mNewPos;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// current position of ball
```

<a id="s-2987f9bc28663299197ef570"></a>

## mOldPos

**field** · `s-2987f9bc28663299197ef570`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L31">Original source, line 31</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
Vector3d mOldPos;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// position of ball one tick interval ago
```

<a id="s-6c65ab6dae4c3afa2dc48c79"></a>

## mNewBubble

**field** · `s-6c65ab6dae4c3afa2dc48c79`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L32">Original source, line 32</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
long mNewBubble;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "long"
}
```

```text
// current bubble ID
```

<a id="s-01901fd1dab2a96521571558"></a>

## mOldBubble

**field** · `s-01901fd1dab2a96521571558`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L33">Original source, line 33</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
long mOldBubble;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "long"
}
```

```text
// old bubble Id
```

<a id="s-92fa8d6fd078c71533514a24"></a>

## isInteractive

**field** · `s-92fa8d6fd078c71533514a24`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L34">Original source, line 34</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
bool isInteractive;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "bool"
}
```

```text
// true if ball is associated with a user
```

<a id="s-f1029a5c9d9839add444240e"></a>

## mBoxes

**field** · `s-f1029a5c9d9839add444240e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L36">Original source, line 36</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
SortedSetOfBoxes mBoxes;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "SortedSetOfBoxes"
}
```

<a id="s-c1bbe97936cfdf2cbf8669ca"></a>

## mMyBox

**field** · `s-c1bbe97936cfdf2cbf8669ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L37">Original source, line 37</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
Box *mMyBox;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-736e4a1f00effc45054621a4"></a>

## mPark

**field** · `s-736e4a1f00effc45054621a4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L38">Original source, line 38</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
Ballpark *mPark;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Ballpark"
}
```

<a id="s-6cce9188b38d392d58a26794"></a>

## mEffectStamp

**field** · `s-6cce9188b38d392d58a26794`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L40">Original source, line 40</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
long mEffectStamp;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "long"
}
```

```text
// Time counter stamp for effect
```

<a id="s-f30b4894b7d8ef9ae83fabbb"></a>

## isMoribund

**field** · `s-f30b4894b7d8ef9ae83fabbb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.h#L41">Original source, line 41</a>

Enclosing declaration: [Partitionable](Partitionable.h.md#s-ae3bc1b7115f3add63e688e7)

```cpp
bool isMoribund;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _PARTITIONABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "bool"
}
```

```text
// Flags that tells whehther this ball is soon to die
```
