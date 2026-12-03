# src/MapOfBalls.h

Source SHA-256: `7751125fe7ca8d4ab70b67618cc20470053089174cf7fb6da8294157888aef3d`

[Catalog](../../index.md)

<a id="s-1625dede376ce1203f2a783f"></a>

## DST\_MAPOFBALLS

**macro\_definition** · `s-1625dede376ce1203f2a783f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L4">Original source, line 4</a>

```cpp
#define DST_MAPOFBALLS
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-8d869008edaf490c7ee68b1a"></a>

## "Ball.h"

**include** · `s-8d869008edaf490c7ee68b1a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L6">Original source, line 6</a>

```cpp
#include "Ball.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-5119d28a4b6e7d119a09ff23"></a>

## MapOfBalls

**class** · `s-5119d28a4b6e7d119a09ff23`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L8">Original source, line 8</a>

```cpp
class MapOfBalls
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-9396b14a3581011779dd5fa9"></a>

## mDict

**field** · `s-9396b14a3581011779dd5fa9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L11">Original source, line 11</a>

Enclosing declaration: [MapOfBalls](MapOfBalls.h.md#s-5119d28a4b6e7d119a09ff23)

```cpp
PyObject* mDict;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-3fb30157268f48b31dcac294"></a>

## MapOfBalls

**constructor** · `s-3fb30157268f48b31dcac294`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L13">Original source, line 13</a>

Enclosing declaration: [MapOfBalls](MapOfBalls.h.md#s-5119d28a4b6e7d119a09ff23)

```cpp
MapOfBalls()
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition"
}
```

<a id="s-ff6cb1cda811843ba8698285"></a>

## ~MapOfBalls

**destructor** · `s-ff6cb1cda811843ba8698285`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L19">Original source, line 19</a>

Enclosing declaration: [MapOfBalls](MapOfBalls.h.md#s-5119d28a4b6e7d119a09ff23)

```cpp
~MapOfBalls()
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition"
}
```

<a id="s-2a8cda928893e5239a3870f3"></a>

## Py\_DECREF

**macro\_use** · `s-2a8cda928893e5239a3870f3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L22">Original source, line 22</a>

Enclosing declaration: [MapOfBalls::~MapOfBalls](MapOfBalls.h.md#s-ff6cb1cda811843ba8698285)

```cpp
Py_DECREF(mDict)
```

```json
{
  "arguments": [
    "mDict"
  ],
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "external_candidate"
}
```

<a id="s-ef1b9768601802116296231f"></a>

## operator \[\]

**operator** · `s-ef1b9768601802116296231f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L25">Original source, line 25</a>

Enclosing declaration: [MapOfBalls](MapOfBalls.h.md#s-5119d28a4b6e7d119a09ff23)

```cpp
Ball* operator [] (const ID id)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "id",
      "spelling": "const ID id",
      "type": "const ID"
    }
  ],
  "role": "definition",
  "type": "Ball"
}
```

<a id="s-d51f4c353f2ffa11d5d20460"></a>

## id

**parameter** · `s-d51f4c353f2ffa11d5d20460`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L25">Original source, line 25</a>

Enclosing declaration: [MapOfBalls::operator \[\]](MapOfBalls.h.md#s-ef1b9768601802116296231f)

```cpp
const ID id
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "ID"
}
```

<a id="s-b7bb157204f4654eeee90ee1"></a>

## key

**local** · `s-b7bb157204f4654eeee90ee1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L27">Original source, line 27</a>

