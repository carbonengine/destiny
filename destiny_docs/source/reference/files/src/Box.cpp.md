# src/Box.cpp

Source SHA-256: `d72b01c8fc00bb5ac0381c7936fa698a57231812995a3becedba0d2efe4e0fd8`

[Catalog](../../index.md)

<a id="s-c8870257f582acdb1feaa3fa"></a>

## "StdAfx.h"

**include** · `s-c8870257f582acdb1feaa3fa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2014 CCP ehf.
```

<a id="s-d6959106f0213f4469773ab9"></a>

## "Box.h"

**include** · `s-d6959106f0213f4469773ab9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L4">Original source, line 4</a>

```cpp
#include "Box.h"
```

<a id="s-b97ae754b39d67614ed22457"></a>

## "SortedSets.h"

**include** · `s-b97ae754b39d67614ed22457`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L5">Original source, line 5</a>

```cpp
#include "SortedSets.h"
```

<a id="s-190d62b98d25491a346eca22"></a>

## "StaticCollidable.h"

**include** · `s-190d62b98d25491a346eca22`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L6">Original source, line 6</a>

```cpp
#include "StaticCollidable.h"
```

<a id="s-45c9672b737039e3239e6b52"></a>

## "Ball.h"

**include** · `s-45c9672b737039e3239e6b52`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L7">Original source, line 7</a>

```cpp
#include "Ball.h"
```

<a id="s-a5784ea383dc59e32098cc5c"></a>

## s\_chBox

**variable** · `s-a5784ea383dc59e32098cc5c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L9">Original source, line 9</a>

```cpp
static CcpLogChannel_t s_chBox = CCP_LOG_DEFINE_CHANNEL("Box");
```

```json
{
  "initializer": "CCP_LOG_DEFINE_CHANNEL(\"Box\")",
  "qualifiers": [
    "static"
  ],
  "role": "declaration",
  "type": "CcpLogChannel_t"
}
```

<a id="s-1afba00bb5c96fb3d27c1520"></a>

## CCP\_LOG\_DEFINE\_CHANNEL

**macro\_use** · `s-1afba00bb5c96fb3d27c1520`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L9">Original source, line 9</a>

Enclosing declaration: [s\_chBox](Box.cpp.md#s-a5784ea383dc59e32098cc5c)

```cpp
CCP_LOG_DEFINE_CHANNEL("Box")
```

```json
{
  "arguments": [
    "\"Box\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-573cac26636d8bb6b84d1f02"></a>

## boxCount

**variable** · `s-573cac26636d8bb6b84d1f02`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L11">Original source, line 11</a>

```cpp
static int boxCount = 0;
```

```json
{
  "initializer": "0",
  "qualifiers": [
    "static"
  ],
  "role": "declaration",
  "type": "int"
}
```

<a id="s-cd7bb5c1fd75ba1693d7f773"></a>

## Box::Box

**constructor** · `s-cd7bb5c1fd75ba1693d7f773`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L15">Original source, line 15</a>

```cpp
Box::Box(int64_t _ix, int64_t _iy, int64_t _iz, long _level,Partition *_p)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "_ix",
      "spelling": "int64_t _ix",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "_iy",
      "spelling": "int64_t _iy",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "_iz",
      "spelling": "int64_t _iz",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "_level",
      "spelling": "long _level",
      "type": "long"
    },
    {
      "default": "",
      "name": "_p",
      "spelling": "Partition *_p",
      "type": "Partition *"
    }
  ],
  "role": "definition"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Box Constructor
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-290787018145ea210abc3ae7"></a>

## \_ix

**parameter** · `s-290787018145ea210abc3ae7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L15">Original source, line 15</a>

Enclosing declaration: [Box::Box](Box.cpp.md#s-cd7bb5c1fd75ba1693d7f773)

```cpp
int64_t _ix
```

```json
{
  "type": "int64_t"
}
```

<a id="s-dbdba1c5ae57673b78549ac6"></a>

## \_iy

**parameter** · `s-dbdba1c5ae57673b78549ac6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L15">Original source, line 15</a>