Enclosing declaration: [MapOfBalls::operator \[\]](MapOfBalls.h.md#s-ef1b9768601802116296231f)

```cpp
PyObject *key = PyLong_FromLongLong(id);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "PyLong_FromLongLong(id)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-c7148a33c505bcd8036c9793"></a>

## pyBall

**local** · `s-c7148a33c505bcd8036c9793`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L28">Original source, line 28</a>

Enclosing declaration: [MapOfBalls::operator \[\]](MapOfBalls.h.md#s-ef1b9768601802116296231f)

```cpp
PyObject* pyBall = PyDict_GetItem(mDict, key);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "PyDict_GetItem(mDict, key)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-d2151108d69e1a02881a31fa"></a>

## Py\_DECREF

**macro\_use** · `s-d2151108d69e1a02881a31fa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L29">Original source, line 29</a>

Enclosing declaration: [MapOfBalls::operator \[\]](MapOfBalls.h.md#s-ef1b9768601802116296231f)

```cpp
Py_DECREF(key)
```

```json
{
  "arguments": [
    "key"
  ],
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "external_candidate"
}
```

<a id="s-f58ff09e79877657e0179306"></a>

## top

**local** · `s-f58ff09e79877657e0179306`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L38">Original source, line 38</a>

Enclosing declaration: [MapOfBalls::operator \[\]](MapOfBalls.h.md#s-ef1b9768601802116296231f)

```cpp
IRoot* top = ((BluePythonObject*)pyBall)->mObj;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "((BluePythonObject*)pyBall)->mObj",
  "role": "declaration",
  "type": "IRoot"
}
```

<a id="s-6032815664ecbf420dd0544d"></a>

## Add

**method** · `s-6032815664ecbf420dd0544d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L42">Original source, line 42</a>

Enclosing declaration: [MapOfBalls](MapOfBalls.h.md#s-5119d28a4b6e7d119a09ff23)

```cpp
void Add(const ID id,Ball *ball)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "id",
      "spelling": "const ID id",
      "type": "const ID"
    },
    {
      "default": "",
      "name": "ball",
      "spelling": "Ball *ball",
      "type": "Ball *"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-633c10151019ca6b19057449"></a>

## id

**parameter** · `s-633c10151019ca6b19057449`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L42">Original source, line 42</a>

Enclosing declaration: [MapOfBalls::Add](MapOfBalls.h.md#s-6032815664ecbf420dd0544d)

```cpp
const ID id
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "ID"
}
```

<a id="s-acbc28aad1a8dc0a34921268"></a>

## ball

**parameter** · `s-acbc28aad1a8dc0a34921268`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L42">Original source, line 42</a>

Enclosing declaration: [MapOfBalls::Add](MapOfBalls.h.md#s-6032815664ecbf420dd0544d)

```cpp
Ball *ball
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Ball"
}
```

<a id="s-c15e9b7a884ae54c27f4e600"></a>

## key

**local** · `s-c15e9b7a884ae54c27f4e600`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L44">Original source, line 44</a>

Enclosing declaration: [MapOfBalls::Add](MapOfBalls.h.md#s-6032815664ecbf420dd0544d)

```cpp
PyObject* key = PyLong_FromLongLong(id);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "PyLong_FromLongLong(id)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-43b63001bb041195d85f8942"></a>

## pyball

**local** · `s-43b63001bb041195d85f8942`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L45">Original source, line 45</a>

Enclosing declaration: [MapOfBalls::Add](MapOfBalls.h.md#s-6032815664ecbf420dd0544d)

```cpp
PyObject* pyball = PyOS->WrapBlueObject((IBall*)ball);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "PyOS->WrapBlueObject((IBall*)ball)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-e14946897998cf24a47a5143"></a>

## Py\_DECREF

**macro\_use** · `s-e14946897998cf24a47a5143`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L47">Original source, line 47</a>

Enclosing declaration: [MapOfBalls::Add](MapOfBalls.h.md#s-6032815664ecbf420dd0544d)

```cpp
Py_DECREF(key)
```

```json
{
  "arguments": [
    "key"
  ],
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "external_candidate"
}
```

<a id="s-a787e81b18919cded3b6d5a2"></a>

## Py\_DECREF

**macro\_use** · `s-a787e81b18919cded3b6d5a2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L48">Original source, line 48</a>

Enclosing declaration: [MapOfBalls::Add](MapOfBalls.h.md#s-6032815664ecbf420dd0544d)

```cpp
Py_DECREF(pyball)
```

```json
{
  "arguments": [
    "pyball"
  ],
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "external_candidate"
}
```

<a id="s-9e2d33132d46931566a9ba93"></a>

## GetBall

**method** · `s-9e2d33132d46931566a9ba93`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L51">Original source, line 51</a>

Enclosing declaration: [MapOfBalls](MapOfBalls.h.md#s-5119d28a4b6e7d119a09ff23)

```cpp
Ball* GetBall(const ID id)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "id",
      "spelling": "const ID id",
      "type": "const ID"
    }
  ],
  "role": "definition",
  "type": "Ball"
}
```

<a id="s-60b3fbc97f6bb3a13487daf6"></a>

## id

**parameter** · `s-60b3fbc97f6bb3a13487daf6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L51">Original source, line 51</a>

Enclosing declaration: [MapOfBalls::GetBall](MapOfBalls.h.md#s-9e2d33132d46931566a9ba93)

```cpp
const ID id
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "ID"
}
```

<a id="s-6a5e0e4c91dac180c7d54442"></a>

## ball

**local** · `s-6a5e0e4c91dac180c7d54442`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L53">Original source, line 53</a>

Enclosing declaration: [MapOfBalls::GetBall](MapOfBalls.h.md#s-9e2d33132d46931566a9ba93)

```cpp
Ball* ball = this->operator[](id);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "this->operator[](id)",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-98eba49c28642798483a3240"></a>

## RemoveBall

**method** · `s-98eba49c28642798483a3240`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L63">Original source, line 63</a>

Enclosing declaration: [MapOfBalls](MapOfBalls.h.md#s-5119d28a4b6e7d119a09ff23)

```cpp
bool RemoveBall(const ID id)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "id",
      "spelling": "const ID id",
      "type": "const ID"
    }
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-ac0deb978bb9e5287f5632b5"></a>

## id

**parameter** · `s-ac0deb978bb9e5287f5632b5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L63">Original source, line 63</a>

Enclosing declaration: [MapOfBalls::RemoveBall](MapOfBalls.h.md#s-98eba49c28642798483a3240)

```cpp
const ID id
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "ID"
}
```

<a id="s-37b4868278911a9ad3a22244"></a>

## key

**local** · `s-37b4868278911a9ad3a22244`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L65">Original source, line 65</a>

Enclosing declaration: [MapOfBalls::RemoveBall](MapOfBalls.h.md#s-98eba49c28642798483a3240)

```cpp
PyObject* key = PyLong_FromLongLong(id);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "PyLong_FromLongLong(id)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-cf6734c81aa156a89ae8c026"></a>

## ret

**local** · `s-cf6734c81aa156a89ae8c026`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L66">Original source, line 66</a>

Enclosing declaration: [MapOfBalls::RemoveBall](MapOfBalls.h.md#s-98eba49c28642798483a3240)

```cpp
int ret = PyDict_DelItem(mDict, key);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "PyDict_DelItem(mDict, key)",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-1ae21d929c12c83241f5a145"></a>

## Py\_DECREF

**macro\_use** · `s-1ae21d929c12c83241f5a145`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L67">Original source, line 67</a>

Enclosing declaration: [MapOfBalls::RemoveBall](MapOfBalls.h.md#s-98eba49c28642798483a3240)

```cpp
Py_DECREF(key)
```

```json
{
  "arguments": [
    "key"
  ],
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "external_candidate"
}
```

<a id="s-80649baa2b331b59e1fea66e"></a>

## GetSize

**method** · `s-80649baa2b331b59e1fea66e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L80">Original source, line 80</a>

Enclosing declaration: [MapOfBalls](MapOfBalls.h.md#s-5119d28a4b6e7d119a09ff23)

```cpp
size_t GetSize()
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "type": "size_t"
}
```

<a id="s-5a4a37d0db0e705e0cfc3991"></a>

## Clear

**method** · `s-5a4a37d0db0e705e0cfc3991`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L85">Original source, line 85</a>

Enclosing declaration: [MapOfBalls](MapOfBalls.h.md#s-5119d28a4b6e7d119a09ff23)

```cpp
void Clear()
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-a8367e8f6311511f4891e189"></a>

## BallIterator

**class** · `s-a8367e8f6311511f4891e189`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L92">Original source, line 92</a>

```cpp
class BallIterator
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-7005d9584ebc561575c52917"></a>

## BallIterator

**constructor** · `s-7005d9584ebc561575c52917`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L95">Original source, line 95</a>

Enclosing declaration: [BallIterator](MapOfBalls.h.md#s-a8367e8f6311511f4891e189)

```cpp
BallIterator(MapOfBalls *mapOball) :
		mMapOfBalls(mapOball),key(0),value(0)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "mapOball",
      "spelling": "MapOfBalls *mapOball",
      "type": "MapOfBalls *"
    }
  ],
  "role": "definition"
}
```

<a id="s-1a373a41f656c9ec2cf0b1e8"></a>

## mapOball

**parameter** · `s-1a373a41f656c9ec2cf0b1e8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L95">Original source, line 95</a>

Enclosing declaration: [BallIterator::BallIterator](MapOfBalls.h.md#s-7005d9584ebc561575c52917)

```cpp
MapOfBalls *mapOball
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "MapOfBalls"
}
```

<a id="s-29610e980b37d95e524c76e4"></a>

## mMapOfBalls

**field** · `s-29610e980b37d95e524c76e4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L101">Original source, line 101</a>

Enclosing declaration: [BallIterator](MapOfBalls.h.md#s-a8367e8f6311511f4891e189)

```cpp
MapOfBalls *mMapOfBalls;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "MapOfBalls"
}
```

<a id="s-b10a6bd84d157d558cab700d"></a>

## pos

**field** · `s-b10a6bd84d157d558cab700d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L102">Original source, line 102</a>

Enclosing declaration: [BallIterator](MapOfBalls.h.md#s-a8367e8f6311511f4891e189)

```cpp
Py_ssize_t pos;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Py_ssize_t"
}
```

<a id="s-a5b679a5e1db765c02f889ff"></a>

## key

**field** · `s-a5b679a5e1db765c02f889ff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L103">Original source, line 103</a>

Enclosing declaration: [BallIterator](MapOfBalls.h.md#s-a8367e8f6311511f4891e189)

```cpp
PyObject* key;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-13406b32450f996ba1cde1cc"></a>

## value

**field** · `s-13406b32450f996ba1cde1cc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L104">Original source, line 104</a>

Enclosing declaration: [BallIterator](MapOfBalls.h.md#s-a8367e8f6311511f4891e189)

```cpp
PyObject* value;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-bba7f92e9c0ded5956bc4dd7"></a>

## operator++

**operator** · `s-bba7f92e9c0ded5956bc4dd7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L106">Original source, line 106</a>

Enclosing declaration: [BallIterator](MapOfBalls.h.md#s-a8367e8f6311511f4891e189)

```cpp
Ball* operator++(int dummy)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "dummy",
      "spelling": "int dummy",
      "type": "int"
    }
  ],
  "role": "definition",
  "type": "Ball"
}
```

<a id="s-71bbc994779a478ae07ded01"></a>

## dummy

**parameter** · `s-71bbc994779a478ae07ded01`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L106">Original source, line 106</a>

Enclosing declaration: [BallIterator::operator++](MapOfBalls.h.md#s-bba7f92e9c0ded5956bc4dd7)

```cpp
int dummy
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int"
}
```

<a id="s-394249f95bd474e7649a3daa"></a>

## Next

**method** · `s-394249f95bd474e7649a3daa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L111">Original source, line 111</a>