Enclosing declaration: [Box::Box](Box.cpp.md#s-cd7bb5c1fd75ba1693d7f773)

```cpp
int64_t _iy
```

```json
{
  "type": "int64_t"
}
```

<a id="s-73868eea242640dbba423344"></a>

## \_iz

**parameter** · `s-73868eea242640dbba423344`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L15">Original source, line 15</a>

Enclosing declaration: [Box::Box](Box.cpp.md#s-cd7bb5c1fd75ba1693d7f773)

```cpp
int64_t _iz
```

```json
{
  "type": "int64_t"
}
```

<a id="s-05eba570d048830cc63c505a"></a>

## \_level

**parameter** · `s-05eba570d048830cc63c505a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L15">Original source, line 15</a>

Enclosing declaration: [Box::Box](Box.cpp.md#s-cd7bb5c1fd75ba1693d7f773)

```cpp
long _level
```

```json
{
  "type": "long"
}
```

<a id="s-a86146d36bf2cacfb5c2cbb8"></a>

## \_p

**parameter** · `s-a86146d36bf2cacfb5c2cbb8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L15">Original source, line 15</a>

Enclosing declaration: [Box::Box](Box.cpp.md#s-cd7bb5c1fd75ba1693d7f773)

```cpp
Partition *_p
```

```json
{
  "type": "Partition"
}
```

<a id="s-eb30c53592a488631e6e296a"></a>

## n

**local** · `s-eb30c53592a488631e6e296a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L25">Original source, line 25</a>

Enclosing declaration: [Box::Box](Box.cpp.md#s-cd7bb5c1fd75ba1693d7f773)

```cpp
int64_t n = mPartition->mLevelGrid[mLevel];
```

```json
{
  "initializer": "mPartition->mLevelGrid[mLevel]",
  "role": "declaration",
  "type": "int64_t"
}
```

```text
// Find the number of grid divisions for this level
```

```text
// Basically mGridBase elevated to the power of levels
```

<a id="s-2f13607b3f39e7dea50ae3d2"></a>

## boxWidth

**local** · `s-2f13607b3f39e7dea50ae3d2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L29">Original source, line 29</a>

Enclosing declaration: [Box::Box](Box.cpp.md#s-cd7bb5c1fd75ba1693d7f773)

```cpp
double boxWidth = mPartition->mLevelWidth[mLevel];
```

```json
{
  "initializer": "mPartition->mLevelWidth[mLevel]",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-6fe471acec501d43e74a2010"></a>

## center

**local** · `s-6fe471acec501d43e74a2010`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L30">Original source, line 30</a>

Enclosing declaration: [Box::Box](Box.cpp.md#s-cd7bb5c1fd75ba1693d7f773)

```cpp
double center = boxWidth*n*0.5f;
```

```json
{
  "initializer": "boxWidth*n*0.5f",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-d45ce16b213f5ebfdac45259"></a>

## Box::~Box

**destructor** · `s-d45ce16b213f5ebfdac45259`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L50">Original source, line 50</a>

```cpp
Box::~Box()
```

```json
{
  "role": "definition"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Box Destructor
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-10d3899ce13544e1da941aac"></a>

## Py\_XDECREF

**macro\_use** · `s-10d3899ce13544e1da941aac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L57">Original source, line 57</a>

Enclosing declaration: [Box::~Box](Box.cpp.md#s-d45ce16b213f5ebfdac45259)

```cpp
Py_XDECREF(mObject)
```

```json
{
  "arguments": [
    "mObject"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-fdf667c7f4b466ae80db8a91"></a>

## Box::ReleaseBox

**method** · `s-fdf667c7f4b466ae80db8a91`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L61">Original source, line 61</a>

```cpp
void Box::ReleaseBox()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

<a id="s-6a618f3347aec86ae15184fb"></a>

## Box::SetObject

**method** · `s-6a618f3347aec86ae15184fb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L73">Original source, line 73</a>

```cpp
void Box::SetObject(PyObject *object)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "object",
      "spelling": "PyObject *object",
      "type": "PyObject *"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Box::SetParent
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-1826ba54879cb4b36988e1de"></a>

## object

**parameter** · `s-1826ba54879cb4b36988e1de`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L73">Original source, line 73</a>

Enclosing declaration: [Box::SetObject](Box.cpp.md#s-6a618f3347aec86ae15184fb)

```cpp
PyObject *object
```

```json
{
  "type": "PyObject"
}
```

<a id="s-b3afbaf0705cd0b5ff5ee6b7"></a>

## Py\_DECREF

**macro\_use** · `s-b3afbaf0705cd0b5ff5ee6b7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L80">Original source, line 80</a>

Enclosing declaration: [Box::SetObject](Box.cpp.md#s-6a618f3347aec86ae15184fb)

```cpp
Py_DECREF(mObject)
```

```json
{
  "arguments": [
    "mObject"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-0d928361fee84d95e50b489f"></a>

## Py\_INCREF

**macro\_use** · `s-0d928361fee84d95e50b489f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L86">Original source, line 86</a>

Enclosing declaration: [Box::SetObject](Box.cpp.md#s-6a618f3347aec86ae15184fb)

```cpp
Py_INCREF(object)
```

```json
{
  "arguments": [
    "object"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-df8cb30435a069a7c5da37f2"></a>

## Box::SetParent

**method** · `s-df8cb30435a069a7c5da37f2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L95">Original source, line 95</a>

```cpp
void Box::SetParent()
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
// Box::SetParent
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-28f904cb22c72fd6399466ee"></a>

## Box::AddChildren

**method** · `s-28f904cb22c72fd6399466ee`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L108">Original source, line 108</a>

```cpp
void Box::AddChildren(Box *box)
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

```text
//---------------------------------------------------------------------------------------
```

```text
// Box::AddChildren
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-1a97d5a3dbc0e0120c20ca4b"></a>

## box

**parameter** · `s-1a97d5a3dbc0e0120c20ca4b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L108">Original source, line 108</a>

Enclosing declaration: [Box::AddChildren](Box.cpp.md#s-28f904cb22c72fd6399466ee)

```cpp
Box *box
```

```json
{
  "type": "Box"
}
```

<a id="s-9f848e6a38c5399c509c8012"></a>

## Box::AddBall

**method** · `s-9f848e6a38c5399c509c8012`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L119">Original source, line 119</a>

```cpp
void Box::AddBall(Ball *ball)
```

```json
{
  "parameters": [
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

```text
//---------------------------------------------------------------------------------------
```

```text
// Box::AddBall
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-b8a3368c6752c58a32b9c986"></a>

## ball

**parameter** · `s-b8a3368c6752c58a32b9c986`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L119">Original source, line 119</a>

Enclosing declaration: [Box::AddBall](Box.cpp.md#s-9f848e6a38c5399c509c8012)

```cpp
Ball *ball
```

```json
{
  "type": "Ball"
}
```

<a id="s-46b73b0a0acb6baa22a2e687"></a>

## Box::AddStaticCollidable

**method** · `s-46b73b0a0acb6baa22a2e687`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L130">Original source, line 130</a>

```cpp
void Box::AddStaticCollidable(StaticCollidable* collidable)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "collidable",
      "spelling": "StaticCollidable* collidable",
      "type": "StaticCollidable*"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Box::AddStaticCollidable
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-00fd20d6db07a73d76dd5943"></a>

## collidable

**parameter** · `s-00fd20d6db07a73d76dd5943`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L130">Original source, line 130</a>

Enclosing declaration: [Box::AddStaticCollidable](Box.cpp.md#s-46b73b0a0acb6baa22a2e687)

```cpp
StaticCollidable* collidable
```

```json
{
  "type": "StaticCollidable"
}
```

<a id="s-86993f5f260a5985a0294c8b"></a>

## Box::RemoveChildren

**method** · `s-86993f5f260a5985a0294c8b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L144">Original source, line 144</a>

```cpp
void Box::RemoveChildren(Box *box)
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

```text
//---------------------------------------------------------------------------------------
```

```text
// Box::RemoveChildren
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-d2f00357eb7f9325cf9506d5"></a>

## box

**parameter** · `s-d2f00357eb7f9325cf9506d5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L144">Original source, line 144</a>

Enclosing declaration: [Box::RemoveChildren](Box.cpp.md#s-86993f5f260a5985a0294c8b)

```cpp
Box *box
```

```json
{
  "type": "Box"
}
```

<a id="s-26151ce0b24bfd3b6d1cc1c4"></a>

## it

**local** · `s-26151ce0b24bfd3b6d1cc1c4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L146">Original source, line 146</a>

Enclosing declaration: [Box::RemoveChildren](Box.cpp.md#s-86993f5f260a5985a0294c8b)

```cpp
SortedSetOfBoxes::iterator it = mChildren.find(box);
```

```json
{
  "initializer": "mChildren.find(box)",
  "role": "declaration",
  "type": "SortedSetOfBoxes::iterator"
}
```

<a id="s-788181bbebc61c2ce1286fbf"></a>

## CCP\_LOGERR\_CH

**macro\_use** · `s-788181bbebc61c2ce1286fbf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L153">Original source, line 153</a>

Enclosing declaration: [Box::RemoveChildren](Box.cpp.md#s-86993f5f260a5985a0294c8b)

```cpp
CCP_LOGERR_CH(s_chBox, "Box::RemoveChildren failure: [%d: %I64d, %I64d, %I64d] - Box [%d: %I64d, %I64d, %I64d] not found in mChildren",
			mLevel, mKey.ix, mKey.iy, mKey.iz,
			box->mLevel, box->mKey.ix, box->mKey.iy, box->mKey.iz)
```

```json
{
  "arguments": [
    "s_chBox",
    "\"Box::RemoveChildren failure: [%d: %I64d, %I64d, %I64d] - Box [%d: %I64d, %I64d, %I64d] not found in mChildren\"",
    "mLevel",
    "mKey.ix",
    "mKey.iy",
    "mKey.iz",
    "box->mLevel",
    "box->mKey.ix",
    "box->mKey.iy",
    "box->mKey.iz"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e8a6b00391f58d57e91b69cf"></a>

## Box::RemoveBall

**method** · `s-e8a6b00391f58d57e91b69cf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L168">Original source, line 168</a>

```cpp
void Box::RemoveBall(Ball *ball)
```

```json
{
  "parameters": [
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

```text
//---------------------------------------------------------------------------------------
```

```text
// Box::RemoveBall
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-5f6864eb2b5a0b88af171a64"></a>

## ball

**parameter** · `s-5f6864eb2b5a0b88af171a64`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L168">Original source, line 168</a>

Enclosing declaration: [Box::RemoveBall](Box.cpp.md#s-e8a6b00391f58d57e91b69cf)

```cpp
Ball *ball
```

```json
{
  "type": "Ball"
}
```

<a id="s-eba8067327cb2280f23a057f"></a>

## it

**local** · `s-eba8067327cb2280f23a057f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L170">Original source, line 170</a>

Enclosing declaration: [Box::RemoveBall](Box.cpp.md#s-e8a6b00391f58d57e91b69cf)

```cpp
SortedSetOfBalls::iterator it = balls.find(ball);
```

```json
{
  "initializer": "balls.find(ball)",
  "role": "declaration",
  "type": "SortedSetOfBalls::iterator"
}
```

<a id="s-ab3e004a2398a1bfa3354019"></a>

## CCP\_LOGERR\_CH

**macro\_use** · `s-ab3e004a2398a1bfa3354019`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L177">Original source, line 177</a>

Enclosing declaration: [Box::RemoveBall](Box.cpp.md#s-e8a6b00391f58d57e91b69cf)

```cpp
CCP_LOGERR_CH(s_chBox, "Box::RemoveBall failure: [%d: %I64d, %I64d, %I64d] - Ball %I64d (%I64d) not found in balls",
			mLevel, mKey.ix, mKey.iy, mKey.iz, ball->mId, ball->mOwnerId)
```

```json
{
  "arguments": [
    "s_chBox",
    "\"Box::RemoveBall failure: [%d: %I64d, %I64d, %I64d] - Ball %I64d (%I64d) not found in balls\"",
    "mLevel",
    "mKey.ix",
    "mKey.iy",
    "mKey.iz",
    "ball->mId",
    "ball->mOwnerId"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bbbcea1af27af259ccb1dd1a"></a>

## Box::RemoveStaticCollidable

**method** · `s-bbbcea1af27af259ccb1dd1a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L191">Original source, line 191</a>

```cpp
void Box::RemoveStaticCollidable(StaticCollidable *collidable)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "collidable",
      "spelling": "StaticCollidable *collidable",
      "type": "StaticCollidable *"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Box::RemoveStaticCollidable
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-179955aa93af7eeb95105403"></a>

## collidable

**parameter** · `s-179955aa93af7eeb95105403`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L191">Original source, line 191</a>

Enclosing declaration: [Box::RemoveStaticCollidable](Box.cpp.md#s-bbbcea1af27af259ccb1dd1a)

```cpp
StaticCollidable *collidable
```

```json
{
  "type": "StaticCollidable"
}
```

<a id="s-aaf2f14148151c9e4f1b9580"></a>

## it

**local** · `s-aaf2f14148151c9e4f1b9580`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L193">Original source, line 193</a>

Enclosing declaration: [Box::RemoveStaticCollidable](Box.cpp.md#s-bbbcea1af27af259ccb1dd1a)

```cpp
SortedSetOfStaticCollidables::iterator it = mStaticCollidables.find(collidable);
```

```json
{
  "initializer": "mStaticCollidables.find(collidable)",
  "role": "declaration",
  "type": "SortedSetOfStaticCollidables::iterator"
}
```

<a id="s-221d4ca4d43bded50fceb94f"></a>

## CCP\_LOGERR\_CH

**macro\_use** · `s-221d4ca4d43bded50fceb94f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L200">Original source, line 200</a>

Enclosing declaration: [Box::RemoveStaticCollidable](Box.cpp.md#s-bbbcea1af27af259ccb1dd1a)

```cpp
CCP_LOGERR_CH(s_chBox, "Box::RemoveStaticCollidable failure: [%d: %I64d, %I64d, %I64d] - StaticCollidable %I64d (%I64d) not found in mStaticCollidables",
			mLevel, mKey.ix, mKey.iy, mKey.iz, collidable->mId, collidable->mParentBallId)
```

```json
{
  "arguments": [
    "s_chBox",
    "\"Box::RemoveStaticCollidable failure: [%d: %I64d, %I64d, %I64d] - StaticCollidable %I64d (%I64d) not found in mStaticCollidables\"",
    "mLevel",
    "mKey.ix",
    "mKey.iy",
    "mKey.iz",
    "collidable->mId",
    "collidable->mParentBallId"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-954cd099f8084f09c5595d1e"></a>

## Box::Traverse

**method** · `s-954cd099f8084f09c5595d1e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L216">Original source, line 216</a>

```cpp
void Box::Traverse(long seed)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "seed",
      "spelling": "long seed",
      "type": "long"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Box::Traverse
```

```text
//
```

```text
// Seed fill space partition at same level as this box with the given seed
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-9c90b06f46985ead51c481b0"></a>

## seed

**parameter** · `s-9c90b06f46985ead51c481b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L216">Original source, line 216</a>

Enclosing declaration: [Box::Traverse](Box.cpp.md#s-954cd099f8084f09c5595d1e)

```cpp
long seed
```

```json
{
  "type": "long"
}
```

<a id="s-c952dc919331b63dcc4dae21"></a>

## i

**local** · `s-c952dc919331b63dcc4dae21`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L224">Original source, line 224</a>

Enclosing declaration: [Box::Traverse](Box.cpp.md#s-954cd099f8084f09c5595d1e)

```cpp
int i,j,k;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-d6eda7060c4e2eeaa74073fd"></a>

## j

**local** · `s-d6eda7060c4e2eeaa74073fd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L224">Original source, line 224</a>

Enclosing declaration: [Box::Traverse](Box.cpp.md#s-954cd099f8084f09c5595d1e)

```cpp
int i,j,k;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-0576eda1fc0dd145c909f4b5"></a>

## k

**local** · `s-0576eda1fc0dd145c909f4b5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L224">Original source, line 224</a>

Enclosing declaration: [Box::Traverse](Box.cpp.md#s-954cd099f8084f09c5595d1e)

```cpp
int i,j,k;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-23437b95259edda9b8b4dda3"></a>

## box

**local** · `s-23437b95259edda9b8b4dda3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L236">Original source, line 236</a>

Enclosing declaration: [Box::Traverse](Box.cpp.md#s-954cd099f8084f09c5595d1e)

```cpp
Box *box = mPartition->CheckOffsetBox(this,i,j,k);
```

```json
{
  "initializer": "mPartition->CheckOffsetBox(this,i,j,k)",
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-7368486d86b53dea8c2227ce"></a>

## Box::NearbyBubbles

**method** · `s-7368486d86b53dea8c2227ce`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L252">Original source, line 252</a>

```cpp
long Box::NearbyBubbles()
```

```json
{
  "role": "definition",
  "type": "long"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Box::NearbyBubbles
```

```text
//
```

```text
// Seed fill space partition at same level as this box with the given seed
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-a961a87623e3f5aabea215d0"></a>

## i

**local** · `s-a961a87623e3f5aabea215d0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L255">Original source, line 255</a>

Enclosing declaration: [Box::NearbyBubbles](Box.cpp.md#s-7368486d86b53dea8c2227ce)

```cpp
int i,j,k;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-66fe35cd848bb37ee2741062"></a>

## j

**local** · `s-66fe35cd848bb37ee2741062`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L255">Original source, line 255</a>

Enclosing declaration: [Box::NearbyBubbles](Box.cpp.md#s-7368486d86b53dea8c2227ce)

```cpp
int i,j,k;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-e677f706959e87577f16b18a"></a>

## k

**local** · `s-e677f706959e87577f16b18a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L255">Original source, line 255</a>

Enclosing declaration: [Box::NearbyBubbles](Box.cpp.md#s-7368486d86b53dea8c2227ce)

```cpp
int i,j,k;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-5f76374d69a8c0861537207d"></a>

## box

**local** · `s-5f76374d69a8c0861537207d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L267">Original source, line 267</a>

Enclosing declaration: [Box::NearbyBubbles](Box.cpp.md#s-7368486d86b53dea8c2227ce)

```cpp
Box *box = mPartition->CheckOffsetBox(this,i,j,k);
```

```json
{
  "initializer": "mPartition->CheckOffsetBox(this,i,j,k)",
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-f1836bb55aecbd56153f6e24"></a>

## BoxSortComparer::operator \(\)

**operator** · `s-f1836bb55aecbd56153f6e24`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L278">Original source, line 278</a>

```cpp
bool BoxSortComparer::operator () (const Box* x, const Box* y) const
```

```json
{
  "callable_suffix": "const",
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
  "role": "definition",
  "type": "bool"
}
```

<a id="s-f817474b8958b2f201008e2d"></a>

## x

**parameter** · `s-f817474b8958b2f201008e2d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L278">Original source, line 278</a>

Enclosing declaration: [BoxSortComparer::operator \(\)](Box.cpp.md#s-f1836bb55aecbd56153f6e24)

```cpp
const Box* x
```

```json
{
  "type": "Box"
}
```

<a id="s-165bdb0d2cd0e116ef10975c"></a>

## y

**parameter** · `s-165bdb0d2cd0e116ef10975c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Box.cpp#L278">Original source, line 278</a>

Enclosing declaration: [BoxSortComparer::operator \(\)](Box.cpp.md#s-f1836bb55aecbd56153f6e24)

```cpp
const Box* y
```

```json
{
  "type": "Box"
}
```