Enclosing declaration: [BallIterator](MapOfBalls.h.md#s-a8367e8f6311511f4891e189)

```cpp
Ball* Next()
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "type": "Ball"
}
```

<a id="s-5ae3db065b990c4197fae9bf"></a>

## top

**local** · `s-5ae3db065b990c4197fae9bf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L121">Original source, line 121</a>

Enclosing declaration: [BallIterator::Next](MapOfBalls.h.md#s-394249f95bd474e7649a3daa)

```cpp
IRoot* top = ((BluePythonObject*)value)->mObj;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "((BluePythonObject*)value)->mObj",
  "role": "declaration",
  "type": "IRoot"
}
```

```text
// this cast is rather evil but as this is a very time
```

```text
// critical part of the system we use our knowledge to do evil
```

```text
// the safe way
```

```text
// return BallPtr(value);
```

```text
// Before clientball
```

```text
// return (Ball*)(void*)((BluePythonObject*)value)->mObj;
```

<a id="s-37c0fb138692c019d15a7fd0"></a>

## Begin

**method** · `s-37c0fb138692c019d15a7fd0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfBalls.h#L127">Original source, line 127</a>

Enclosing declaration: [BallIterator](MapOfBalls.h.md#s-a8367e8f6311511f4891e189)

```cpp
void Begin()
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFBALLS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "type": "void"
}
```
