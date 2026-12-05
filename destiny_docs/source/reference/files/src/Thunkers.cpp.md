# src/Thunkers.cpp

Source SHA-256: `61acb87a22569561e7a608cd7a9a82698145afd2d5a3671365c24372a035ea17`

[Catalog](../../index.md)

<a id="s-d652340f704643e0c1f9f10b"></a>

## "StdAfx.h"

**include** · `s-d652340f704643e0c1f9f10b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2014 CCP ehf.
```

<a id="s-836c5f056045e5188f08f4b2"></a>

## "Ballpark.h"

**include** · `s-836c5f056045e5188f08f4b2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L4">Original source, line 4</a>

```cpp
#include "Ballpark.h"
```

<a id="s-8b1bc03baae5cd88b72ae276"></a>

## "Ball.h"

**include** · `s-8b1bc03baae5cd88b72ae276`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L5">Original source, line 5</a>

```cpp
#include "Ball.h"
```

<a id="s-b1b9679d212c20b9e7a4e33b"></a>

## "Box.h"

**include** · `s-b1b9679d212c20b9e7a4e33b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L6">Original source, line 6</a>

```cpp
#include "Box.h"
```

<a id="s-b37bcf3abb615019c5b3feaf"></a>

## "Settings.h"

**include** · `s-b37bcf3abb615019c5b3feaf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L7">Original source, line 7</a>

```cpp
#include "Settings.h"
```

<a id="s-b2889efd8ef7f774a77e815b"></a>

## "Triangle.h"

**include** · `s-b2889efd8ef7f774a77e815b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L8">Original source, line 8</a>

```cpp
#include "Triangle.h"
```

<a id="s-857914776055c3619c0a5388"></a>

## ABS

**macro\_definition** · `s-857914776055c3619c0a5388`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L9">Original source, line 9</a>

```cpp
#define ABS(X) ((X)<0.0?-(X):(X))
```

```json
{
  "parameters": "(X)",
  "replacement": "((X)<0.0?-(X):(X))"
}
```

<a id="s-9e3304974fae6beff2bdf618"></a>

## PI

**variable** · `s-9e3304974fae6beff2bdf618`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L10">Original source, line 10</a>

```cpp
constexpr double PI = 3.141592654;
```

```json
{
  "initializer": "3.141592654",
  "qualifiers": [
    "constexpr"
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-25465df08c2c21f7341c3ae2"></a>

## \<IBluePersist.h\>

**include** · `s-25465df08c2c21f7341c3ae2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L13">Original source, line 13</a>

```cpp
#include <IBluePersist.h>
```

<a id="s-15887026ef249486f8fd846c"></a>

## \<ITaskletTimer.h\>

**include** · `s-15887026ef249486f8fd846c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L14">Original source, line 14</a>

```cpp
#include <ITaskletTimer.h>
```

<a id="s-9e834ef3cf7a35a7138391fc"></a>

## \<array\>

**include** · `s-9e834ef3cf7a35a7138391fc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L16">Original source, line 16</a>

```cpp
#include <array>
```

<a id="s-e5a78ed670ad41a51675be72"></a>

## s\_chPThunk

**variable** · `s-e5a78ed670ad41a51675be72`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L18">Original source, line 18</a>

```cpp
static CcpLogChannel_t s_chPThunk = CCP_LOG_DEFINE_CHANNEL( "ParkThunkers" );
```

```json
{
  "initializer": "CCP_LOG_DEFINE_CHANNEL( \"ParkThunkers\" )",
  "qualifiers": [
    "static"
  ],
  "role": "declaration",
  "type": "CcpLogChannel_t"
}
```

<a id="s-696f9ae1ea8ef24ece773164"></a>

## CCP\_LOG\_DEFINE\_CHANNEL

**macro\_use** · `s-696f9ae1ea8ef24ece773164`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L18">Original source, line 18</a>

Enclosing declaration: [s\_chPThunk](Thunkers.cpp.md#s-e5a78ed670ad41a51675be72)

```cpp
CCP_LOG_DEFINE_CHANNEL( "ParkThunkers" )
```

```json
{
  "arguments": [
    "\"ParkThunkers\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-0f24160ddd5216c4ea2cb4f2"></a>

## s\_chPark

**variable** · `s-0f24160ddd5216c4ea2cb4f2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L19">Original source, line 19</a>

```cpp
static CcpLogChannel_t s_chPark = CCP_LOG_DEFINE_CHANNEL( "BallPark" );
```

```json
{
  "initializer": "CCP_LOG_DEFINE_CHANNEL( \"BallPark\" )",
  "qualifiers": [
    "static"
  ],
  "role": "declaration",
  "type": "CcpLogChannel_t"
}
```

<a id="s-5399344c57eacaf3ac28e2d2"></a>

## CCP\_LOG\_DEFINE\_CHANNEL

**macro\_use** · `s-5399344c57eacaf3ac28e2d2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L19">Original source, line 19</a>

Enclosing declaration: [s\_chPark](Thunkers.cpp.md#s-0f24160ddd5216c4ea2cb4f2)

```cpp
CCP_LOG_DEFINE_CHANNEL( "BallPark" )
```

```json
{
  "arguments": [
    "\"BallPark\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-adbaa5ec7fd7aafce3b2cbb3"></a>

## TASKLET

**macro\_definition** · `s-adbaa5ec7fd7aafce3b2cbb3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L21">Original source, line 21</a>

```cpp
#define TASKLET(A) AutoTasklet _at(TheTimer, A)
```

```json
{
  "parameters": "(A)",
  "replacement": "AutoTasklet _at(TheTimer, A)"
}
```

<a id="s-d85d69d0ffc48cc9e4c4ce42"></a>

## Timer\_AdditionsAndDeletions

**variable** · `s-d85d69d0ffc48cc9e4c4ce42`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L22">Original source, line 22</a>

```cpp
extern PyObject* Timer_AdditionsAndDeletions;
```

```json
{
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-a988c8786c83afd7213e14f5"></a>

## Timer\_GetBallIdsInRange

**variable** · `s-a988c8786c83afd7213e14f5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L23">Original source, line 23</a>

```cpp
extern PyObject* Timer_GetBallIdsInRange;
```

```json
{
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-cd480d9f858710f7f2495737"></a>

## Timer\_WriteBallsToStream

**variable** · `s-cd480d9f858710f7f2495737`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L24">Original source, line 24</a>

```cpp
extern PyObject* Timer_WriteBallsToStream;
```

```json
{
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-ffa84b5f2931dbf6111128d1"></a>

## TheTimer

**variable** · `s-ffa84b5f2931dbf6111128d1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L25">Original source, line 25</a>

```cpp
extern ITaskletTimer *TheTimer;
```

```json
{
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "ITaskletTimer"
}
```

<a id="s-ea2d144aedbcfa29091e00bf"></a>

## followModes

**variable** · `s-ea2d144aedbcfa29091e00bf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L26">Original source, line 26</a>

```cpp
extern const std::array<int,4> followModes;
```

```json
{
  "qualifiers": [
    "extern",
    "const"
  ],
  "role": "declaration",
  "type": "std::array<int,4>"
}
```

<a id="s-7ff61c7aaa7909c5ca55a0a3"></a>

## byteCount

**variable** · `s-7ff61c7aaa7909c5ca55a0a3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L28">Original source, line 28</a>

```cpp
static size_t byteCount = 0;
```

```json
{
  "initializer": "0",
  "qualifiers": [
    "static"
  ],
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-28da75e59ef116b5f13de49a"></a>

## RaiseBallNotInParkError

**function** · `s-28da75e59ef116b5f13de49a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L30">Original source, line 30</a>

```cpp
void RaiseBallNotInParkError(const char* callerName, ID ballID)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "callerName",
      "spelling": "const char* callerName",
      "type": "const char*"
    },
    {
      "default": "",
      "name": "ballID",
      "spelling": "ID ballID",
      "type": "ID"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-4a416d1dae976c7cca72327a"></a>

## callerName

**parameter** · `s-4a416d1dae976c7cca72327a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L30">Original source, line 30</a>

Enclosing declaration: [RaiseBallNotInParkError](Thunkers.cpp.md#s-28da75e59ef116b5f13de49a)

```cpp
const char* callerName
```

```json
{
  "type": "char"
}
```

<a id="s-d9b257d61fb70502170745c7"></a>

## ballID

**parameter** · `s-d9b257d61fb70502170745c7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L30">Original source, line 30</a>

Enclosing declaration: [RaiseBallNotInParkError](Thunkers.cpp.md#s-28da75e59ef116b5f13de49a)

```cpp
ID ballID
```

```json
{
  "type": "ID"
}
```

<a id="s-156b04fb60e8f7e0a08b8781"></a>

## Ballpark::Py\_\_init\_\_

**method** · `s-156b04fb60e8f7e0a08b8781`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L38">Original source, line 38</a>

```cpp
PyObject* Ballpark::Py__init__(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// PYTHON THUNKERS
```

<a id="s-5f20f9fe2a96f19a0b28da26"></a>

## args

**parameter** · `s-5f20f9fe2a96f19a0b28da26`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L39">Original source, line 39</a>

Enclosing declaration: [Ballpark::Py\_\_init\_\_](Thunkers.cpp.md#s-156b04fb60e8f7e0a08b8781)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-572088f8e5bc3060a6c41d54"></a>

## Py\_RETURN\_NONE

**macro\_use** · `s-572088f8e5bc3060a6c41d54`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L45">Original source, line 45</a>

Enclosing declaration: [Ballpark::Py\_\_init\_\_](Thunkers.cpp.md#s-156b04fb60e8f7e0a08b8781)

```cpp
Py_RETURN_NONE
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-ac6f6abb5d54b6da15b7a733"></a>

## Ballpark::PyAddDynamicallyOrientedBall

**method** · `s-ac6f6abb5d54b6da15b7a733`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L51">Original source, line 51</a>

```cpp
PyObject* Ballpark::PyAddDynamicallyOrientedBall(
	PyObject* args )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyAddDynamicallyOrientedBall
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-3aad4a5f227f3b396776a988"></a>

## args

**parameter** · `s-3aad4a5f227f3b396776a988`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L52">Original source, line 52</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-cb9f09858a13929238aa2ba4"></a>

## srcId

**local** · `s-cb9f09858a13929238aa2ba4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L54">Original source, line 54</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-89327f50550d7f0e91282609"></a>

## mass

**local** · `s-89327f50550d7f0e91282609`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L55">Original source, line 55</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
double mass;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-f3e024744c9a36c41f3a13d5"></a>

## radius

**local** · `s-f3e024744c9a36c41f3a13d5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L56">Original source, line 56</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
float radius;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-dbf4e0569734f612fab0e121"></a>

## maxVel

**local** · `s-dbf4e0569734f612fab0e121`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L57">Original source, line 57</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
float maxVel;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-be28672bd48cd36f1d62e28c"></a>

## maxAngularSpeed

**local** · `s-be28672bd48cd36f1d62e28c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L58">Original source, line 58</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
float maxAngularSpeed;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-8c875fc5c672e17b38878440"></a>

## isFree

**local** · `s-8c875fc5c672e17b38878440`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L59">Original source, line 59</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
int isFree;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-34e7248ac09ec6cccebbac4d"></a>

## isGlobal

**local** · `s-34e7248ac09ec6cccebbac4d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L60">Original source, line 60</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
int isGlobal;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-03f26dcb7b04b9758a0c2bba"></a>

## isMassive

**local** · `s-03f26dcb7b04b9758a0c2bba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L61">Original source, line 61</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
int isMassive;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-04df7b79d12400ee618a7731"></a>

## isInteractive

**local** · `s-04df7b79d12400ee618a7731`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L62">Original source, line 62</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
int isInteractive;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-9909ff89e165e76713f44342"></a>

## isSpaceJunk

**local** · `s-9909ff89e165e76713f44342`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L63">Original source, line 63</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
int isSpaceJunk;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-63885cc7c9d75fcdf663e8b0"></a>

## x

**local** · `s-63885cc7c9d75fcdf663e8b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L64">Original source, line 64</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
double x;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-7ea7c15ccb1ba925e5842290"></a>

## y

**local** · `s-7ea7c15ccb1ba925e5842290`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L65">Original source, line 65</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
double y;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-87148b24f3cbee8804bd5d36"></a>

## z

**local** · `s-87148b24f3cbee8804bd5d36`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L66">Original source, line 66</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
double z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-218629b58b0cb83422f998ce"></a>

## vx

**local** · `s-218629b58b0cb83422f998ce`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L67">Original source, line 67</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
double vx;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-bdce8e59b906b8765f13ee1f"></a>

## vy

**local** · `s-bdce8e59b906b8765f13ee1f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L68">Original source, line 68</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
double vy;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-bdb23c1230d7381ce3c7e60f"></a>

## vz

**local** · `s-bdb23c1230d7381ce3c7e60f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L69">Original source, line 69</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
double vz;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-8c5d0f97186b3931fb13cf4f"></a>

## agility

**local** · `s-8c5d0f97186b3931fb13cf4f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L70">Original source, line 70</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
float agility;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-b8b9eed533842d0740527be3"></a>

## angularAgility

**local** · `s-b8b9eed533842d0740527be3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L71">Original source, line 71</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
float angularAgility;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-10f7586fcd0fdec523d106cf"></a>

## speedFraction

**local** · `s-10f7586fcd0fdec523d106cf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L72">Original source, line 72</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
float speedFraction;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-9ecafc9e47fbdf538d892e2d"></a>

## b

**local** · `s-9ecafc9e47fbdf538d892e2d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L83">Original source, line 83</a>

Enclosing declaration: [Ballpark::PyAddDynamicallyOrientedBall](Thunkers.cpp.md#s-ac6f6abb5d54b6da15b7a733)

```cpp
Ball* b = AddDynamicallyOrientedBall(
		srcId,
		mass,
		radius,
		maxVel,
		maxAngularSpeed,
		isFree != 0,
		isGlobal != 0,
		isMassive != 0,
		isInteractive != 0,
		isSpaceJunk != 0,
		x, y, z,
		vx, vy, vz,
		0.0f, 0.0f, 0.0f, 1.0f,
		0.0f, 0.0f, 0.0f,
		agility,
		angularAgility,
		speedFraction );
```

```json
{
  "initializer": "AddDynamicallyOrientedBall(\n\t\tsrcId,\n\t\tmass,\n\t\tradius,\n\t\tmaxVel,\n\t\tmaxAngularSpeed,\n\t\tisFree != 0,\n\t\tisGlobal != 0,\n\t\tisMassive != 0,\n\t\tisInteractive != 0,\n\t\tisSpaceJunk != 0,\n\t\tx, y, z,\n\t\tvx, vy, vz,\n\t\t0.0f, 0.0f, 0.0f, 1.0f,\n\t\t0.0f, 0.0f, 0.0f,\n\t\tagility,\n\t\tangularAgility,\n\t\tspeedFraction )",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-8f8282715f52c5508793c4f1"></a>

## Ballpark::PyAddOldStyleOrientedBall

**method** · `s-8f8282715f52c5508793c4f1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L113">Original source, line 113</a>

```cpp
PyObject* Ballpark::PyAddOldStyleOrientedBall(
	PyObject* args )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyAddOldStyleOrientedBall
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-0ea6300f328244318ceb7c37"></a>

## args

**parameter** · `s-0ea6300f328244318ceb7c37`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L114">Original source, line 114</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-5539385a96f06057e1592072"></a>

## srcId

**local** · `s-5539385a96f06057e1592072`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L116">Original source, line 116</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-842fb4f80270994fb88d8c1c"></a>

## mass

**local** · `s-842fb4f80270994fb88d8c1c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L117">Original source, line 117</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
double mass;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4d3114c92be73ee89b5f57fb"></a>

## radius

**local** · `s-4d3114c92be73ee89b5f57fb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L118">Original source, line 118</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
float radius;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-24cb0541021509c2a784a631"></a>

## maxVel

**local** · `s-24cb0541021509c2a784a631`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L119">Original source, line 119</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
float maxVel;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-8c256e30cbcca2f714cce019"></a>

## isFree

**local** · `s-8c256e30cbcca2f714cce019`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L120">Original source, line 120</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
int isFree;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-1c1f8a2997896a05bb392607"></a>

## isGlobal

**local** · `s-1c1f8a2997896a05bb392607`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L121">Original source, line 121</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
int isGlobal;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-96154d036d4ad6ee0d2f26ed"></a>

## isMassive

**local** · `s-96154d036d4ad6ee0d2f26ed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L122">Original source, line 122</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
int isMassive;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-bb0849294f31d25865563af5"></a>

## isInteractive

**local** · `s-bb0849294f31d25865563af5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L123">Original source, line 123</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
int isInteractive;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-5e386d728236cebdd3944db1"></a>

## isSpaceJunk

**local** · `s-5e386d728236cebdd3944db1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L124">Original source, line 124</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
int isSpaceJunk;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-d9db1fc63dcd00d4b28be89a"></a>

## x

**local** · `s-d9db1fc63dcd00d4b28be89a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L125">Original source, line 125</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
double x;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-e138a8cdbc6ca01cc388fd41"></a>

## y

**local** · `s-e138a8cdbc6ca01cc388fd41`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L126">Original source, line 126</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
double y;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-732dd157484330b534cdde40"></a>

## z

**local** · `s-732dd157484330b534cdde40`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L127">Original source, line 127</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
double z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-f40f566a2040f8a8d8924f8a"></a>

## vx

**local** · `s-f40f566a2040f8a8d8924f8a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L128">Original source, line 128</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
double vx;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-0ea970c5e0cfb1c20c751d2a"></a>

## vy

**local** · `s-0ea970c5e0cfb1c20c751d2a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L129">Original source, line 129</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
double vy;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-d32a912ad01310db31b6510a"></a>

## vz

**local** · `s-d32a912ad01310db31b6510a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L130">Original source, line 130</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
double vz;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-66866460f4b5229f365b6325"></a>

## agility

**local** · `s-66866460f4b5229f365b6325`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L131">Original source, line 131</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
float agility;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-ae3e509b2c6d046768bc547b"></a>

## speedFraction

**local** · `s-ae3e509b2c6d046768bc547b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L132">Original source, line 132</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
float speedFraction;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-a1ecc8eff14bb0cb30b8b72c"></a>

## b

**local** · `s-a1ecc8eff14bb0cb30b8b72c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L143">Original source, line 143</a>

Enclosing declaration: [Ballpark::PyAddOldStyleOrientedBall](Thunkers.cpp.md#s-8f8282715f52c5508793c4f1)

```cpp
Ball* b = AddOldStyleOrientedBall( srcId, mass, radius, maxVel, isFree != 0, isGlobal != 0, isMassive != 0, isInteractive != 0, isSpaceJunk != 0, x, y, z, vx, vy, vz, agility, speedFraction );
```

```json
{
  "initializer": "AddOldStyleOrientedBall( srcId, mass, radius, maxVel, isFree != 0, isGlobal != 0, isMassive != 0, isInteractive != 0, isSpaceJunk != 0, x, y, z, vx, vy, vz, agility, speedFraction )",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-3470510053348919dfa3ceaf"></a>

## Ballpark::PyAddBall

**method** · `s-3470510053348919dfa3ceaf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L150">Original source, line 150</a>

```cpp
PyObject* Ballpark::PyAddBall(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyAddBall
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-395b21628183ef5b193fadd2"></a>

## args

**parameter** · `s-395b21628183ef5b193fadd2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L151">Original source, line 151</a>

Enclosing declaration: [Ballpark::PyAddBall](Thunkers.cpp.md#s-3470510053348919dfa3ceaf)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-fd66a52a9e1b9d78802a3283"></a>

## b

**local** · `s-fd66a52a9e1b9d78802a3283`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L154">Original source, line 154</a>

Enclosing declaration: [Ballpark::PyAddBall](Thunkers.cpp.md#s-3470510053348919dfa3ceaf)

```cpp
Ball* b = nullptr;
```

```json
{
  "initializer": "nullptr",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-7124de9ea0224597eb5d74f8"></a>

## Ballpark::PyAddCapsule

**method** · `s-7124de9ea0224597eb5d74f8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L162">Original source, line 162</a>

```cpp
PyObject* Ballpark::PyAddCapsule(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-bccb4cb6b26021fd3d7d57de"></a>

## args

**parameter** · `s-bccb4cb6b26021fd3d7d57de`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L163">Original source, line 163</a>

Enclosing declaration: [Ballpark::PyAddCapsule](Thunkers.cpp.md#s-7124de9ea0224597eb5d74f8)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-314b63780828a2f8e7f62db5"></a>

## srcId

**local** · `s-314b63780828a2f8e7f62db5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L166">Original source, line 166</a>

Enclosing declaration: [Ballpark::PyAddCapsule](Thunkers.cpp.md#s-7124de9ea0224597eb5d74f8)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-86491c9c049d14ce1d99f5c0"></a>

## parentId

**local** · `s-86491c9c049d14ce1d99f5c0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L167">Original source, line 167</a>

Enclosing declaration: [Ballpark::PyAddCapsule](Thunkers.cpp.md#s-7124de9ea0224597eb5d74f8)

```cpp
ID parentId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-af8d015bd93a576bbfe4bc46"></a>

## ax

**local** · `s-af8d015bd93a576bbfe4bc46`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L169">Original source, line 169</a>

Enclosing declaration: [Ballpark::PyAddCapsule](Thunkers.cpp.md#s-7124de9ea0224597eb5d74f8)

```cpp
double ax;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-3d3fb3100ef59a75583cfd85"></a>

## ay

**local** · `s-3d3fb3100ef59a75583cfd85`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L170">Original source, line 170</a>

Enclosing declaration: [Ballpark::PyAddCapsule](Thunkers.cpp.md#s-7124de9ea0224597eb5d74f8)

```cpp
double ay;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-eb595fdaaf8ebe5a05790937"></a>

## az

**local** · `s-eb595fdaaf8ebe5a05790937`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L171">Original source, line 171</a>

Enclosing declaration: [Ballpark::PyAddCapsule](Thunkers.cpp.md#s-7124de9ea0224597eb5d74f8)

```cpp
double az;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-18f7be2dcc28e430bdb39f35"></a>

## bx

**local** · `s-18f7be2dcc28e430bdb39f35`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L173">Original source, line 173</a>

Enclosing declaration: [Ballpark::PyAddCapsule](Thunkers.cpp.md#s-7124de9ea0224597eb5d74f8)

```cpp
double bx;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-c328ffa31b02bb5eff17c602"></a>

## by

**local** · `s-c328ffa31b02bb5eff17c602`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L174">Original source, line 174</a>

Enclosing declaration: [Ballpark::PyAddCapsule](Thunkers.cpp.md#s-7124de9ea0224597eb5d74f8)

```cpp
double by;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-dd44b0f6bfed584718c0a6c9"></a>

## bz

**local** · `s-dd44b0f6bfed584718c0a6c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L175">Original source, line 175</a>

Enclosing declaration: [Ballpark::PyAddCapsule](Thunkers.cpp.md#s-7124de9ea0224597eb5d74f8)

```cpp
double bz;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-6efe21d463015c92464275f5"></a>

## radius

**local** · `s-6efe21d463015c92464275f5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L177">Original source, line 177</a>

Enclosing declaration: [Ballpark::PyAddCapsule](Thunkers.cpp.md#s-7124de9ea0224597eb5d74f8)

```cpp
float radius;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-3d248ac40947c7cb98774ae9"></a>

## c

**local** · `s-3d248ac40947c7cb98774ae9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L188">Original source, line 188</a>

Enclosing declaration: [Ballpark::PyAddCapsule](Thunkers.cpp.md#s-7124de9ea0224597eb5d74f8)

```cpp
Capsule *c = AddCapsule(
		srcId,
		parentId,
		ax, ay, az,
		bx, by, bz,
		radius);
```

```json
{
  "initializer": "AddCapsule(\n\t\tsrcId,\n\t\tparentId,\n\t\tax, ay, az,\n\t\tbx, by, bz,\n\t\tradius)",
  "role": "declaration",
  "type": "Capsule"
}
```

<a id="s-0bb5008e6b3b6eab4400e4ee"></a>

## Ballpark::PyAddOrientedBox

**method** · `s-0bb5008e6b3b6eab4400e4ee`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L197">Original source, line 197</a>

```cpp
PyObject* Ballpark::PyAddOrientedBox(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-954c5d0549fc9f4864ed81ed"></a>

## args

**parameter** · `s-954c5d0549fc9f4864ed81ed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L198">Original source, line 198</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-66a0dcc6748ddeb66996c05c"></a>

## srcId

**local** · `s-66a0dcc6748ddeb66996c05c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L201">Original source, line 201</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-748e09a59220db5138289d23"></a>

## parentId

**local** · `s-748e09a59220db5138289d23`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L202">Original source, line 202</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
ID parentId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-8606e36f23aae39a932d84f1"></a>

## corner\_0

**local** · `s-8606e36f23aae39a932d84f1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L204">Original source, line 204</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
double corner_0;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-e87fc0ff37e97ffc95e9f6f9"></a>

## corner\_1

**local** · `s-e87fc0ff37e97ffc95e9f6f9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L205">Original source, line 205</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
double corner_1;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-78d6af2d61d135302b8f6a9a"></a>

## corner\_2

**local** · `s-78d6af2d61d135302b8f6a9a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L206">Original source, line 206</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
double corner_2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-dc66e51196c0686b52ab42b1"></a>

## x0

**local** · `s-dc66e51196c0686b52ab42b1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L208">Original source, line 208</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
double x0;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-dd6d19926396b6b1ecef02ff"></a>

## x1

**local** · `s-dd6d19926396b6b1ecef02ff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L209">Original source, line 209</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
double x1;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-d6336c7ac7db7989cba8f17b"></a>

## x2

**local** · `s-d6336c7ac7db7989cba8f17b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L210">Original source, line 210</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
double x2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-c0df7da46740b5a83672c530"></a>

## y0

**local** · `s-c0df7da46740b5a83672c530`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L212">Original source, line 212</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
double y0;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-c262ac711f6015d549079492"></a>

## y1

**local** · `s-c262ac711f6015d549079492`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L213">Original source, line 213</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
double y1;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-41ee4be124fe65785d7dcc15"></a>

## y2

**local** · `s-41ee4be124fe65785d7dcc15`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L214">Original source, line 214</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
double y2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-133bb9de17893da76656b1a5"></a>

## z0

**local** · `s-133bb9de17893da76656b1a5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L216">Original source, line 216</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
double z0;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-5835d33fe436fc155dce1996"></a>

## z1

**local** · `s-5835d33fe436fc155dce1996`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L217">Original source, line 217</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
double z1;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-6dfd642e7be89593a50c17c4"></a>

## z2

**local** · `s-6dfd642e7be89593a50c17c4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L218">Original source, line 218</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
double z2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-d17f8e4315bb95684abd68b5"></a>

## b

**local** · `s-d17f8e4315bb95684abd68b5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L230">Original source, line 230</a>

Enclosing declaration: [Ballpark::PyAddOrientedBox](Thunkers.cpp.md#s-0bb5008e6b3b6eab4400e4ee)

```cpp
OrientedBox *b = AddOrientedBox(
		srcId,
		parentId,
		corner_0, corner_1, corner_2,
		x0, x1, x2,
		y0, y1, y2,
		z0, z1, z2);
```

```json
{
  "initializer": "AddOrientedBox(\n\t\tsrcId,\n\t\tparentId,\n\t\tcorner_0, corner_1, corner_2,\n\t\tx0, x1, x2,\n\t\ty0, y1, y2,\n\t\tz0, z1, z2)",
  "role": "declaration",
  "type": "OrientedBox"
}
```

<a id="s-d1d4eac19526f86121510f62"></a>

## Ballpark::PyFollowBall

**method** · `s-d1d4eac19526f86121510f62`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L244">Original source, line 244</a>

```cpp
PyObject* Ballpark::PyFollowBall(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyFollowBall
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-854e98afe5ef2fb9420804dc"></a>

## args

**parameter** · `s-854e98afe5ef2fb9420804dc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L245">Original source, line 245</a>

Enclosing declaration: [Ballpark::PyFollowBall](Thunkers.cpp.md#s-d1d4eac19526f86121510f62)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-e1da92629b85a8a9694f2b48"></a>

## srcId

**local** · `s-e1da92629b85a8a9694f2b48`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L248">Original source, line 248</a>

Enclosing declaration: [Ballpark::PyFollowBall](Thunkers.cpp.md#s-d1d4eac19526f86121510f62)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-92de0dddca2335592ec4f166"></a>

## dstId

**local** · `s-92de0dddca2335592ec4f166`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L249">Original source, line 249</a>

Enclosing declaration: [Ballpark::PyFollowBall](Thunkers.cpp.md#s-d1d4eac19526f86121510f62)

```cpp
ID dstId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-048cd090ec9c71f7061a8307"></a>

## range

**local** · `s-048cd090ec9c71f7061a8307`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L250">Original source, line 250</a>

Enclosing declaration: [Ballpark::PyFollowBall](Thunkers.cpp.md#s-d1d4eac19526f86121510f62)

```cpp
float range = 1.0;
```

```json
{
  "initializer": "1.0",
  "role": "declaration",
  "type": "float"
}
```

<a id="s-e1f31eb7c768636bda628447"></a>

## stamp

**local** · `s-e1f31eb7c768636bda628447`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L251">Original source, line 251</a>

Enclosing declaration: [Ballpark::PyFollowBall](Thunkers.cpp.md#s-d1d4eac19526f86121510f62)

```cpp
int stamp = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-23823f7f4520132be6602555"></a>

## Py\_INCREF

**macro\_use** · `s-23823f7f4520132be6602555`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L268">Original source, line 268</a>

Enclosing declaration: [Ballpark::PyFollowBall](Thunkers.cpp.md#s-d1d4eac19526f86121510f62)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-1af2b728c2d260ecfa8d3cd7"></a>

## Py\_None

**macro\_use** · `s-1af2b728c2d260ecfa8d3cd7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L268">Original source, line 268</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-23823f7f4520132be6602555)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-d9cf8dc4d7c44fba6519f68e"></a>

## Py\_None

**macro\_use** · `s-d9cf8dc4d7c44fba6519f68e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L269">Original source, line 269</a>

Enclosing declaration: [Ballpark::PyFollowBall](Thunkers.cpp.md#s-d1d4eac19526f86121510f62)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-42a3855f01c2f4cde3a94eef"></a>

## Ballpark::PyMissileFollow

**method** · `s-42a3855f01c2f4cde3a94eef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L275">Original source, line 275</a>

```cpp
PyObject* Ballpark::PyMissileFollow(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyMissileFollow
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-a83a76e11998e09c90abd81e"></a>

## args

**parameter** · `s-a83a76e11998e09c90abd81e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L276">Original source, line 276</a>

Enclosing declaration: [Ballpark::PyMissileFollow](Thunkers.cpp.md#s-42a3855f01c2f4cde3a94eef)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-9ebc6864a05947711c12e283"></a>

## srcId

**local** · `s-9ebc6864a05947711c12e283`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L279">Original source, line 279</a>

Enclosing declaration: [Ballpark::PyMissileFollow](Thunkers.cpp.md#s-42a3855f01c2f4cde3a94eef)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-80bdbeb7ffe64d7b227311b9"></a>

## dstId

**local** · `s-80bdbeb7ffe64d7b227311b9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L280">Original source, line 280</a>

Enclosing declaration: [Ballpark::PyMissileFollow](Thunkers.cpp.md#s-42a3855f01c2f4cde3a94eef)

```cpp
ID dstId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-74a352689f379c880b2452c4"></a>

## ownerId

**local** · `s-74a352689f379c880b2452c4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L281">Original source, line 281</a>

Enclosing declaration: [Ballpark::PyMissileFollow](Thunkers.cpp.md#s-42a3855f01c2f4cde3a94eef)

```cpp
ID ownerId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-7af855e31a14ddacdb211124"></a>

## Py\_INCREF

**macro\_use** · `s-7af855e31a14ddacdb211124`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L298">Original source, line 298</a>

Enclosing declaration: [Ballpark::PyMissileFollow](Thunkers.cpp.md#s-42a3855f01c2f4cde3a94eef)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-c667c0e599d91b6c23febbab"></a>

## Py\_None

**macro\_use** · `s-c667c0e599d91b6c23febbab`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L298">Original source, line 298</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-7af855e31a14ddacdb211124)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-f741688231258787f19ab8ac"></a>

## Py\_None

**macro\_use** · `s-f741688231258787f19ab8ac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L299">Original source, line 299</a>

Enclosing declaration: [Ballpark::PyMissileFollow](Thunkers.cpp.md#s-42a3855f01c2f4cde3a94eef)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-5c5efad7a26613c0b56cc8e0"></a>

## Ballpark::PyAddMushroom

**method** · `s-5c5efad7a26613c0b56cc8e0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L306">Original source, line 306</a>

```cpp
PyObject* Ballpark::PyAddMushroom(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyAddMushroom
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-ee693bdf38b3c17c4acf6bac"></a>

## args

**parameter** · `s-ee693bdf38b3c17c4acf6bac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L307">Original source, line 307</a>

Enclosing declaration: [Ballpark::PyAddMushroom](Thunkers.cpp.md#s-5c5efad7a26613c0b56cc8e0)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-6ca1e73eae57a610a682efcf"></a>

## ownerId

**local** · `s-6ca1e73eae57a610a682efcf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L310">Original source, line 310</a>

Enclosing declaration: [Ballpark::PyAddMushroom](Thunkers.cpp.md#s-5c5efad7a26613c0b56cc8e0)

```cpp
ID ownerId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-55888fc7402bf8865730da52"></a>

## range

**local** · `s-55888fc7402bf8865730da52`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L311">Original source, line 311</a>

Enclosing declaration: [Ballpark::PyAddMushroom](Thunkers.cpp.md#s-5c5efad7a26613c0b56cc8e0)

```cpp
float range;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-6775534f9f4de67d6aef681e"></a>

## time

**local** · `s-6775534f9f4de67d6aef681e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L312">Original source, line 312</a>

Enclosing declaration: [Ballpark::PyAddMushroom](Thunkers.cpp.md#s-5c5efad7a26613c0b56cc8e0)

```cpp
double time;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-cd59f6e5344aeda2bde8ca49"></a>

## Py\_INCREF

**macro\_use** · `s-cd59f6e5344aeda2bde8ca49`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L323">Original source, line 323</a>

Enclosing declaration: [Ballpark::PyAddMushroom](Thunkers.cpp.md#s-5c5efad7a26613c0b56cc8e0)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-8e1d1608b32ff5d9a46e5e4c"></a>

## Py\_None

**macro\_use** · `s-8e1d1608b32ff5d9a46e5e4c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L323">Original source, line 323</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-cd59f6e5344aeda2bde8ca49)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-d63e454de0aa974f710ffd9b"></a>

## Py\_None

**macro\_use** · `s-d63e454de0aa974f710ffd9b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L324">Original source, line 324</a>

Enclosing declaration: [Ballpark::PyAddMushroom](Thunkers.cpp.md#s-5c5efad7a26613c0b56cc8e0)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-eef1453a9909798db16a86a1"></a>

## Ballpark::PyOrbit

**method** · `s-eef1453a9909798db16a86a1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L330">Original source, line 330</a>

```cpp
PyObject* Ballpark::PyOrbit(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyOrbit
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-5347cbc1098b780da48dd101"></a>

## args

**parameter** · `s-5347cbc1098b780da48dd101`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L331">Original source, line 331</a>

Enclosing declaration: [Ballpark::PyOrbit](Thunkers.cpp.md#s-eef1453a9909798db16a86a1)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-5870f0171dba38f4b57396ba"></a>

## srcId

**local** · `s-5870f0171dba38f4b57396ba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L334">Original source, line 334</a>

Enclosing declaration: [Ballpark::PyOrbit](Thunkers.cpp.md#s-eef1453a9909798db16a86a1)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-b1c7771c9f41f67af4763386"></a>

## dstId

**local** · `s-b1c7771c9f41f67af4763386`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L335">Original source, line 335</a>

Enclosing declaration: [Ballpark::PyOrbit](Thunkers.cpp.md#s-eef1453a9909798db16a86a1)

```cpp
ID dstId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-9b28125c7d540d3258c58348"></a>

## range

**local** · `s-9b28125c7d540d3258c58348`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L336">Original source, line 336</a>

Enclosing declaration: [Ballpark::PyOrbit](Thunkers.cpp.md#s-eef1453a9909798db16a86a1)

```cpp
float range = 1.0;
```

```json
{
  "initializer": "1.0",
  "role": "declaration",
  "type": "float"
}
```

<a id="s-7cc9b5cb70e27166da2d2e1d"></a>

## Py\_INCREF

**macro\_use** · `s-7cc9b5cb70e27166da2d2e1d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L353">Original source, line 353</a>

Enclosing declaration: [Ballpark::PyOrbit](Thunkers.cpp.md#s-eef1453a9909798db16a86a1)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-6c4355597bdf132f29f4f753"></a>

## Py\_None

**macro\_use** · `s-6c4355597bdf132f29f4f753`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L353">Original source, line 353</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-7cc9b5cb70e27166da2d2e1d)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-a7bc8f8781af0f7d238666fa"></a>

## Py\_None

**macro\_use** · `s-a7bc8f8781af0f7d238666fa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L354">Original source, line 354</a>

Enclosing declaration: [Ballpark::PyOrbit](Thunkers.cpp.md#s-eef1453a9909798db16a86a1)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-77da518da40b007489fc3a10"></a>

## Ballpark::PyWarpTo

**method** · `s-77da518da40b007489fc3a10`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L360">Original source, line 360</a>

```cpp
PyObject* Ballpark::PyWarpTo(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyWarpTo
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-9dfdc48722e9727a58db1fa6"></a>

## args

**parameter** · `s-9dfdc48722e9727a58db1fa6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L361">Original source, line 361</a>

Enclosing declaration: [Ballpark::PyWarpTo](Thunkers.cpp.md#s-77da518da40b007489fc3a10)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-e806a50cd6ac4ff430921067"></a>

## srcId

**local** · `s-e806a50cd6ac4ff430921067`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L364">Original source, line 364</a>

Enclosing declaration: [Ballpark::PyWarpTo](Thunkers.cpp.md#s-77da518da40b007489fc3a10)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-a53be71760b08d60678c0b9e"></a>

## x

**local** · `s-a53be71760b08d60678c0b9e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L365">Original source, line 365</a>

Enclosing declaration: [Ballpark::PyWarpTo](Thunkers.cpp.md#s-77da518da40b007489fc3a10)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-a060c042e872f3d6d17cfe2e"></a>

## y

**local** · `s-a060c042e872f3d6d17cfe2e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L365">Original source, line 365</a>

Enclosing declaration: [Ballpark::PyWarpTo](Thunkers.cpp.md#s-77da518da40b007489fc3a10)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-72b1395719551a9763bf70af"></a>

## z

**local** · `s-72b1395719551a9763bf70af`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L365">Original source, line 365</a>

Enclosing declaration: [Ballpark::PyWarpTo](Thunkers.cpp.md#s-77da518da40b007489fc3a10)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4e587706c3bb7aae59518112"></a>

## minRange

**local** · `s-4e587706c3bb7aae59518112`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L366">Original source, line 366</a>

Enclosing declaration: [Ballpark::PyWarpTo](Thunkers.cpp.md#s-77da518da40b007489fc3a10)

```cpp
double minRange = 20000.0;
```

```json
{
  "initializer": "20000.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-1897826dcb549a4cecd05722"></a>

## warpFactor

**local** · `s-1897826dcb549a4cecd05722`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L367">Original source, line 367</a>

Enclosing declaration: [Ballpark::PyWarpTo](Thunkers.cpp.md#s-77da518da40b007489fc3a10)

```cpp
int warpFactor = 20;
```

```json
{
  "initializer": "20",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-bbbc2f64434ec7e0f0dcd1a3"></a>

## Py\_INCREF

**macro\_use** · `s-bbbc2f64434ec7e0f0dcd1a3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L381">Original source, line 381</a>

Enclosing declaration: [Ballpark::PyWarpTo](Thunkers.cpp.md#s-77da518da40b007489fc3a10)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-fa9dcaa50aa38a82607cc9fa"></a>

## Py\_None

**macro\_use** · `s-fa9dcaa50aa38a82607cc9fa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L381">Original source, line 381</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-bbbc2f64434ec7e0f0dcd1a3)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-11289c22eabf92fa814fc15d"></a>

## Py\_None

**macro\_use** · `s-11289c22eabf92fa814fc15d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L382">Original source, line 382</a>

Enclosing declaration: [Ballpark::PyWarpTo](Thunkers.cpp.md#s-77da518da40b007489fc3a10)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-f67d1486049bb78ebddcd289"></a>

## Ballpark::PyEntityWarpIn

**method** · `s-f67d1486049bb78ebddcd289`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L389">Original source, line 389</a>

```cpp
PyObject* Ballpark::PyEntityWarpIn(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyEntityWarpIn
```

```text
//---------------------------------------------------------------------------------------
```

```text
// const ID& srcId, double dst_x, double dst_y, double dst_z
```

<a id="s-7c5b57bd5613a18c312d7bba"></a>

## args

**parameter** · `s-7c5b57bd5613a18c312d7bba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L390">Original source, line 390</a>

Enclosing declaration: [Ballpark::PyEntityWarpIn](Thunkers.cpp.md#s-f67d1486049bb78ebddcd289)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-882ebda721d835a7c2ee8072"></a>

## srcId

**local** · `s-882ebda721d835a7c2ee8072`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L393">Original source, line 393</a>

Enclosing declaration: [Ballpark::PyEntityWarpIn](Thunkers.cpp.md#s-f67d1486049bb78ebddcd289)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-3fe0bb46f2f61facc1a4d095"></a>

## x

**local** · `s-3fe0bb46f2f61facc1a4d095`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L394">Original source, line 394</a>

Enclosing declaration: [Ballpark::PyEntityWarpIn](Thunkers.cpp.md#s-f67d1486049bb78ebddcd289)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-b5adfe4867559c726c0198cf"></a>

## y

**local** · `s-b5adfe4867559c726c0198cf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L394">Original source, line 394</a>

Enclosing declaration: [Ballpark::PyEntityWarpIn](Thunkers.cpp.md#s-f67d1486049bb78ebddcd289)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-b6bca21f16345f02b9d43020"></a>

## z

**local** · `s-b6bca21f16345f02b9d43020`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L394">Original source, line 394</a>

Enclosing declaration: [Ballpark::PyEntityWarpIn](Thunkers.cpp.md#s-f67d1486049bb78ebddcd289)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-a94e5d9c64d4a4372851e5bd"></a>

## warpFactor

**local** · `s-a94e5d9c64d4a4372851e5bd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L395">Original source, line 395</a>

Enclosing declaration: [Ballpark::PyEntityWarpIn](Thunkers.cpp.md#s-f67d1486049bb78ebddcd289)

```cpp
int warpFactor;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-d7273a6e1ec7055b7cee3db3"></a>

## Py\_INCREF

**macro\_use** · `s-d7273a6e1ec7055b7cee3db3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L408">Original source, line 408</a>

Enclosing declaration: [Ballpark::PyEntityWarpIn](Thunkers.cpp.md#s-f67d1486049bb78ebddcd289)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-2e00390b814f452b872989a7"></a>

## Py\_None

**macro\_use** · `s-2e00390b814f452b872989a7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L408">Original source, line 408</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-d7273a6e1ec7055b7cee3db3)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-651af829656c304c9b09f638"></a>

## Py\_None

**macro\_use** · `s-651af829656c304c9b09f638`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L409">Original source, line 409</a>

Enclosing declaration: [Ballpark::PyEntityWarpIn](Thunkers.cpp.md#s-f67d1486049bb78ebddcd289)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-638eeb7ca40a8af9b62c9ff7"></a>

## Ballpark::PyAdjustTimes

**method** · `s-638eeb7ca40a8af9b62c9ff7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L416">Original source, line 416</a>

```cpp
PyObject* Ballpark::PyAdjustTimes(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyAdjustTimes
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-e9de6e941fbaebbc9eead06d"></a>

## args

**parameter** · `s-e9de6e941fbaebbc9eead06d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L417">Original source, line 417</a>

Enclosing declaration: [Ballpark::PyAdjustTimes](Thunkers.cpp.md#s-638eeb7ca40a8af9b62c9ff7)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-960b1273b78b35938bdcbeef"></a>

## timeDelta

**local** · `s-960b1273b78b35938bdcbeef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L420">Original source, line 420</a>

Enclosing declaration: [Ballpark::PyAdjustTimes](Thunkers.cpp.md#s-638eeb7ca40a8af9b62c9ff7)

```cpp
Be::Time timeDelta;
```

```json
{
  "role": "declaration",
  "type": "Be::Time"
}
```

<a id="s-e77ef2ab4194e9fbc817a69a"></a>

## Py\_RETURN\_NONE

**macro\_use** · `s-e77ef2ab4194e9fbc817a69a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L429">Original source, line 429</a>

Enclosing declaration: [Ballpark::PyAdjustTimes](Thunkers.cpp.md#s-638eeb7ca40a8af9b62c9ff7)

```cpp
Py_RETURN_NONE
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-b67387b7a4011ec001ba8c68"></a>

## Ballpark::PyGotoPoint

**method** · `s-b67387b7a4011ec001ba8c68`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L435">Original source, line 435</a>

```cpp
PyObject* Ballpark::PyGotoPoint(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyGotoPoint
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-a8f58646076a885bc654d287"></a>

## args

**parameter** · `s-a8f58646076a885bc654d287`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L436">Original source, line 436</a>

Enclosing declaration: [Ballpark::PyGotoPoint](Thunkers.cpp.md#s-b67387b7a4011ec001ba8c68)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-2bc5914e86992998716d74df"></a>

## srcId

**local** · `s-2bc5914e86992998716d74df`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L439">Original source, line 439</a>

Enclosing declaration: [Ballpark::PyGotoPoint](Thunkers.cpp.md#s-b67387b7a4011ec001ba8c68)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-66e17105053c924485bca10b"></a>

## x

**local** · `s-66e17105053c924485bca10b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L440">Original source, line 440</a>

Enclosing declaration: [Ballpark::PyGotoPoint](Thunkers.cpp.md#s-b67387b7a4011ec001ba8c68)

```cpp
double x;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-83386db7c0a1447833bcec78"></a>

## y

**local** · `s-83386db7c0a1447833bcec78`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L441">Original source, line 441</a>

Enclosing declaration: [Ballpark::PyGotoPoint](Thunkers.cpp.md#s-b67387b7a4011ec001ba8c68)

```cpp
double y;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-b008588fe98f96258b7c11ce"></a>

## z

**local** · `s-b008588fe98f96258b7c11ce`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L442">Original source, line 442</a>

Enclosing declaration: [Ballpark::PyGotoPoint](Thunkers.cpp.md#s-b67387b7a4011ec001ba8c68)

```cpp
double z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-dd9bcb52dff10a842123d777"></a>

## Py\_INCREF

**macro\_use** · `s-dd9bcb52dff10a842123d777`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L454">Original source, line 454</a>

Enclosing declaration: [Ballpark::PyGotoPoint](Thunkers.cpp.md#s-b67387b7a4011ec001ba8c68)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-f5424c494e7f832c10bcd3e3"></a>

## Py\_None

**macro\_use** · `s-f5424c494e7f832c10bcd3e3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L454">Original source, line 454</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-dd9bcb52dff10a842123d777)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-4124c3adfe85041d7cdf3051"></a>

## Py\_None

**macro\_use** · `s-4124c3adfe85041d7cdf3051`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L455">Original source, line 455</a>

Enclosing declaration: [Ballpark::PyGotoPoint](Thunkers.cpp.md#s-b67387b7a4011ec001ba8c68)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-2589a8d2e0f7eb29c3256fc0"></a>

## Ballpark::PyGotoDirection

**method** · `s-2589a8d2e0f7eb29c3256fc0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L461">Original source, line 461</a>

```cpp
PyObject* Ballpark::PyGotoDirection(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyGotoDirection
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-f5b03b47fe6c27d0f5c0a81b"></a>

## args

**parameter** · `s-f5b03b47fe6c27d0f5c0a81b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L462">Original source, line 462</a>

Enclosing declaration: [Ballpark::PyGotoDirection](Thunkers.cpp.md#s-2589a8d2e0f7eb29c3256fc0)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-05bbc904139ad2718e25d9c1"></a>

## srcId

**local** · `s-05bbc904139ad2718e25d9c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L465">Original source, line 465</a>

Enclosing declaration: [Ballpark::PyGotoDirection](Thunkers.cpp.md#s-2589a8d2e0f7eb29c3256fc0)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-5c5c3baa9c7a8b99ccf83410"></a>

## x

**local** · `s-5c5c3baa9c7a8b99ccf83410`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L466">Original source, line 466</a>

Enclosing declaration: [Ballpark::PyGotoDirection](Thunkers.cpp.md#s-2589a8d2e0f7eb29c3256fc0)

```cpp
double x;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-913222356db9cdee285a86f5"></a>

## y

**local** · `s-913222356db9cdee285a86f5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L467">Original source, line 467</a>

Enclosing declaration: [Ballpark::PyGotoDirection](Thunkers.cpp.md#s-2589a8d2e0f7eb29c3256fc0)

```cpp
double y;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-095e6e854ba2b5ff41b715f2"></a>

## z

**local** · `s-095e6e854ba2b5ff41b715f2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L468">Original source, line 468</a>

Enclosing declaration: [Ballpark::PyGotoDirection](Thunkers.cpp.md#s-2589a8d2e0f7eb29c3256fc0)

```cpp
double z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-f00eaa484dafe5bbedcb6e37"></a>

## Py\_INCREF

**macro\_use** · `s-f00eaa484dafe5bbedcb6e37`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L480">Original source, line 480</a>

Enclosing declaration: [Ballpark::PyGotoDirection](Thunkers.cpp.md#s-2589a8d2e0f7eb29c3256fc0)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-59e4ec45552764bdcd5465e7"></a>

## Py\_None

**macro\_use** · `s-59e4ec45552764bdcd5465e7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L480">Original source, line 480</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-f00eaa484dafe5bbedcb6e37)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-06617ef4d33748c0d56f9ff2"></a>

## Py\_None

**macro\_use** · `s-06617ef4d33748c0d56f9ff2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L481">Original source, line 481</a>

Enclosing declaration: [Ballpark::PyGotoDirection](Thunkers.cpp.md#s-2589a8d2e0f7eb29c3256fc0)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-5880415b888da1af5ee7adfe"></a>

## Ballpark::PySetBallMass

**method** · `s-5880415b888da1af5ee7adfe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L487">Original source, line 487</a>

```cpp
PyObject* Ballpark::PySetBallMass(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetBallMass
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-55eb4ac45f4b2788960b1819"></a>

## args

**parameter** · `s-55eb4ac45f4b2788960b1819`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L488">Original source, line 488</a>

Enclosing declaration: [Ballpark::PySetBallMass](Thunkers.cpp.md#s-5880415b888da1af5ee7adfe)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-b479e3ac29ff1d024c88b0df"></a>

## srcId

**local** · `s-b479e3ac29ff1d024c88b0df`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L491">Original source, line 491</a>

Enclosing declaration: [Ballpark::PySetBallMass](Thunkers.cpp.md#s-5880415b888da1af5ee7adfe)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-b1c1499cd3f632a9e6469b61"></a>

## mass

**local** · `s-b1c1499cd3f632a9e6469b61`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L492">Original source, line 492</a>

Enclosing declaration: [Ballpark::PySetBallMass](Thunkers.cpp.md#s-5880415b888da1af5ee7adfe)

```cpp
double mass;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-30cb5e40f99315101bba0b48"></a>

## Py\_INCREF

**macro\_use** · `s-30cb5e40f99315101bba0b48`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L502">Original source, line 502</a>

Enclosing declaration: [Ballpark::PySetBallMass](Thunkers.cpp.md#s-5880415b888da1af5ee7adfe)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-ec7af679fd89524c095dfe4e"></a>

## Py\_None

**macro\_use** · `s-ec7af679fd89524c095dfe4e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L502">Original source, line 502</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-30cb5e40f99315101bba0b48)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-5f307efb9ee524429b0a409a"></a>

## Py\_None

**macro\_use** · `s-5f307efb9ee524429b0a409a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L503">Original source, line 503</a>

Enclosing declaration: [Ballpark::PySetBallMass](Thunkers.cpp.md#s-5880415b888da1af5ee7adfe)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-f3020e907de721beb6c2837a"></a>

## Ballpark::PySetBallRigid

**method** · `s-f3020e907de721beb6c2837a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L509">Original source, line 509</a>

```cpp
PyObject* Ballpark::PySetBallRigid(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetBallRigid
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-f2d021fc134f323ce9803d84"></a>

## args

**parameter** · `s-f2d021fc134f323ce9803d84`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L510">Original source, line 510</a>

Enclosing declaration: [Ballpark::PySetBallRigid](Thunkers.cpp.md#s-f3020e907de721beb6c2837a)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-860e4c71a507a3e0108d91e8"></a>

## srcId

**local** · `s-860e4c71a507a3e0108d91e8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L513">Original source, line 513</a>

Enclosing declaration: [Ballpark::PySetBallRigid](Thunkers.cpp.md#s-f3020e907de721beb6c2837a)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-115571942f4b175976b644d0"></a>

## Py\_INCREF

**macro\_use** · `s-115571942f4b175976b644d0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L522">Original source, line 522</a>

Enclosing declaration: [Ballpark::PySetBallRigid](Thunkers.cpp.md#s-f3020e907de721beb6c2837a)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-193b3952d9efa962d299ea0e"></a>

## Py\_None

**macro\_use** · `s-193b3952d9efa962d299ea0e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L522">Original source, line 522</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-115571942f4b175976b644d0)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-1d18245af4086eb5971dabf0"></a>

## Py\_None

**macro\_use** · `s-1d18245af4086eb5971dabf0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L523">Original source, line 523</a>

Enclosing declaration: [Ballpark::PySetBallRigid](Thunkers.cpp.md#s-f3020e907de721beb6c2837a)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-228cf11cc1a96edb7eaaf2c9"></a>

## Ballpark::PySetBallTroll

**method** · `s-228cf11cc1a96edb7eaaf2c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L530">Original source, line 530</a>

```cpp
PyObject* Ballpark::PySetBallTroll(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetBallTroll
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-d83390cbcfc8b0b709de467a"></a>

## args

**parameter** · `s-d83390cbcfc8b0b709de467a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L531">Original source, line 531</a>

Enclosing declaration: [Ballpark::PySetBallTroll](Thunkers.cpp.md#s-228cf11cc1a96edb7eaaf2c9)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-dffd7baa4f207c515df5dd20"></a>

## srcId

**local** · `s-dffd7baa4f207c515df5dd20`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L534">Original source, line 534</a>

Enclosing declaration: [Ballpark::PySetBallTroll](Thunkers.cpp.md#s-228cf11cc1a96edb7eaaf2c9)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-63c4ad21aed9d1ef2f80096c"></a>

## delay

**local** · `s-63c4ad21aed9d1ef2f80096c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L535">Original source, line 535</a>

Enclosing declaration: [Ballpark::PySetBallTroll](Thunkers.cpp.md#s-228cf11cc1a96edb7eaaf2c9)

```cpp
int delay;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-66c603666d25b14ad66ddd7f"></a>

## Py\_INCREF

**macro\_use** · `s-66c603666d25b14ad66ddd7f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L545">Original source, line 545</a>

Enclosing declaration: [Ballpark::PySetBallTroll](Thunkers.cpp.md#s-228cf11cc1a96edb7eaaf2c9)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-61bd14f688093fc178cbca45"></a>

## Py\_None

**macro\_use** · `s-61bd14f688093fc178cbca45`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L545">Original source, line 545</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-66c603666d25b14ad66ddd7f)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-7ae08d584b15f3ee1b1914e2"></a>

## Py\_None

**macro\_use** · `s-7ae08d584b15f3ee1b1914e2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L546">Original source, line 546</a>

Enclosing declaration: [Ballpark::PySetBallTroll](Thunkers.cpp.md#s-228cf11cc1a96edb7eaaf2c9)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-cc9ac3974194e4b4ecccb2c0"></a>

## Ballpark::PySetBallRadius

**method** · `s-cc9ac3974194e4b4ecccb2c0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L552">Original source, line 552</a>

```cpp
PyObject* Ballpark::PySetBallRadius(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetBallRadius
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-7c9ea7ba3c07491e5d00580c"></a>

## args

**parameter** · `s-7c9ea7ba3c07491e5d00580c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L553">Original source, line 553</a>

Enclosing declaration: [Ballpark::PySetBallRadius](Thunkers.cpp.md#s-cc9ac3974194e4b4ecccb2c0)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-3c9b09193b8c35272c65ecf9"></a>

## srcId

**local** · `s-3c9b09193b8c35272c65ecf9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L556">Original source, line 556</a>

Enclosing declaration: [Ballpark::PySetBallRadius](Thunkers.cpp.md#s-cc9ac3974194e4b4ecccb2c0)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-612749251ee9c8743b316d2d"></a>

## radius

**local** · `s-612749251ee9c8743b316d2d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L557">Original source, line 557</a>

Enclosing declaration: [Ballpark::PySetBallRadius](Thunkers.cpp.md#s-cc9ac3974194e4b4ecccb2c0)

```cpp
float radius;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-2a33364e47a8381e1f5af021"></a>

## Py\_INCREF

**macro\_use** · `s-2a33364e47a8381e1f5af021`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L567">Original source, line 567</a>

Enclosing declaration: [Ballpark::PySetBallRadius](Thunkers.cpp.md#s-cc9ac3974194e4b4ecccb2c0)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-c1c8cb095fd02691b343f936"></a>

## Py\_None

**macro\_use** · `s-c1c8cb095fd02691b343f936`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L567">Original source, line 567</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-2a33364e47a8381e1f5af021)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-f60ee72fddf33dff38281e45"></a>

## Py\_None

**macro\_use** · `s-f60ee72fddf33dff38281e45`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L568">Original source, line 568</a>

Enclosing declaration: [Ballpark::PySetBallRadius](Thunkers.cpp.md#s-cc9ac3974194e4b4ecccb2c0)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-c941811ce09403d0751f4fe1"></a>

## Ballpark::PySetMaxSpeed

**method** · `s-c941811ce09403d0751f4fe1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L573">Original source, line 573</a>

```cpp
PyObject* Ballpark::PySetMaxSpeed(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetMaxSpeed
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-1aaf6dd3939262c1142e3f33"></a>

## args

**parameter** · `s-1aaf6dd3939262c1142e3f33`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L574">Original source, line 574</a>

Enclosing declaration: [Ballpark::PySetMaxSpeed](Thunkers.cpp.md#s-c941811ce09403d0751f4fe1)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-067a7d22196ce10facb7b224"></a>

## srcId

**local** · `s-067a7d22196ce10facb7b224`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L577">Original source, line 577</a>

Enclosing declaration: [Ballpark::PySetMaxSpeed](Thunkers.cpp.md#s-c941811ce09403d0751f4fe1)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-43c92cccda1979941c5bcf04"></a>

## speed

**local** · `s-43c92cccda1979941c5bcf04`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L578">Original source, line 578</a>

Enclosing declaration: [Ballpark::PySetMaxSpeed](Thunkers.cpp.md#s-c941811ce09403d0751f4fe1)

```cpp
float speed;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-c1716188300d3bfb53a74dd1"></a>

## Py\_INCREF

**macro\_use** · `s-c1716188300d3bfb53a74dd1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L588">Original source, line 588</a>

Enclosing declaration: [Ballpark::PySetMaxSpeed](Thunkers.cpp.md#s-c941811ce09403d0751f4fe1)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-2416c449301aa25c17858e84"></a>

## Py\_None

**macro\_use** · `s-2416c449301aa25c17858e84`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L588">Original source, line 588</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-c1716188300d3bfb53a74dd1)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-43cfc85274a713c4c31c2fc5"></a>

## Py\_None

**macro\_use** · `s-43cfc85274a713c4c31c2fc5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L589">Original source, line 589</a>

Enclosing declaration: [Ballpark::PySetMaxSpeed](Thunkers.cpp.md#s-c941811ce09403d0751f4fe1)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-e3ab2391f2f6dae652ad29a3"></a>

## Ballpark::PyStop

**method** · `s-e3ab2391f2f6dae652ad29a3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L596">Original source, line 596</a>

```cpp
PyObject* Ballpark::PyStop(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyStop
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-cbf51be1c59ff845c939a9f9"></a>

## args

**parameter** · `s-cbf51be1c59ff845c939a9f9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L597">Original source, line 597</a>

Enclosing declaration: [Ballpark::PyStop](Thunkers.cpp.md#s-e3ab2391f2f6dae652ad29a3)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-91bdebedce82acdfdba25f4a"></a>

## srcId

**local** · `s-91bdebedce82acdfdba25f4a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L600">Original source, line 600</a>

Enclosing declaration: [Ballpark::PyStop](Thunkers.cpp.md#s-e3ab2391f2f6dae652ad29a3)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-27c1d8f883c659f18d6b4aeb"></a>

## Py\_INCREF

**macro\_use** · `s-27c1d8f883c659f18d6b4aeb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L609">Original source, line 609</a>

Enclosing declaration: [Ballpark::PyStop](Thunkers.cpp.md#s-e3ab2391f2f6dae652ad29a3)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-27a5949b19f37154b3b56c0c"></a>

## Py\_None

**macro\_use** · `s-27a5949b19f37154b3b56c0c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L609">Original source, line 609</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-27c1d8f883c659f18d6b4aeb)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-81b8fd1c24a8772ae1382840"></a>

## Py\_None

**macro\_use** · `s-81b8fd1c24a8772ae1382840`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L610">Original source, line 610</a>

Enclosing declaration: [Ballpark::PyStop](Thunkers.cpp.md#s-e3ab2391f2f6dae652ad29a3)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-30689c216eb13f824161605c"></a>

## Ballpark::PyClearAll

**method** · `s-30689c216eb13f824161605c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L617">Original source, line 617</a>

```cpp
PyObject* Ballpark::PyClearAll(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyClearAll
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-f0a9de332ecd930305c29855"></a>

## args

**parameter** · `s-f0a9de332ecd930305c29855`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L618">Original source, line 618</a>

Enclosing declaration: [Ballpark::PyClearAll](Thunkers.cpp.md#s-30689c216eb13f824161605c)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-899ab825f32abb5449912838"></a>

## Py\_INCREF

**macro\_use** · `s-899ab825f32abb5449912838`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L623">Original source, line 623</a>

Enclosing declaration: [Ballpark::PyClearAll](Thunkers.cpp.md#s-30689c216eb13f824161605c)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-c42c3dfebf89cabc16725a3e"></a>

## Py\_None

**macro\_use** · `s-c42c3dfebf89cabc16725a3e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L623">Original source, line 623</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-899ab825f32abb5449912838)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-4a6472aec96cd4a4cd6356ff"></a>

## Py\_None

**macro\_use** · `s-4a6472aec96cd4a4cd6356ff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L624">Original source, line 624</a>

Enclosing declaration: [Ballpark::PyClearAll](Thunkers.cpp.md#s-30689c216eb13f824161605c)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-36c4e36bf60499f03844203e"></a>

## Ballpark::PyStart

**method** · `s-36c4e36bf60499f03844203e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L631">Original source, line 631</a>

```cpp
PyObject* Ballpark::PyStart(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyStart()
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-9634e3802fb3ee8d3cbe981c"></a>

## args

**parameter** · `s-9634e3802fb3ee8d3cbe981c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L632">Original source, line 632</a>

Enclosing declaration: [Ballpark::PyStart](Thunkers.cpp.md#s-36c4e36bf60499f03844203e)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-980e815192b9f4ceb21fd1b0"></a>

## Py\_INCREF

**macro\_use** · `s-980e815192b9f4ceb21fd1b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L637">Original source, line 637</a>

Enclosing declaration: [Ballpark::PyStart](Thunkers.cpp.md#s-36c4e36bf60499f03844203e)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-cfd27a28edad63c3d91eba36"></a>

## Py\_None

**macro\_use** · `s-cfd27a28edad63c3d91eba36`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L637">Original source, line 637</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-980e815192b9f4ceb21fd1b0)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-bb82aadfdfb2de2a7719ba42"></a>

## Py\_None

**macro\_use** · `s-bb82aadfdfb2de2a7719ba42`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L638">Original source, line 638</a>

Enclosing declaration: [Ballpark::PyStart](Thunkers.cpp.md#s-36c4e36bf60499f03844203e)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-fcf4df99a20a5e4fae907900"></a>

## Ballpark::PyPause

**method** · `s-fcf4df99a20a5e4fae907900`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L646">Original source, line 646</a>

```cpp
PyObject* Ballpark::PyPause(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyPause
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-facb766c408974848e1447cf"></a>

## args

**parameter** · `s-facb766c408974848e1447cf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L647">Original source, line 647</a>

Enclosing declaration: [Ballpark::PyPause](Thunkers.cpp.md#s-fcf4df99a20a5e4fae907900)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-b28e19c924a6493909eae814"></a>

## Py\_INCREF

**macro\_use** · `s-b28e19c924a6493909eae814`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L652">Original source, line 652</a>

Enclosing declaration: [Ballpark::PyPause](Thunkers.cpp.md#s-fcf4df99a20a5e4fae907900)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-3b8562e7c013ef7e7f5c220d"></a>

## Py\_None

**macro\_use** · `s-3b8562e7c013ef7e7f5c220d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L652">Original source, line 652</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-b28e19c924a6493909eae814)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-fc6f90ed15eabebfa9e94219"></a>

## Py\_None

**macro\_use** · `s-fc6f90ed15eabebfa9e94219`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L653">Original source, line 653</a>

Enclosing declaration: [Ballpark::PyPause](Thunkers.cpp.md#s-fcf4df99a20a5e4fae907900)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-756da142d2d746813581cb7e"></a>

## Ballpark::PySetBallPosition

**method** · `s-756da142d2d746813581cb7e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L661">Original source, line 661</a>

```cpp
PyObject* Ballpark::PySetBallPosition(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetBallPosition
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-3ae63ad13bbe5c64b7c31e9f"></a>

## args

**parameter** · `s-3ae63ad13bbe5c64b7c31e9f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L662">Original source, line 662</a>

Enclosing declaration: [Ballpark::PySetBallPosition](Thunkers.cpp.md#s-756da142d2d746813581cb7e)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-b4981b37e31684b5bc5ace6e"></a>

## objectId

**local** · `s-b4981b37e31684b5bc5ace6e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L665">Original source, line 665</a>

Enclosing declaration: [Ballpark::PySetBallPosition](Thunkers.cpp.md#s-756da142d2d746813581cb7e)

```cpp
ID objectId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-3512a1a19d3113f73687e868"></a>

## x

**local** · `s-3512a1a19d3113f73687e868`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L666">Original source, line 666</a>

Enclosing declaration: [Ballpark::PySetBallPosition](Thunkers.cpp.md#s-756da142d2d746813581cb7e)

```cpp
double x;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-be975b9d77d03d56f7154ddb"></a>

## y

**local** · `s-be975b9d77d03d56f7154ddb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L667">Original source, line 667</a>

Enclosing declaration: [Ballpark::PySetBallPosition](Thunkers.cpp.md#s-756da142d2d746813581cb7e)

```cpp
double y;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-226a82fe4ece4d5b7f522f30"></a>

## z

**local** · `s-226a82fe4ece4d5b7f522f30`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L668">Original source, line 668</a>

Enclosing declaration: [Ballpark::PySetBallPosition](Thunkers.cpp.md#s-756da142d2d746813581cb7e)

```cpp
double z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-7b93a49576c3b115f6e6119d"></a>

## Py\_INCREF

**macro\_use** · `s-7b93a49576c3b115f6e6119d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L680">Original source, line 680</a>

Enclosing declaration: [Ballpark::PySetBallPosition](Thunkers.cpp.md#s-756da142d2d746813581cb7e)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-81ca466cffbfe15bce1b7ef5"></a>

## Py\_None

**macro\_use** · `s-81ca466cffbfe15bce1b7ef5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L680">Original source, line 680</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-7b93a49576c3b115f6e6119d)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-27bd46d814d85e32113be1f4"></a>

## Py\_None

**macro\_use** · `s-27bd46d814d85e32113be1f4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L681">Original source, line 681</a>

Enclosing declaration: [Ballpark::PySetBallPosition](Thunkers.cpp.md#s-756da142d2d746813581cb7e)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-8a0a224fc8eae311a37b325f"></a>

## Ballpark::PySetBallAgility

**method** · `s-8a0a224fc8eae311a37b325f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L687">Original source, line 687</a>

```cpp
PyObject* Ballpark::PySetBallAgility(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetBallAgility
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-05cdd0fb2c0d6b88ad4e2aad"></a>

## args

**parameter** · `s-05cdd0fb2c0d6b88ad4e2aad`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L688">Original source, line 688</a>

Enclosing declaration: [Ballpark::PySetBallAgility](Thunkers.cpp.md#s-8a0a224fc8eae311a37b325f)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-68d954ad744085e9e700dcde"></a>

## objectId

**local** · `s-68d954ad744085e9e700dcde`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L691">Original source, line 691</a>

Enclosing declaration: [Ballpark::PySetBallAgility](Thunkers.cpp.md#s-8a0a224fc8eae311a37b325f)

```cpp
ID objectId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-e05d74b4d4d903e7ec27623b"></a>

## agility

**local** · `s-e05d74b4d4d903e7ec27623b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L692">Original source, line 692</a>

Enclosing declaration: [Ballpark::PySetBallAgility](Thunkers.cpp.md#s-8a0a224fc8eae311a37b325f)

```cpp
float agility;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-f9acec21c149083b39097f12"></a>

## Py\_INCREF

**macro\_use** · `s-f9acec21c149083b39097f12`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L702">Original source, line 702</a>

Enclosing declaration: [Ballpark::PySetBallAgility](Thunkers.cpp.md#s-8a0a224fc8eae311a37b325f)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-309cade877ad5cff3c8757d0"></a>

## Py\_None

**macro\_use** · `s-309cade877ad5cff3c8757d0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L702">Original source, line 702</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-f9acec21c149083b39097f12)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-7610d19dee135781b6f9313a"></a>

## Py\_None

**macro\_use** · `s-7610d19dee135781b6f9313a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L703">Original source, line 703</a>

Enclosing declaration: [Ballpark::PySetBallAgility](Thunkers.cpp.md#s-8a0a224fc8eae311a37b325f)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-1d6095189e34984ea6fa56e4"></a>

## Ballpark::PySetSpeedFraction

**method** · `s-1d6095189e34984ea6fa56e4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L709">Original source, line 709</a>

```cpp
PyObject* Ballpark::PySetSpeedFraction(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetSpeedFraction
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-45131fbcfec67304917d8cca"></a>

## args

**parameter** · `s-45131fbcfec67304917d8cca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L710">Original source, line 710</a>

Enclosing declaration: [Ballpark::PySetSpeedFraction](Thunkers.cpp.md#s-1d6095189e34984ea6fa56e4)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-00c474d048b1734416c4307f"></a>

## objectId

**local** · `s-00c474d048b1734416c4307f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L713">Original source, line 713</a>

Enclosing declaration: [Ballpark::PySetSpeedFraction](Thunkers.cpp.md#s-1d6095189e34984ea6fa56e4)

```cpp
ID objectId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-6a8837424759fed2f3aa87a4"></a>

## fraction

**local** · `s-6a8837424759fed2f3aa87a4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L714">Original source, line 714</a>

Enclosing declaration: [Ballpark::PySetSpeedFraction](Thunkers.cpp.md#s-1d6095189e34984ea6fa56e4)

```cpp
float fraction;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-7cbc16bf209a42d8ca96aa00"></a>

## Py\_INCREF

**macro\_use** · `s-7cbc16bf209a42d8ca96aa00`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L724">Original source, line 724</a>

Enclosing declaration: [Ballpark::PySetSpeedFraction](Thunkers.cpp.md#s-1d6095189e34984ea6fa56e4)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-242de735a8bfb7a857735839"></a>

## Py\_None

**macro\_use** · `s-242de735a8bfb7a857735839`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L724">Original source, line 724</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-7cbc16bf209a42d8ca96aa00)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-697cfd812106d21b4063f524"></a>

## Py\_None

**macro\_use** · `s-697cfd812106d21b4063f524`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L725">Original source, line 725</a>

Enclosing declaration: [Ballpark::PySetSpeedFraction](Thunkers.cpp.md#s-1d6095189e34984ea6fa56e4)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-614fd86cc538d8b53ce663c8"></a>

## Ballpark::PySetNotificationRange

**method** · `s-614fd86cc538d8b53ce663c8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L732">Original source, line 732</a>

```cpp
PyObject* Ballpark::PySetNotificationRange(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetNotificationRange
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-d5a0f25af8651312e1a7c94f"></a>

## args

**parameter** · `s-d5a0f25af8651312e1a7c94f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L733">Original source, line 733</a>

Enclosing declaration: [Ballpark::PySetNotificationRange](Thunkers.cpp.md#s-614fd86cc538d8b53ce663c8)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-74bede6eb98f1ae785e1d751"></a>

## objectId

**local** · `s-74bede6eb98f1ae785e1d751`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L736">Original source, line 736</a>

Enclosing declaration: [Ballpark::PySetNotificationRange](Thunkers.cpp.md#s-614fd86cc538d8b53ce663c8)

```cpp
ID objectId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-de44b981ebe867a0ab75c709"></a>

## range

**local** · `s-de44b981ebe867a0ab75c709`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L737">Original source, line 737</a>

Enclosing declaration: [Ballpark::PySetNotificationRange](Thunkers.cpp.md#s-614fd86cc538d8b53ce663c8)

```cpp
double range;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-b188e51bd8f77fa7cecf0c52"></a>

## Py\_INCREF

**macro\_use** · `s-b188e51bd8f77fa7cecf0c52`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L747">Original source, line 747</a>

Enclosing declaration: [Ballpark::PySetNotificationRange](Thunkers.cpp.md#s-614fd86cc538d8b53ce663c8)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-5a5ee83f050f17fb326ae240"></a>

## Py\_None

**macro\_use** · `s-5a5ee83f050f17fb326ae240`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L747">Original source, line 747</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-b188e51bd8f77fa7cecf0c52)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-8839a7bd2f54c78148e2e593"></a>

## Py\_None

**macro\_use** · `s-8839a7bd2f54c78148e2e593`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L748">Original source, line 748</a>

Enclosing declaration: [Ballpark::PySetNotificationRange](Thunkers.cpp.md#s-614fd86cc538d8b53ce663c8)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-cef7ff69d150fda0b801cd9c"></a>

## Ballpark::PySetTargetTracking

**method** · `s-cef7ff69d150fda0b801cd9c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L754">Original source, line 754</a>

```cpp
PyObject* Ballpark::PySetTargetTracking(PyObject* args)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetTargetTracking
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-92e70dd52eb98170357abce1"></a>

## args

**parameter** · `s-92e70dd52eb98170357abce1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L754">Original source, line 754</a>

Enclosing declaration: [Ballpark::PySetTargetTracking](Thunkers.cpp.md#s-cef7ff69d150fda0b801cd9c)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-73b24279babc13013791e9a2"></a>

## sourceID

**local** · `s-73b24279babc13013791e9a2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L756">Original source, line 756</a>

Enclosing declaration: [Ballpark::PySetTargetTracking](Thunkers.cpp.md#s-cef7ff69d150fda0b801cd9c)

```cpp
ID sourceID;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-6aa75ae1ae0a753d7853187f"></a>

## targetID

**local** · `s-6aa75ae1ae0a753d7853187f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L757">Original source, line 757</a>

Enclosing declaration: [Ballpark::PySetTargetTracking](Thunkers.cpp.md#s-cef7ff69d150fda0b801cd9c)

```cpp
ID targetID;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-5a219ef8a2683e2b13521f50"></a>

## range

**local** · `s-5a219ef8a2683e2b13521f50`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L758">Original source, line 758</a>

Enclosing declaration: [Ballpark::PySetTargetTracking](Thunkers.cpp.md#s-cef7ff69d150fda0b801cd9c)

```cpp
double range;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4048e3a333199c33cda1e4d7"></a>

## Py\_INCREF

**macro\_use** · `s-4048e3a333199c33cda1e4d7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L769">Original source, line 769</a>

Enclosing declaration: [Ballpark::PySetTargetTracking](Thunkers.cpp.md#s-cef7ff69d150fda0b801cd9c)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-a978224decf022e13981b514"></a>

## Py\_None

**macro\_use** · `s-a978224decf022e13981b514`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L769">Original source, line 769</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-4048e3a333199c33cda1e4d7)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-74a4d680fd655f296a63f04c"></a>

## Py\_None

**macro\_use** · `s-74a4d680fd655f296a63f04c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L770">Original source, line 770</a>

Enclosing declaration: [Ballpark::PySetTargetTracking](Thunkers.cpp.md#s-cef7ff69d150fda0b801cd9c)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-9e27e6795f2c3f96d423afce"></a>

## Ballpark::PySetBallVelocity

**method** · `s-9e27e6795f2c3f96d423afce`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L777">Original source, line 777</a>

```cpp
PyObject* Ballpark::PySetBallVelocity(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetBallVelocity
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-544e526645f27d24733df758"></a>

## args

**parameter** · `s-544e526645f27d24733df758`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L778">Original source, line 778</a>

Enclosing declaration: [Ballpark::PySetBallVelocity](Thunkers.cpp.md#s-9e27e6795f2c3f96d423afce)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-cd1c873989dcd1d1621ea34f"></a>

## objectId

**local** · `s-cd1c873989dcd1d1621ea34f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L781">Original source, line 781</a>

Enclosing declaration: [Ballpark::PySetBallVelocity](Thunkers.cpp.md#s-9e27e6795f2c3f96d423afce)

```cpp
ID objectId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-87a04bbd99ef6be2ff77c4cc"></a>

## vx

**local** · `s-87a04bbd99ef6be2ff77c4cc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L782">Original source, line 782</a>

Enclosing declaration: [Ballpark::PySetBallVelocity](Thunkers.cpp.md#s-9e27e6795f2c3f96d423afce)

```cpp
double vx;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-679b9830156924a6d993ac43"></a>

## vy

**local** · `s-679b9830156924a6d993ac43`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L783">Original source, line 783</a>

Enclosing declaration: [Ballpark::PySetBallVelocity](Thunkers.cpp.md#s-9e27e6795f2c3f96d423afce)

```cpp
double vy;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-8547da8f73f993a2cee57336"></a>

## vz

**local** · `s-8547da8f73f993a2cee57336`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L784">Original source, line 784</a>

Enclosing declaration: [Ballpark::PySetBallVelocity](Thunkers.cpp.md#s-9e27e6795f2c3f96d423afce)

```cpp
double vz;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-3fa26a563f21bd4cf8d8bdaa"></a>

## Py\_INCREF

**macro\_use** · `s-3fa26a563f21bd4cf8d8bdaa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L796">Original source, line 796</a>

Enclosing declaration: [Ballpark::PySetBallVelocity](Thunkers.cpp.md#s-9e27e6795f2c3f96d423afce)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-2c0a4bdad14ac756b7d3c057"></a>

## Py\_None

**macro\_use** · `s-2c0a4bdad14ac756b7d3c057`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L796">Original source, line 796</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-3fa26a563f21bd4cf8d8bdaa)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-580522ce7a1b48d3b64fe3f3"></a>

## Py\_None

**macro\_use** · `s-580522ce7a1b48d3b64fe3f3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L797">Original source, line 797</a>

Enclosing declaration: [Ballpark::PySetBallVelocity](Thunkers.cpp.md#s-9e27e6795f2c3f96d423afce)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-b8e26de1fc6a9f6bf45da83b"></a>

## Ballpark::PySetMaxAngularSpeed

**method** · `s-b8e26de1fc6a9f6bf45da83b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L800">Original source, line 800</a>

```cpp
PyObject* Ballpark::PySetMaxAngularSpeed( PyObject* args )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-09b075b51ded5f91a7d8b870"></a>

## args

**parameter** · `s-09b075b51ded5f91a7d8b870`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L800">Original source, line 800</a>

Enclosing declaration: [Ballpark::PySetMaxAngularSpeed](Thunkers.cpp.md#s-b8e26de1fc6a9f6bf45da83b)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-c2c42c7b741505ee3bdeb339"></a>

## srcId

**local** · `s-c2c42c7b741505ee3bdeb339`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L802">Original source, line 802</a>

Enclosing declaration: [Ballpark::PySetMaxAngularSpeed](Thunkers.cpp.md#s-b8e26de1fc6a9f6bf45da83b)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-60f8b99a01611ca346a9ef72"></a>

## speed

**local** · `s-60f8b99a01611ca346a9ef72`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L803">Original source, line 803</a>

Enclosing declaration: [Ballpark::PySetMaxAngularSpeed](Thunkers.cpp.md#s-b8e26de1fc6a9f6bf45da83b)

```cpp
float speed;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-e7fe39a400ea4172fc6b60ce"></a>

## Py\_RETURN\_NONE

**macro\_use** · `s-e7fe39a400ea4172fc6b60ce`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L810">Original source, line 810</a>

Enclosing declaration: [Ballpark::PySetMaxAngularSpeed](Thunkers.cpp.md#s-b8e26de1fc6a9f6bf45da83b)

```cpp
Py_RETURN_NONE
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-9e2ce45326153a38ab1fd9cd"></a>

## Ballpark::PySetBallAngularVelocity

**method** · `s-9e2ce45326153a38ab1fd9cd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L813">Original source, line 813</a>

```cpp
PyObject* Ballpark::PySetBallAngularVelocity( PyObject* args )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-9205ab570fe764449820d986"></a>

## args

**parameter** · `s-9205ab570fe764449820d986`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L813">Original source, line 813</a>

Enclosing declaration: [Ballpark::PySetBallAngularVelocity](Thunkers.cpp.md#s-9e2ce45326153a38ab1fd9cd)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-ce2de30f04da364e91f66cc1"></a>

## srcId

**local** · `s-ce2de30f04da364e91f66cc1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L815">Original source, line 815</a>

Enclosing declaration: [Ballpark::PySetBallAngularVelocity](Thunkers.cpp.md#s-9e2ce45326153a38ab1fd9cd)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-4b7894a5b182c7f3d418f244"></a>

## wx

**local** · `s-4b7894a5b182c7f3d418f244`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L816">Original source, line 816</a>

Enclosing declaration: [Ballpark::PySetBallAngularVelocity](Thunkers.cpp.md#s-9e2ce45326153a38ab1fd9cd)

```cpp
double wx, wy, wz;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-334cdaf6d3720b2bcdeb31b2"></a>

## wy

**local** · `s-334cdaf6d3720b2bcdeb31b2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L816">Original source, line 816</a>

Enclosing declaration: [Ballpark::PySetBallAngularVelocity](Thunkers.cpp.md#s-9e2ce45326153a38ab1fd9cd)

```cpp
double wx, wy, wz;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-8000108943e22669443ade4c"></a>

## wz

**local** · `s-8000108943e22669443ade4c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L816">Original source, line 816</a>

Enclosing declaration: [Ballpark::PySetBallAngularVelocity](Thunkers.cpp.md#s-9e2ce45326153a38ab1fd9cd)

```cpp
double wx, wy, wz;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-01412e90b5eab95b79a831b9"></a>

## Py\_RETURN\_NONE

**macro\_use** · `s-01412e90b5eab95b79a831b9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L823">Original source, line 823</a>

Enclosing declaration: [Ballpark::PySetBallAngularVelocity](Thunkers.cpp.md#s-9e2ce45326153a38ab1fd9cd)

```cpp
Py_RETURN_NONE
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-18d5f3d6b38ccc71a7554eb2"></a>

## Ballpark::PySetBallRotation

**method** · `s-18d5f3d6b38ccc71a7554eb2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L826">Original source, line 826</a>

```cpp
PyObject* Ballpark::PySetBallRotation( PyObject* args )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-6d755ab1e23942028e299fce"></a>

## args

**parameter** · `s-6d755ab1e23942028e299fce`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L826">Original source, line 826</a>

Enclosing declaration: [Ballpark::PySetBallRotation](Thunkers.cpp.md#s-18d5f3d6b38ccc71a7554eb2)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-a84a34034d6fc344beef1127"></a>

## srcId

**local** · `s-a84a34034d6fc344beef1127`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L828">Original source, line 828</a>

Enclosing declaration: [Ballpark::PySetBallRotation](Thunkers.cpp.md#s-18d5f3d6b38ccc71a7554eb2)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-8b514771d636dbbf2713af3c"></a>

## rx

**local** · `s-8b514771d636dbbf2713af3c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L829">Original source, line 829</a>

Enclosing declaration: [Ballpark::PySetBallRotation](Thunkers.cpp.md#s-18d5f3d6b38ccc71a7554eb2)

```cpp
double rx, ry, rz, rw;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-3bad9c0cb5d4a7b16b51b891"></a>

## ry

**local** · `s-3bad9c0cb5d4a7b16b51b891`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L829">Original source, line 829</a>

Enclosing declaration: [Ballpark::PySetBallRotation](Thunkers.cpp.md#s-18d5f3d6b38ccc71a7554eb2)

```cpp
double rx, ry, rz, rw;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-8d731d04ea637aa5bcd23d96"></a>

## rz

**local** · `s-8d731d04ea637aa5bcd23d96`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L829">Original source, line 829</a>

Enclosing declaration: [Ballpark::PySetBallRotation](Thunkers.cpp.md#s-18d5f3d6b38ccc71a7554eb2)

```cpp
double rx, ry, rz, rw;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-5becf6607a4c691f603e455c"></a>

## rw

**local** · `s-5becf6607a4c691f603e455c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L829">Original source, line 829</a>

Enclosing declaration: [Ballpark::PySetBallRotation](Thunkers.cpp.md#s-18d5f3d6b38ccc71a7554eb2)

```cpp
double rx, ry, rz, rw;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4312d0e29fa9ce4df3656167"></a>

## Py\_RETURN\_NONE

**macro\_use** · `s-4312d0e29fa9ce4df3656167`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L836">Original source, line 836</a>

Enclosing declaration: [Ballpark::PySetBallRotation](Thunkers.cpp.md#s-18d5f3d6b38ccc71a7554eb2)

```cpp
Py_RETURN_NONE
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-22c17f9e39687ff20f454c9c"></a>

## Ballpark::PySetBallAngularAgility

**method** · `s-22c17f9e39687ff20f454c9c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L838">Original source, line 838</a>

```cpp
PyObject* Ballpark::PySetBallAngularAgility( PyObject* args )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-4d87afac88312af9363a6cb9"></a>

## args

**parameter** · `s-4d87afac88312af9363a6cb9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L838">Original source, line 838</a>

Enclosing declaration: [Ballpark::PySetBallAngularAgility](Thunkers.cpp.md#s-22c17f9e39687ff20f454c9c)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-5d75cdc386934338036e69e5"></a>

## objectId

**local** · `s-5d75cdc386934338036e69e5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L840">Original source, line 840</a>

Enclosing declaration: [Ballpark::PySetBallAngularAgility](Thunkers.cpp.md#s-22c17f9e39687ff20f454c9c)

```cpp
ID objectId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-522e921ec51d09f69a124158"></a>

## agility

**local** · `s-522e921ec51d09f69a124158`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L841">Original source, line 841</a>

Enclosing declaration: [Ballpark::PySetBallAngularAgility](Thunkers.cpp.md#s-22c17f9e39687ff20f454c9c)

```cpp
float agility;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-7103f2a33136f2504905f41b"></a>

## Py\_RETURN\_NONE

**macro\_use** · `s-7103f2a33136f2504905f41b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L848">Original source, line 848</a>

Enclosing declaration: [Ballpark::PySetBallAngularAgility](Thunkers.cpp.md#s-22c17f9e39687ff20f454c9c)

```cpp
Py_RETURN_NONE
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-06bb36fb419b55c41b0250b5"></a>

## warning \(push\)

**directive** · `s-06bb36fb419b55c41b0250b5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L851">Original source, line 851</a>

```cpp
#pragma warning (push)
```

<a id="s-0491eb4a70514e135d4b3acc"></a>

## warning \(disable: 4533\)

**directive** · `s-0491eb4a70514e135d4b3acc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L852">Original source, line 852</a>

```cpp
#pragma warning (disable: 4533)
```

<a id="s-6e197cbd50416f380d810ccb"></a>

## Ballpark::PyLaunchMissile

**method** · `s-6e197cbd50416f380d810ccb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L857">Original source, line 857</a>

```cpp
PyObject* Ballpark::PyLaunchMissile(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyLaunchMissile
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-e7885e17fdffdb1cc0e4525e"></a>

## args

**parameter** · `s-e7885e17fdffdb1cc0e4525e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L858">Original source, line 858</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-490f08d8aab9272ccde973c0"></a>

## srcID

**local** · `s-490f08d8aab9272ccde973c0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L861">Original source, line 861</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
ID srcID;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-358436d4ac12b56c7c189ac2"></a>

## dstID

**local** · `s-358436d4ac12b56c7c189ac2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L862">Original source, line 862</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
ID dstID;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-9ae94be7f12e104e961d1e2a"></a>

## ownerID

**local** · `s-9ae94be7f12e104e961d1e2a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L863">Original source, line 863</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
ID ownerID;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-58a755a762531f997e79a86d"></a>

## aimedLaunch

**local** · `s-58a755a762531f997e79a86d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L864">Original source, line 864</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
char aimedLaunch = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "char"
}
```

<a id="s-07875be0ac45acd644b1628a"></a>

## massive

**local** · `s-07875be0ac45acd644b1628a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L865">Original source, line 865</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
char massive = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "char"
}
```

<a id="s-02059802d30ea2e361a9728c"></a>

## ownerIDCheck

**local** · `s-02059802d30ea2e361a9728c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L882">Original source, line 882</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
ID ownerIDCheck = ownerID;
```

```json
{
  "initializer": "ownerID",
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-5558789f363014218bb38953"></a>

## launcherBall

**local** · `s-5558789f363014218bb38953`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L886">Original source, line 886</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
Ball *launcherBall = mBalls[ownerIDCheck];
```

```json
{
  "initializer": "mBalls[ownerIDCheck]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-8e1cc5f8170482479980078d"></a>

## targetBall

**local** · `s-8e1cc5f8170482479980078d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L887">Original source, line 887</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
Ball *targetBall = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-3a1c460113cbcb771c8c8634"></a>

## Py\_RETURN\_NONE

**macro\_use** · `s-3a1c460113cbcb771c8c8634`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L892">Original source, line 892</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
Py_RETURN_NONE
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-480c6226be77a593ef5c15b0"></a>

## maxVelocity

**local** · `s-480c6226be77a593ef5c15b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L898">Original source, line 898</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
double maxVelocity = 0.0;
```

```json
{
  "initializer": "0.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-b33c03b09869c6daf9598fd4"></a>

## ps

**local** · `s-b33c03b09869c6daf9598fd4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L899">Original source, line 899</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
Vector3d ps = launcherBall->mNewPos;
```

```json
{
  "initializer": "launcherBall->mNewPos",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-baf96af14c1838e58647f80f"></a>

## v0

**local** · `s-baf96af14c1838e58647f80f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L900">Original source, line 900</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
Vector3d v0;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-d9e4e2dfc52b32bdbd327cfd"></a>

## pt

**local** · `s-d9e4e2dfc52b32bdbd327cfd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L905">Original source, line 905</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
Vector3d pt = targetBall->mNewPos;
```

```json
{
  "initializer": "targetBall->mNewPos",
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// For aimed missiles, we instruct them to in the direction of the target
```

<a id="s-c86e9aa63319247d8eb77fb6"></a>

## vs

**local** · `s-c86e9aa63319247d8eb77fb6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L912">Original source, line 912</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
Vector3d vs =  launcherBall->mNewVel;
```

```json
{
  "initializer": "launcherBall->mNewVel",
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// For normal missiles, we give them an initial velocity in direction of the launcher
```

<a id="s-9ba318c3f2bd5bd968ddf7e9"></a>

## direction

**local** · `s-9ba318c3f2bd5bd968ddf7e9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L914">Original source, line 914</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
Vector3d direction = vs;
```

```json
{
  "initializer": "vs",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-fcb43ac1785ff69ba7f97204"></a>

## v

**local** · `s-fcb43ac1785ff69ba7f97204`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L920">Original source, line 920</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
Vector3 v( 0.0f, 0.0f, -1.0f );
```

```json
{
  "initializer": "( 0.0f, 0.0f, -1.0f )",
  "role": "declaration",
  "type": "Vector3"
}
```

<a id="s-0e56aca008669868d3beed4b"></a>

## Py\_RETURN\_NONE

**macro\_use** · `s-0e56aca008669868d3beed4b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L935">Original source, line 935</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
Py_RETURN_NONE
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-1f5e09c628d8ea9d87f3558b"></a>

## Py\_RETURN\_NONE

**macro\_use** · `s-1f5e09c628d8ea9d87f3558b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L941">Original source, line 941</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
Py_RETURN_NONE
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-0354f7e393b59ea97e434c1b"></a>

## Py\_RETURN\_NONE

**macro\_use** · `s-0354f7e393b59ea97e434c1b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L945">Original source, line 945</a>

Enclosing declaration: [Ballpark::PyLaunchMissile](Thunkers.cpp.md#s-6e197cbd50416f380d810ccb)

```cpp
Py_RETURN_NONE
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-a8c477bb549214cd427cbfca"></a>

## warning \(pop\)

**directive** · `s-a8c477bb549214cd427cbfca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L948">Original source, line 948</a>

```cpp
#pragma warning (pop)
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-9c5352763c2683e2c3db7d26"></a>

## Ballpark::PySetBallHarmonic

**method** · `s-9c5352763c2683e2c3db7d26`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L952">Original source, line 952</a>

```cpp
PyObject* Ballpark::PySetBallHarmonic(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetBallHarmonic
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-857eb9f2ff2431ff131471d2"></a>

## args

**parameter** · `s-857eb9f2ff2431ff131471d2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L953">Original source, line 953</a>

Enclosing declaration: [Ballpark::PySetBallHarmonic](Thunkers.cpp.md#s-9c5352763c2683e2c3db7d26)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-fcb8e0b17dde4c6cc55ba7ae"></a>

## objectId

**local** · `s-fcb8e0b17dde4c6cc55ba7ae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L956">Original source, line 956</a>

Enclosing declaration: [Ballpark::PySetBallHarmonic](Thunkers.cpp.md#s-9c5352763c2683e2c3db7d26)

```cpp
ID objectId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-9adc96e9f310539d677341ea"></a>

## harmonic

**local** · `s-9adc96e9f310539d677341ea`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L957">Original source, line 957</a>

Enclosing declaration: [Ballpark::PySetBallHarmonic](Thunkers.cpp.md#s-9c5352763c2683e2c3db7d26)

```cpp
int64_t harmonic;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-8f78d7cba800fc7774d28b72"></a>

## corporationID

**local** · `s-8f78d7cba800fc7774d28b72`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L958">Original source, line 958</a>

Enclosing declaration: [Ballpark::PySetBallHarmonic](Thunkers.cpp.md#s-9c5352763c2683e2c3db7d26)

```cpp
int corporationID;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-4694f6e5090c5be338050ebd"></a>

## allianceID

**local** · `s-4694f6e5090c5be338050ebd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L959">Original source, line 959</a>

Enclosing declaration: [Ballpark::PySetBallHarmonic](Thunkers.cpp.md#s-9c5352763c2683e2c3db7d26)

```cpp
int allianceID;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-7d3dd7150aee9bedbe79810b"></a>

## field

**local** · `s-7d3dd7150aee9bedbe79810b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L960">Original source, line 960</a>

Enclosing declaration: [Ballpark::PySetBallHarmonic](Thunkers.cpp.md#s-9c5352763c2683e2c3db7d26)

```cpp
int field = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-1d34eb11f0227d05e9822325"></a>

## Py\_INCREF

**macro\_use** · `s-1d34eb11f0227d05e9822325`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L973">Original source, line 973</a>

Enclosing declaration: [Ballpark::PySetBallHarmonic](Thunkers.cpp.md#s-9c5352763c2683e2c3db7d26)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-9a0385b1a94e7ad635cc2c45"></a>

## Py\_None

**macro\_use** · `s-9a0385b1a94e7ad635cc2c45`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L973">Original source, line 973</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-1d34eb11f0227d05e9822325)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-6af4af3408cf707d72186f71"></a>

## Py\_None

**macro\_use** · `s-6af4af3408cf707d72186f71`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L974">Original source, line 974</a>

Enclosing declaration: [Ballpark::PySetBallHarmonic](Thunkers.cpp.md#s-9c5352763c2683e2c3db7d26)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-2ab607716c4fb3758c843481"></a>

## Ballpark::PySetBallFree

**method** · `s-2ab607716c4fb3758c843481`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L980">Original source, line 980</a>

```cpp
PyObject* Ballpark::PySetBallFree(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetBallFree
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-e89a828537430bb99f22c1cb"></a>

## args

**parameter** · `s-e89a828537430bb99f22c1cb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L981">Original source, line 981</a>

Enclosing declaration: [Ballpark::PySetBallFree](Thunkers.cpp.md#s-2ab607716c4fb3758c843481)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-9f77c24ec3be687d18cc1914"></a>

## objectId

**local** · `s-9f77c24ec3be687d18cc1914`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L984">Original source, line 984</a>

Enclosing declaration: [Ballpark::PySetBallFree](Thunkers.cpp.md#s-2ab607716c4fb3758c843481)

```cpp
ID objectId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-4c735b8dad0db784b8d87f9d"></a>

## isFree

**local** · `s-4c735b8dad0db784b8d87f9d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L985">Original source, line 985</a>

Enclosing declaration: [Ballpark::PySetBallFree](Thunkers.cpp.md#s-2ab607716c4fb3758c843481)

```cpp
int isFree;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-c64ea0bcd4f14e49fd56c156"></a>

## Py\_INCREF

**macro\_use** · `s-c64ea0bcd4f14e49fd56c156`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L995">Original source, line 995</a>

Enclosing declaration: [Ballpark::PySetBallFree](Thunkers.cpp.md#s-2ab607716c4fb3758c843481)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-398bdc9ef324ede57ecfe61a"></a>

## Py\_None

**macro\_use** · `s-398bdc9ef324ede57ecfe61a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L995">Original source, line 995</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-c64ea0bcd4f14e49fd56c156)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-96eb4b7c1469a945fc530346"></a>

## Py\_None

**macro\_use** · `s-96eb4b7c1469a945fc530346`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L996">Original source, line 996</a>

Enclosing declaration: [Ballpark::PySetBallFree](Thunkers.cpp.md#s-2ab607716c4fb3758c843481)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-2e871be01f9840f4fe141368"></a>

## Ballpark::PySetBoid

**method** · `s-2e871be01f9840f4fe141368`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1003">Original source, line 1003</a>

```cpp
PyObject* Ballpark::PySetBoid(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetBoid
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-cc516d90171103410ff6f256"></a>

## args

**parameter** · `s-cc516d90171103410ff6f256`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1004">Original source, line 1004</a>

Enclosing declaration: [Ballpark::PySetBoid](Thunkers.cpp.md#s-2e871be01f9840f4fe141368)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-5e73d5ecc343eb93d35ba491"></a>

## srcId

**local** · `s-5e73d5ecc343eb93d35ba491`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1007">Original source, line 1007</a>

Enclosing declaration: [Ballpark::PySetBoid](Thunkers.cpp.md#s-2e871be01f9840f4fe141368)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-7185fb8135fa34e06b26b230"></a>

## turnOn

**local** · `s-7185fb8135fa34e06b26b230`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1008">Original source, line 1008</a>

Enclosing declaration: [Ballpark::PySetBoid](Thunkers.cpp.md#s-2e871be01f9840f4fe141368)

```cpp
int turnOn;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-b03ff3d4da582d2a0ad908c6"></a>

## b

**local** · `s-b03ff3d4da582d2a0ad908c6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1016">Original source, line 1016</a>

Enclosing declaration: [Ballpark::PySetBoid](Thunkers.cpp.md#s-2e871be01f9840f4fe141368)

```cpp
Ball *b = mBalls[srcId];
```

```json
{
  "initializer": "mBalls[srcId]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-d1f60752894ea01e1cabbe42"></a>

## Py\_INCREF

**macro\_use** · `s-d1f60752894ea01e1cabbe42`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1026">Original source, line 1026</a>

Enclosing declaration: [Ballpark::PySetBoid](Thunkers.cpp.md#s-2e871be01f9840f4fe141368)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-c0fbeb174640e90dec491674"></a>

## Py\_None

**macro\_use** · `s-c0fbeb174640e90dec491674`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1026">Original source, line 1026</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-d1f60752894ea01e1cabbe42)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-e1d9b08939a1f9db22c012bc"></a>

## Py\_None

**macro\_use** · `s-e1d9b08939a1f9db22c012bc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1027">Original source, line 1027</a>

Enclosing declaration: [Ballpark::PySetBoid](Thunkers.cpp.md#s-2e871be01f9840f4fe141368)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-19fe3cde9737fcd4cc061306"></a>

## Ballpark::PySetBallGlobal

**method** · `s-19fe3cde9737fcd4cc061306`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1033">Original source, line 1033</a>

```cpp
PyObject* Ballpark::PySetBallGlobal(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetBallGlobal
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-a0a16269afbc7ea5a8b04cd7"></a>

## args

**parameter** · `s-a0a16269afbc7ea5a8b04cd7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1034">Original source, line 1034</a>

Enclosing declaration: [Ballpark::PySetBallGlobal](Thunkers.cpp.md#s-19fe3cde9737fcd4cc061306)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-61c781f1c82140ad562ca588"></a>

## srcId

**local** · `s-61c781f1c82140ad562ca588`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1037">Original source, line 1037</a>

Enclosing declaration: [Ballpark::PySetBallGlobal](Thunkers.cpp.md#s-19fe3cde9737fcd4cc061306)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-38a655c9d42df4af4f11f2f8"></a>

## isGlobal

**local** · `s-38a655c9d42df4af4f11f2f8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1038">Original source, line 1038</a>

Enclosing declaration: [Ballpark::PySetBallGlobal](Thunkers.cpp.md#s-19fe3cde9737fcd4cc061306)

```cpp
int isGlobal;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-747ae1f5c6be4c77ec41534d"></a>

## Py\_INCREF

**macro\_use** · `s-747ae1f5c6be4c77ec41534d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1048">Original source, line 1048</a>

Enclosing declaration: [Ballpark::PySetBallGlobal](Thunkers.cpp.md#s-19fe3cde9737fcd4cc061306)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-0273bf7f919f30accbd29657"></a>

## Py\_None

**macro\_use** · `s-0273bf7f919f30accbd29657`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1048">Original source, line 1048</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-747ae1f5c6be4c77ec41534d)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-e3bf998f8964cb5ee4883b57"></a>

## Py\_None

**macro\_use** · `s-e3bf998f8964cb5ee4883b57`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1049">Original source, line 1049</a>

Enclosing declaration: [Ballpark::PySetBallGlobal](Thunkers.cpp.md#s-19fe3cde9737fcd4cc061306)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-8f48b455aaf633b4b64df8be"></a>

## Ballpark::PySetBallMassive

**method** · `s-8f48b455aaf633b4b64df8be`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1054">Original source, line 1054</a>

```cpp
PyObject* Ballpark::PySetBallMassive(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetBallMassive
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-9d480110314ee93122eb70fe"></a>

## args

**parameter** · `s-9d480110314ee93122eb70fe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1055">Original source, line 1055</a>

Enclosing declaration: [Ballpark::PySetBallMassive](Thunkers.cpp.md#s-8f48b455aaf633b4b64df8be)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-309f1c846faf445a9f6a61ae"></a>

## srcId

**local** · `s-309f1c846faf445a9f6a61ae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1058">Original source, line 1058</a>

Enclosing declaration: [Ballpark::PySetBallMassive](Thunkers.cpp.md#s-8f48b455aaf633b4b64df8be)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-02b8adbf39a9accf75adea84"></a>

## isMassive

**local** · `s-02b8adbf39a9accf75adea84`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1059">Original source, line 1059</a>

Enclosing declaration: [Ballpark::PySetBallMassive](Thunkers.cpp.md#s-8f48b455aaf633b4b64df8be)

```cpp
int isMassive;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-f47ca49387052cbbf0450ebb"></a>

## Py\_INCREF

**macro\_use** · `s-f47ca49387052cbbf0450ebb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1069">Original source, line 1069</a>

Enclosing declaration: [Ballpark::PySetBallMassive](Thunkers.cpp.md#s-8f48b455aaf633b4b64df8be)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-1df6cec32410366379de9479"></a>

## Py\_None

**macro\_use** · `s-1df6cec32410366379de9479`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1069">Original source, line 1069</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-f47ca49387052cbbf0450ebb)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-5abc15c151cc9be120fac701"></a>

## Py\_None

**macro\_use** · `s-5abc15c151cc9be120fac701`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1070">Original source, line 1070</a>

Enclosing declaration: [Ballpark::PySetBallMassive](Thunkers.cpp.md#s-8f48b455aaf633b4b64df8be)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-2ae51ce445e39a9a5f95b121"></a>

## Ballpark::PySetBallInteractive

**method** · `s-2ae51ce445e39a9a5f95b121`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1076">Original source, line 1076</a>

```cpp
PyObject* Ballpark::PySetBallInteractive(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetBallInteractive
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-bd6ed8756038e92525bce331"></a>

## args

**parameter** · `s-bd6ed8756038e92525bce331`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1077">Original source, line 1077</a>

Enclosing declaration: [Ballpark::PySetBallInteractive](Thunkers.cpp.md#s-2ae51ce445e39a9a5f95b121)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-97d5244fe01b1aba89f071a9"></a>

## srcId

**local** · `s-97d5244fe01b1aba89f071a9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1080">Original source, line 1080</a>

Enclosing declaration: [Ballpark::PySetBallInteractive](Thunkers.cpp.md#s-2ae51ce445e39a9a5f95b121)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-7e2aee9efcbc7d3bb75fd00e"></a>

## isInteractive

**local** · `s-7e2aee9efcbc7d3bb75fd00e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1081">Original source, line 1081</a>

Enclosing declaration: [Ballpark::PySetBallInteractive](Thunkers.cpp.md#s-2ae51ce445e39a9a5f95b121)

```cpp
int isInteractive;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-ea8eb9455db97ef2659527ad"></a>

## Py\_INCREF

**macro\_use** · `s-ea8eb9455db97ef2659527ad`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1091">Original source, line 1091</a>

Enclosing declaration: [Ballpark::PySetBallInteractive](Thunkers.cpp.md#s-2ae51ce445e39a9a5f95b121)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-4e1338b64edf690f3e1d2980"></a>

## Py\_None

**macro\_use** · `s-4e1338b64edf690f3e1d2980`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1091">Original source, line 1091</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-ea8eb9455db97ef2659527ad)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-1c1fb9c325916de998d661d0"></a>

## Py\_None

**macro\_use** · `s-1c1fb9c325916de998d661d0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1092">Original source, line 1092</a>

Enclosing declaration: [Ballpark::PySetBallInteractive](Thunkers.cpp.md#s-2ae51ce445e39a9a5f95b121)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-8e4e1670e6927a27fa062c6a"></a>

## Ballpark::PyFormationFollow

**method** · `s-8e4e1670e6927a27fa062c6a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1098">Original source, line 1098</a>

```cpp
PyObject* Ballpark::PyFormationFollow(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyJoinFormation
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-36a9a19a6ffd377c69eda648"></a>

## args

**parameter** · `s-36a9a19a6ffd377c69eda648`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1099">Original source, line 1099</a>

Enclosing declaration: [Ballpark::PyFormationFollow](Thunkers.cpp.md#s-8e4e1670e6927a27fa062c6a)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-d952c1692530cfb8e9ea8bee"></a>

## srcId

**local** · `s-d952c1692530cfb8e9ea8bee`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1102">Original source, line 1102</a>

Enclosing declaration: [Ballpark::PyFormationFollow](Thunkers.cpp.md#s-8e4e1670e6927a27fa062c6a)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-0cd717f1604e0892cacd6791"></a>

## dstId

**local** · `s-0cd717f1604e0892cacd6791`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1103">Original source, line 1103</a>

Enclosing declaration: [Ballpark::PyFormationFollow](Thunkers.cpp.md#s-8e4e1670e6927a27fa062c6a)

```cpp
ID dstId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-d179250609199225011434f1"></a>

## slot

**local** · `s-d179250609199225011434f1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1104">Original source, line 1104</a>

Enclosing declaration: [Ballpark::PyFormationFollow](Thunkers.cpp.md#s-8e4e1670e6927a27fa062c6a)

```cpp
int slot;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-74552b3a58351d4ad2918252"></a>

## Py\_INCREF

**macro\_use** · `s-74552b3a58351d4ad2918252`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1116">Original source, line 1116</a>

Enclosing declaration: [Ballpark::PyFormationFollow](Thunkers.cpp.md#s-8e4e1670e6927a27fa062c6a)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-69d19e6164d31376edcbd7b2"></a>

## Py\_None

**macro\_use** · `s-69d19e6164d31376edcbd7b2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1116">Original source, line 1116</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-74552b3a58351d4ad2918252)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-62d0af5190ac9157c560a4ae"></a>

## Py\_None

**macro\_use** · `s-62d0af5190ac9157c560a4ae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1117">Original source, line 1117</a>

Enclosing declaration: [Ballpark::PyFormationFollow](Thunkers.cpp.md#s-8e4e1670e6927a27fa062c6a)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-6c55ac12c2b785e43d1674c9"></a>

## Ballpark::PyInitializeBubbles

**method** · `s-6c55ac12c2b785e43d1674c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1123">Original source, line 1123</a>

```cpp
PyObject* Ballpark::PyInitializeBubbles(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyInitializeBubbles
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-c28c262c8a595e2c5888dcc8"></a>

## args

**parameter** · `s-c28c262c8a595e2c5888dcc8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1124">Original source, line 1124</a>

Enclosing declaration: [Ballpark::PyInitializeBubbles](Thunkers.cpp.md#s-6c55ac12c2b785e43d1674c9)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-c91fa57fa9e157b55fe75814"></a>

## srcId

**local** · `s-c91fa57fa9e157b55fe75814`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1127">Original source, line 1127</a>

Enclosing declaration: [Ballpark::PyInitializeBubbles](Thunkers.cpp.md#s-6c55ac12c2b785e43d1674c9)

```cpp
ID srcId=0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-d0a3ceda7a82be51fbf62573"></a>

## Py\_INCREF

**macro\_use** · `s-d0a3ceda7a82be51fbf62573`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1139">Original source, line 1139</a>

Enclosing declaration: [Ballpark::PyInitializeBubbles](Thunkers.cpp.md#s-6c55ac12c2b785e43d1674c9)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-46996c750f0585c837df507c"></a>

## Py\_None

**macro\_use** · `s-46996c750f0585c837df507c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1139">Original source, line 1139</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-d0a3ceda7a82be51fbf62573)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-803e00197fc3873f106f501b"></a>

## Py\_None

**macro\_use** · `s-803e00197fc3873f106f501b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1140">Original source, line 1140</a>

Enclosing declaration: [Ballpark::PyInitializeBubbles](Thunkers.cpp.md#s-6c55ac12c2b785e43d1674c9)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-a145a4c78756aec300a542ae"></a>

## Ballpark::PyGetFollowers

**method** · `s-a145a4c78756aec300a542ae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1146">Original source, line 1146</a>

```cpp
PyObject* Ballpark::PyGetFollowers(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::GetFollowers
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-e661253f81b9120e7234245c"></a>

## args

**parameter** · `s-e661253f81b9120e7234245c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1147">Original source, line 1147</a>

Enclosing declaration: [Ballpark::PyGetFollowers](Thunkers.cpp.md#s-a145a4c78756aec300a542ae)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-0b774ecd3c5047e6b4edd689"></a>

## targetId

**local** · `s-0b774ecd3c5047e6b4edd689`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1150">Original source, line 1150</a>

Enclosing declaration: [Ballpark::PyGetFollowers](Thunkers.cpp.md#s-a145a4c78756aec300a542ae)

```cpp
ID targetId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-1698edb878b597e0261ad3af"></a>

## src

**local** · `s-1698edb878b597e0261ad3af`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1157">Original source, line 1157</a>

Enclosing declaration: [Ballpark::PyGetFollowers](Thunkers.cpp.md#s-a145a4c78756aec300a542ae)

```cpp
Ball *src = mBalls[targetId];
```

```json
{
  "initializer": "mBalls[targetId]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-15ba97fa235aaeb0f94fa4b5"></a>

## length

**local** · `s-15ba97fa235aaeb0f94fa4b5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1162">Original source, line 1162</a>

Enclosing declaration: [Ballpark::PyGetFollowers](Thunkers.cpp.md#s-a145a4c78756aec300a542ae)

```cpp
int length = (int)src->mFollowers.size();
```

```json
{
  "initializer": "(int)src->mFollowers.size()",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-6ce7d491b24c0aa1a640b590"></a>

## ret

**local** · `s-6ce7d491b24c0aa1a640b590`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1163">Original source, line 1163</a>

Enclosing declaration: [Ballpark::PyGetFollowers](Thunkers.cpp.md#s-a145a4c78756aec300a542ae)

```cpp
PyObject* ret = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-b66f95c21b7804d83349076a"></a>

## foll

**local** · `s-b66f95c21b7804d83349076a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1165">Original source, line 1165</a>

Enclosing declaration: [Ballpark::PyGetFollowers](Thunkers.cpp.md#s-a145a4c78756aec300a542ae)

```cpp
auto foll = src->mFollowers.begin();
```

```json
{
  "initializer": "src->mFollowers.begin()",
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-bddf5e1f0e250b1d6a7faba6"></a>

## end

**local** · `s-bddf5e1f0e250b1d6a7faba6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1166">Original source, line 1166</a>

Enclosing declaration: [Ballpark::PyGetFollowers](Thunkers.cpp.md#s-a145a4c78756aec300a542ae)

```cpp
auto end = src->mFollowers.end();
```

```json
{
  "initializer": "src->mFollowers.end()",
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-14f34939887bb8e6f0b36aea"></a>

## id

**local** · `s-14f34939887bb8e6f0b36aea`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1169">Original source, line 1169</a>

Enclosing declaration: [Ballpark::PyGetFollowers](Thunkers.cpp.md#s-a145a4c78756aec300a542ae)

```cpp
auto id = *foll;
```

```json
{
  "initializer": "*foll",
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-ff193428fa249e433d82c39b"></a>

## dst

**local** · `s-ff193428fa249e433d82c39b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1170">Original source, line 1170</a>

Enclosing declaration: [Ballpark::PyGetFollowers](Thunkers.cpp.md#s-a145a4c78756aec300a542ae)

```cpp
Ball *dst = mBalls[id];
```

```json
{
  "initializer": "mBalls[id]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-2ecec1594ad243c07316c22f"></a>

## CCP\_LOGERR\_CH

**macro\_use** · `s-2ecec1594ad243c07316c22f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1173">Original source, line 1173</a>

Enclosing declaration: [Ballpark::PyGetFollowers](Thunkers.cpp.md#s-a145a4c78756aec300a542ae)

```cpp
CCP_LOGERR_CH( s_chPark, "Ballpark::GetFollowers follower %I64d is not valid", id )
```

```json
{
  "arguments": [
    "s_chPark",
    "\"Ballpark::GetFollowers follower %I64d is not valid\"",
    "id"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b34300820497ceef8bab2dfa"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-b34300820497ceef8bab2dfa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1179">Original source, line 1179</a>

Enclosing declaration: [Ballpark::PyGetFollowers](Thunkers.cpp.md#s-a145a4c78756aec300a542ae)

```cpp
CCP_LOGWARN_CH( s_chPark, "Ballpark::GetFollowers follower %I64d is moribund", id )
```

```json
{
  "arguments": [
    "s_chPark",
    "\"Ballpark::GetFollowers follower %I64d is moribund\"",
    "id"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5a35d58c2123ca8ecc6df738"></a>

## val

**local** · `s-5a35d58c2123ca8ecc6df738`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1182">Original source, line 1182</a>

Enclosing declaration: [Ballpark::PyGetFollowers](Thunkers.cpp.md#s-a145a4c78756aec300a542ae)

```cpp
PyObject *val = PyLong_FromLongLong(dst->mId);
```

```json
{
  "initializer": "PyLong_FromLongLong(dst->mId)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-d56382ad46935c7b9e3a5a0d"></a>

## Py\_DECREF

**macro\_use** · `s-d56382ad46935c7b9e3a5a0d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1184">Original source, line 1184</a>

Enclosing declaration: [Ballpark::PyGetFollowers](Thunkers.cpp.md#s-a145a4c78756aec300a542ae)

```cpp
Py_DECREF(val)
```

```json
{
  "arguments": [
    "val"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-33327948c59a8adc7ba56059"></a>

## Ballpark::PyGetRemoteFollowers

**method** · `s-33327948c59a8adc7ba56059`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1193">Original source, line 1193</a>

```cpp
PyObject* Ballpark::PyGetRemoteFollowers(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::GetRemoteFollowers
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-a395a40061600757a6f9346f"></a>

## args

**parameter** · `s-a395a40061600757a6f9346f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1194">Original source, line 1194</a>

Enclosing declaration: [Ballpark::PyGetRemoteFollowers](Thunkers.cpp.md#s-33327948c59a8adc7ba56059)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-0beb145351eedeaf6451a3e7"></a>

## ret

**local** · `s-0beb145351eedeaf6451a3e7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1197">Original source, line 1197</a>

Enclosing declaration: [Ballpark::PyGetRemoteFollowers](Thunkers.cpp.md#s-33327948c59a8adc7ba56059)

```cpp
PyObject* ret = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-7918edb572e6e12ce7d33805"></a>

## sit

**local** · `s-7918edb572e6e12ce7d33805`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1200">Original source, line 1200</a>

Enclosing declaration: [Ballpark::PyGetRemoteFollowers](Thunkers.cpp.md#s-33327948c59a8adc7ba56059)

```cpp
DictOfFreeBalls::iterator sit;
```

```json
{
  "role": "declaration",
  "type": "DictOfFreeBalls::iterator"
}
```

```text
// Cycle over all free balls
```

<a id="s-ead7890fee912b21ef1ef7cf"></a>

## src

**local** · `s-ead7890fee912b21ef1ef7cf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1201">Original source, line 1201</a>

Enclosing declaration: [Ballpark::PyGetRemoteFollowers](Thunkers.cpp.md#s-33327948c59a8adc7ba56059)

```cpp
Ball *src, *dst;
```

```json
{
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-92f6e191f2116e969708f94d"></a>

## dst

**local** · `s-92f6e191f2116e969708f94d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1201">Original source, line 1201</a>

Enclosing declaration: [Ballpark::PyGetRemoteFollowers](Thunkers.cpp.md#s-33327948c59a8adc7ba56059)

```cpp
Ball *src, *dst;
```

```json
{
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-622a610667a2e9e23896a0d6"></a>

## ballMode

**local** · `s-622a610667a2e9e23896a0d6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1205">Original source, line 1205</a>

Enclosing declaration: [Ballpark::PyGetRemoteFollowers](Thunkers.cpp.md#s-33327948c59a8adc7ba56059)

```cpp
uint8_t ballMode = src->mMode;
```

```json
{
  "initializer": "src->mMode",
  "role": "declaration",
  "type": "uint8_t"
}
```

<a id="s-4571ba83970b43915d68eb8f"></a>

## \<lambda@1206:58\>

**lambda** · `s-4571ba83970b43915d68eb8f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1206">Original source, line 1206</a>

Enclosing declaration: [Ballpark::PyGetRemoteFollowers](Thunkers.cpp.md#s-33327948c59a8adc7ba56059)

```cpp
[ballMode](int mode)
```

<a id="s-c7d34695130e964e5adf57a9"></a>

## mode

**parameter** · `s-c7d34695130e964e5adf57a9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1206">Original source, line 1206</a>

Enclosing declaration: [Ballpark::PyGetRemoteFollowers::\<lambda@1206:58\>](Thunkers.cpp.md#s-4571ba83970b43915d68eb8f)

```cpp
int mode
```

```json
{
  "type": "int"
}
```

<a id="s-b34be80d2784f54eb0f70104"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-b34be80d2784f54eb0f70104`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1209">Original source, line 1209</a>

Enclosing declaration: [Ballpark::PyGetRemoteFollowers](Thunkers.cpp.md#s-33327948c59a8adc7ba56059)

```cpp
CCP_LOGWARN_CH( s_chPark,"Ballpark::GetRemoteFollowers follower %I64d is moribund",src->mId)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"Ballpark::GetRemoteFollowers follower %I64d is moribund\"",
    "src->mId"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-ab50fd37323aa016636049ca"></a>

## CCP\_LOGERR\_CH

**macro\_use** · `s-ab50fd37323aa016636049ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1221">Original source, line 1221</a>

Enclosing declaration: [Ballpark::PyGetRemoteFollowers](Thunkers.cpp.md#s-33327948c59a8adc7ba56059)

```cpp
CCP_LOGERR_CH( s_chPark,"Ballpark::GetRemoteFollowers follower %I64d in mode %d following %I64d but without a pointer", src->mId, src->mMode, src->mFollowId)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"Ballpark::GetRemoteFollowers follower %I64d in mode %d following %I64d but without a pointer\"",
    "src->mId",
    "src->mMode",
    "src->mFollowId"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-ed736fe88e1bd7881178c563"></a>

## val

**local** · `s-ed736fe88e1bd7881178c563`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1225">Original source, line 1225</a>

Enclosing declaration: [Ballpark::PyGetRemoteFollowers](Thunkers.cpp.md#s-33327948c59a8adc7ba56059)

```cpp
PyObject *val = PyLong_FromLongLong(src->mId);
```

```json
{
  "initializer": "PyLong_FromLongLong(src->mId)",
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// This is a follow across bubbles. Stop them.
```

<a id="s-c8394970aee7c312d5f80eab"></a>

## Py\_DECREF

**macro\_use** · `s-c8394970aee7c312d5f80eab`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1227">Original source, line 1227</a>

Enclosing declaration: [Ballpark::PyGetRemoteFollowers](Thunkers.cpp.md#s-33327948c59a8adc7ba56059)

```cpp
Py_DECREF(val)
```

```json
{
  "arguments": [
    "val"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-cc40db9abad0703f5d621fe8"></a>

## Ballpark::PyEvolve

**method** · `s-cc40db9abad0703f5d621fe8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1244">Original source, line 1244</a>

```cpp
PyObject* Ballpark::PyEvolve(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::Evolve
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-a04bbe44d3910185673431b4"></a>

## args

**parameter** · `s-a04bbe44d3910185673431b4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1245">Original source, line 1245</a>

Enclosing declaration: [Ballpark::PyEvolve](Thunkers.cpp.md#s-cc40db9abad0703f5d621fe8)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-f5d8adb9547ef4dd47060d89"></a>

## Py\_INCREF

**macro\_use** · `s-f5d8adb9547ef4dd47060d89`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1250">Original source, line 1250</a>

Enclosing declaration: [Ballpark::PyEvolve](Thunkers.cpp.md#s-cc40db9abad0703f5d621fe8)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-f40c4d9378ef29b25c8c67f6"></a>

## Py\_None

**macro\_use** · `s-f40c4d9378ef29b25c8c67f6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1250">Original source, line 1250</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-f5d8adb9547ef4dd47060d89)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-f907752f91c44c579d8631e0"></a>

## Py\_None

**macro\_use** · `s-f907752f91c44c579d8631e0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1251">Original source, line 1251</a>

Enclosing declaration: [Ballpark::PyEvolve](Thunkers.cpp.md#s-cc40db9abad0703f5d621fe8)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-4d40869618680002cf67a9cc"></a>

## Ballpark::PyGetActiveBoxes

**method** · `s-4d40869618680002cf67a9cc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1257">Original source, line 1257</a>

```cpp
PyObject* Ballpark::PyGetActiveBoxes(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::GetActiveBoxes
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-15cc1314a4bd67eaf5f79dfb"></a>

## args

**parameter** · `s-15cc1314a4bd67eaf5f79dfb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1258">Original source, line 1258</a>

Enclosing declaration: [Ballpark::PyGetActiveBoxes](Thunkers.cpp.md#s-4d40869618680002cf67a9cc)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-2a53b532d012d504ad73b0b2"></a>

## level

**local** · `s-2a53b532d012d504ad73b0b2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1261">Original source, line 1261</a>

Enclosing declaration: [Ballpark::PyGetActiveBoxes](Thunkers.cpp.md#s-4d40869618680002cf67a9cc)

```cpp
int level;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-7b5fca3ed7d5ca91bae463c2"></a>

## ret

**local** · `s-7b5fca3ed7d5ca91bae463c2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1268">Original source, line 1268</a>

Enclosing declaration: [Ballpark::PyGetActiveBoxes](Thunkers.cpp.md#s-4d40869618680002cf67a9cc)

```cpp
PyObject *ret = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-2ff49f2fa238030263f6dd07"></a>

## Py\_INCREF

**macro\_use** · `s-2ff49f2fa238030263f6dd07`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1278">Original source, line 1278</a>

Enclosing declaration: [Ballpark::PyGetActiveBoxes](Thunkers.cpp.md#s-4d40869618680002cf67a9cc)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-7fcf37f7e4f33a65bb701f71"></a>

## Py\_None

**macro\_use** · `s-7fcf37f7e4f33a65bb701f71`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1278">Original source, line 1278</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-2ff49f2fa238030263f6dd07)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-028468e5a71c9955ee164556"></a>

## Py\_None

**macro\_use** · `s-028468e5a71c9955ee164556`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1279">Original source, line 1279</a>

Enclosing declaration: [Ballpark::PyGetActiveBoxes](Thunkers.cpp.md#s-4d40869618680002cf67a9cc)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-0a086c18d69d06f3f4bdb4e4"></a>

## Ballpark::PyAddProximitySensor

**method** · `s-0a086c18d69d06f3f4bdb4e4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1284">Original source, line 1284</a>

```cpp
PyObject* Ballpark::PyAddProximitySensor(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyAddProximitySensor
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-2c5f17b586ef1d0c6668dd88"></a>

## args

**parameter** · `s-2c5f17b586ef1d0c6668dd88`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1285">Original source, line 1285</a>

Enclosing declaration: [Ballpark::PyAddProximitySensor](Thunkers.cpp.md#s-0a086c18d69d06f3f4bdb4e4)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-a88e04e40f609582fdf5d5ac"></a>

## srcId

**local** · `s-a88e04e40f609582fdf5d5ac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1288">Original source, line 1288</a>

Enclosing declaration: [Ballpark::PyAddProximitySensor](Thunkers.cpp.md#s-0a086c18d69d06f3f4bdb4e4)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-688491e7353c8d0d2e0d0600"></a>

## range

**local** · `s-688491e7353c8d0d2e0d0600`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1289">Original source, line 1289</a>

Enclosing declaration: [Ballpark::PyAddProximitySensor](Thunkers.cpp.md#s-0a086c18d69d06f3f4bdb4e4)

```cpp
float range;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-d75c47b5db4b1d38d20a5271"></a>

## period

**local** · `s-d75c47b5db4b1d38d20a5271`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1290">Original source, line 1290</a>

Enclosing declaration: [Ballpark::PyAddProximitySensor](Thunkers.cpp.md#s-0a086c18d69d06f3f4bdb4e4)

```cpp
double period = 2.0;
```

```json
{
  "initializer": "2.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-10a502ed5f624554d0f3f47d"></a>

## shuffle

**local** · `s-10a502ed5f624554d0f3f47d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1291">Original source, line 1291</a>

Enclosing declaration: [Ballpark::PyAddProximitySensor](Thunkers.cpp.md#s-0a086c18d69d06f3f4bdb4e4)

```cpp
int shuffle = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-d16125ac2cd43ad9d89e5f92"></a>

## onlyInteractives

**local** · `s-d16125ac2cd43ad9d89e5f92`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1292">Original source, line 1292</a>

Enclosing declaration: [Ballpark::PyAddProximitySensor](Thunkers.cpp.md#s-0a086c18d69d06f3f4bdb4e4)

```cpp
char onlyInteractives = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "char"
}
```

<a id="s-ce67fee3a33f1202192ea637"></a>

## Py\_INCREF

**macro\_use** · `s-ce67fee3a33f1202192ea637`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1305">Original source, line 1305</a>

Enclosing declaration: [Ballpark::PyAddProximitySensor](Thunkers.cpp.md#s-0a086c18d69d06f3f4bdb4e4)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-e6d20b3d98b95f48d43ba71e"></a>

## Py\_None

**macro\_use** · `s-e6d20b3d98b95f48d43ba71e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1305">Original source, line 1305</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-ce67fee3a33f1202192ea637)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-a71819eee3640a0927a1d5fd"></a>

## Py\_None

**macro\_use** · `s-a71819eee3640a0927a1d5fd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1306">Original source, line 1306</a>

Enclosing declaration: [Ballpark::PyAddProximitySensor](Thunkers.cpp.md#s-0a086c18d69d06f3f4bdb4e4)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-a6731d99cfc0842114b3f3da"></a>

## Ballpark::PyRemoveProximitySensor

**method** · `s-a6731d99cfc0842114b3f3da`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1312">Original source, line 1312</a>

```cpp
PyObject* Ballpark::PyRemoveProximitySensor(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyRemoveProximitySensor
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-e1b579d8444d4b38a6fde5a9"></a>

## args

**parameter** · `s-e1b579d8444d4b38a6fde5a9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1313">Original source, line 1313</a>

Enclosing declaration: [Ballpark::PyRemoveProximitySensor](Thunkers.cpp.md#s-a6731d99cfc0842114b3f3da)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-1c97f8802a3699d562059dc8"></a>

## srcId

**local** · `s-1c97f8802a3699d562059dc8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1316">Original source, line 1316</a>

Enclosing declaration: [Ballpark::PyRemoveProximitySensor](Thunkers.cpp.md#s-a6731d99cfc0842114b3f3da)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-ec7815c10b5be49f4a9aa842"></a>

## Py\_INCREF

**macro\_use** · `s-ec7815c10b5be49f4a9aa842`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1326">Original source, line 1326</a>

Enclosing declaration: [Ballpark::PyRemoveProximitySensor](Thunkers.cpp.md#s-a6731d99cfc0842114b3f3da)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-afd1e4e08d85dc22d9bafedf"></a>

## Py\_None

**macro\_use** · `s-afd1e4e08d85dc22d9bafedf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1326">Original source, line 1326</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-ec7815c10b5be49f4a9aa842)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-bce1394af4bb97668615be3a"></a>

## Py\_None

**macro\_use** · `s-bce1394af4bb97668615be3a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1327">Original source, line 1327</a>

Enclosing declaration: [Ballpark::PyRemoveProximitySensor](Thunkers.cpp.md#s-a6731d99cfc0842114b3f3da)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-fcb4ac476bcecd9720fb6a4b"></a>

## Ballpark::PyGetBallIdsInRange

**method** · `s-fcb4ac476bcecd9720fb6a4b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1330">Original source, line 1330</a>

```cpp
PyObject* Ballpark::PyGetBallIdsInRange(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-dda1b35da57b5a18d43071b7"></a>

## args

**parameter** · `s-dda1b35da57b5a18d43071b7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1331">Original source, line 1331</a>

Enclosing declaration: [Ballpark::PyGetBallIdsInRange](Thunkers.cpp.md#s-fcb4ac476bcecd9720fb6a4b)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-e9532e8b354742b8cbe907ca"></a>

## Ballpark::PyGetBallIdsAndDistInRange

**method** · `s-e9532e8b354742b8cbe907ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1337">Original source, line 1337</a>

```cpp
PyObject* Ballpark::PyGetBallIdsAndDistInRange(
    PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-f7061f8389d707527715109a"></a>

## args

**parameter** · `s-f7061f8389d707527715109a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1338">Original source, line 1338</a>

Enclosing declaration: [Ballpark::PyGetBallIdsAndDistInRange](Thunkers.cpp.md#s-e9532e8b354742b8cbe907ca)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-a1ba10c87a4496f874391bd1"></a>

## Ballpark::GetBallIdsInRange

**method** · `s-a1ba10c87a4496f874391bd1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1344">Original source, line 1344</a>

```cpp
PyObject* Ballpark::GetBallIdsInRange(
    PyObject* args,
	bool includeDist
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    },
    {
      "default": "",
      "name": "includeDist",
      "spelling": "bool includeDist",
      "type": "bool"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-6a977931702ee61b2ef023c3"></a>

## args

**parameter** · `s-6a977931702ee61b2ef023c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1345">Original source, line 1345</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-c2bf01c07db58814125e5092"></a>

## includeDist

**parameter** · `s-c2bf01c07db58814125e5092`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1346">Original source, line 1346</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
bool includeDist
```

```json
{
  "type": "bool"
}
```

<a id="s-0adf7b45bcb6c7a90d14c5a1"></a>

## srcId

**local** · `s-0adf7b45bcb6c7a90d14c5a1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1349">Original source, line 1349</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-78ada6c779637c5369976cfc"></a>

## range

**local** · `s-78ada6c779637c5369976cfc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1350">Original source, line 1350</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
double range;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-6c5342863ac6621c7e2afa02"></a>

## includeCloaked

**local** · `s-6c5342863ac6621c7e2afa02`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1351">Original source, line 1351</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
char includeCloaked = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "char"
}
```

<a id="s-c2cfc46dcac959581dd9a375"></a>

## x

**local** · `s-c2cfc46dcac959581dd9a375`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1352">Original source, line 1352</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-912cdba2dff227135c560698"></a>

## y

**local** · `s-912cdba2dff227135c560698`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1352">Original source, line 1352</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4c8c1d3e919ee23a18a9b4d8"></a>

## z

**local** · `s-4c8c1d3e919ee23a18a9b4d8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1352">Original source, line 1352</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-7f05cf8713158204f00ca9c3"></a>

## center

**local** · `s-7f05cf8713158204f00ca9c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1353">Original source, line 1353</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
Vector3d center;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-c6580d3cb2b3eda645fe115e"></a>

## bubbleID

**local** · `s-c6580d3cb2b3eda645fe115e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1354">Original source, line 1354</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
long bubbleID = -1;
```

```json
{
  "initializer": "-1",
  "role": "declaration",
  "type": "long"
}
```

<a id="s-986fda12f566bfaa25caa6e4"></a>

## useBall

**local** · `s-986fda12f566bfaa25caa6e4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1355">Original source, line 1355</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
bool useBall=true;
```

```json
{
  "initializer": "true",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-64ac4a1c08d39f8f3a4e10e5"></a>

## otherBall

**local** · `s-64ac4a1c08d39f8f3a4e10e5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1379">Original source, line 1379</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
Ball *otherBall=0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-795310db3210f0f27ae9b601"></a>

## refBall

**local** · `s-795310db3210f0f27ae9b601`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1380">Original source, line 1380</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
Ball *refBall=0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-3a8fcf3b5d2878e2c9695b68"></a>

## CCP\_INT64\_FORMAT

**macro\_use** · `s-3a8fcf3b5d2878e2c9695b68`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1387">Original source, line 1387</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
CCP_INT64_FORMAT
```

```json
{
  "resolution": "recognized_source_form"
}
```

<a id="s-25e77ab63bc89ec886a88909"></a>

## top

**local** · `s-25e77ab63bc89ec886a88909`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1397">Original source, line 1397</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
Box *top = mPartition->GetExistingTopBox(center);
```

```json
{
  "initializer": "mPartition->GetExistingTopBox(center)",
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-135f43c29a81947588637cbb"></a>

## ret

**local** · `s-135f43c29a81947588637cbb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1412">Original source, line 1412</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
PyObject* ret = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-1ae5aa3bc9614f9bce1269f2"></a>

## TASKLET

**macro\_use** · `s-1ae5aa3bc9614f9bce1269f2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1418">Original source, line 1418</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
TASKLET(Timer_GetBallIdsInRange)
```

```json
{
  "arguments": [
    "Timer_GetBallIdsInRange"
  ],
  "resolution": "source_definition"
}
```

<a id="s-4680c94f5ef5b9296822b7cd"></a>

## newBubbleId

**local** · `s-4680c94f5ef5b9296822b7cd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1421">Original source, line 1421</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
PyObject *newBubbleId = PyLong_FromLong(bubbleID);
```

```json
{
  "initializer": "PyLong_FromLong(bubbleID)",
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Cycle over all balls in same bubble
```

<a id="s-07a0008795fca0a46ece3ea2"></a>

## theBubble

**local** · `s-07a0008795fca0a46ece3ea2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1422">Original source, line 1422</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
PyObject *theBubble = PyDict_GetItem(bubbles, newBubbleId);
```

```json
{
  "initializer": "PyDict_GetItem(bubbles, newBubbleId)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-85730d8274d5f1330872f9e6"></a>

## pos

**local** · `s-85730d8274d5f1330872f9e6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1427">Original source, line 1427</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
Py_ssize_t pos = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "Py_ssize_t"
}
```

```text
// Cycle over all balls
```

<a id="s-605ef9a93711fa7ff473c2ac"></a>

## key

**local** · `s-605ef9a93711fa7ff473c2ac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1428">Original source, line 1428</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
PyObject *key;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-5935471f7dd66a8365fd76cd"></a>

## value

**local** · `s-5935471f7dd66a8365fd76cd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1429">Original source, line 1429</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
PyObject *value;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-a8c98540ae14e33b31695f02"></a>

## rangeChecked

**local** · `s-a8c98540ae14e33b31695f02`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1436">Original source, line 1436</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
double rangeChecked = (otherBall->mNewPos - center).LengthSq();
```

```json
{
  "initializer": "(otherBall->mNewPos - center).LengthSq()",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4bb35434f2e670f1984c8e51"></a>

## tuple

**local** · `s-4bb35434f2e670f1984c8e51`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1441">Original source, line 1441</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
PyObject *tuple = PyTuple_New(2);
```

```json
{
  "initializer": "PyTuple_New(2)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-b3d37e3c59f1959dc63c84a1"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-b3d37e3c59f1959dc63c84a1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1442">Original source, line 1442</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
PyTuple_SET_ITEM(tuple,0,PyFloat_FromDouble(rangeChecked))
```

```json
{
  "arguments": [
    "tuple",
    "0",
    "PyFloat_FromDouble(rangeChecked)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-1c828f1521b8631ddb28973c"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-1c828f1521b8631ddb28973c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1443">Original source, line 1443</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
PyTuple_SET_ITEM(tuple,1,PyLong_FromLongLong(otherBall->mId))
```

```json
{
  "arguments": [
    "tuple",
    "1",
    "PyLong_FromLongLong(otherBall->mId)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-998fce78f94e27c15064a0f1"></a>

## Py\_DECREF

**macro\_use** · `s-998fce78f94e27c15064a0f1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1445">Original source, line 1445</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
Py_DECREF(tuple)
```

```json
{
  "arguments": [
    "tuple"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-ebec1391a8c4d063c842e0d7"></a>

## val

**local** · `s-ebec1391a8c4d063c842e0d7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1449">Original source, line 1449</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
PyObject *val = PyLong_FromLongLong(otherBall->mId);
```

```json
{
  "initializer": "PyLong_FromLongLong(otherBall->mId)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-659bc37eb8edfd4834a04124"></a>

## Py\_DECREF

**macro\_use** · `s-659bc37eb8edfd4834a04124`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1451">Original source, line 1451</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
Py_DECREF(val)
```

```json
{
  "arguments": [
    "val"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-867cdc8fd950083c7a9dfc4b"></a>

## Py\_DECREF

**macro\_use** · `s-867cdc8fd950083c7a9dfc4b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1458">Original source, line 1458</a>

Enclosing declaration: [Ballpark::GetBallIdsInRange](Thunkers.cpp.md#s-a1ba10c87a4496f874391bd1)

```cpp
Py_DECREF(newBubbleId)
```

```json
{
  "arguments": [
    "newBubbleId"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-f20f57fca438206664e6bebb"></a>

## Ballpark::GetBallIdsInRangeOfTriangle

**method** · `s-f20f57fca438206664e6bebb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1463">Original source, line 1463</a>

```cpp
PyObject* Ballpark::GetBallIdsInRangeOfTriangle(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-cc05225899f7843a4617c894"></a>

## args

**parameter** · `s-cc05225899f7843a4617c894`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1464">Original source, line 1464</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-5d462ee47521d9cf318e62f5"></a>

## srcId

**local** · `s-5d462ee47521d9cf318e62f5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1467">Original source, line 1467</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-bd310c962cad062e4b9616cc"></a>

## u

**local** · `s-bd310c962cad062e4b9616cc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1468">Original source, line 1468</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
Vector3d u;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-47fc0f497ab3f33ba597299b"></a>

## v

**local** · `s-47fc0f497ab3f33ba597299b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1469">Original source, line 1469</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
Vector3d v;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-907ab81cea800ae8fff65240"></a>

## range

**local** · `s-907ab81cea800ae8fff65240`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1470">Original source, line 1470</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
double range;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-c108383d04b982d3d6756737"></a>

## otherBall

**local** · `s-c108383d04b982d3d6756737`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1486">Original source, line 1486</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
Ball *otherBall = NULL;
```

```json
{
  "initializer": "NULL",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-5dd9f5c38cc1344ddf73b27b"></a>

## refBall

**local** · `s-5dd9f5c38cc1344ddf73b27b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1487">Original source, line 1487</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
Ball *refBall = mBalls[srcId];
```

```json
{
  "initializer": "mBalls[srcId]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-790b69e8a98799a3d28cdac4"></a>

## theBubble

**local** · `s-790b69e8a98799a3d28cdac4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1493">Original source, line 1493</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
PyObject *theBubble = GetActiveBubbleForBall(refBall);
```

```json
{
  "initializer": "GetActiveBubbleForBall(refBall)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-84a117b41d649252df4ae003"></a>

## ret

**local** · `s-84a117b41d649252df4ae003`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1494">Original source, line 1494</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
PyObject* ret = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-227a40cb2f1ff53556a245ec"></a>

## center

**local** · `s-227a40cb2f1ff53556a245ec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1495">Original source, line 1495</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
const Vector3d center = refBall->mNewPos;
```

```json
{
  "initializer": "refBall->mNewPos",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-ace4dd3aeb4d1b56d86de1d5"></a>

## pos

**local** · `s-ace4dd3aeb4d1b56d86de1d5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1500">Original source, line 1500</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
Py_ssize_t pos = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "Py_ssize_t"
}
```

```text
// Cycle over all balls
```

<a id="s-14a5bc4a5fdfaa3d655cbcb2"></a>

## key

**local** · `s-14a5bc4a5fdfaa3d655cbcb2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1501">Original source, line 1501</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
PyObject *key;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-cae9e5663346551fee4c2a1c"></a>

## value

**local** · `s-cae9e5663346551fee4c2a1c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1502">Original source, line 1502</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
PyObject *value;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-27e039e774ed202db8dd0151"></a>

## t

**local** · `s-27e039e774ed202db8dd0151`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1504">Original source, line 1504</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
Triangle t(center, center + u, center + v);
```

```json
{
  "initializer": "(center, center + u, center + v)",
  "role": "declaration",
  "type": "Triangle"
}
```

<a id="s-a2c49877176f64c560bff582"></a>

## closestPoint

**local** · `s-a2c49877176f64c560bff582`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1508">Original source, line 1508</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
Vector3d closestPoint = t.GetClosestPoint(otherBall->mNewPos);
```

```json
{
  "initializer": "t.GetClosestPoint(otherBall->mNewPos)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-abd7468e7b180a40892a180b"></a>

## rangeChecked

**local** · `s-abd7468e7b180a40892a180b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1509">Original source, line 1509</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
double rangeChecked = (otherBall->mNewPos - closestPoint).LengthSq();
```

```json
{
  "initializer": "(otherBall->mNewPos - closestPoint).LengthSq()",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4cedad37e3cb522bbfcdc06f"></a>

## val

**local** · `s-4cedad37e3cb522bbfcdc06f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1512">Original source, line 1512</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
PyObject *val = PyLong_FromLongLong(otherBall->mId);
```

```json
{
  "initializer": "PyLong_FromLongLong(otherBall->mId)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-29731556364f64734ce62f64"></a>

## Py\_DECREF

**macro\_use** · `s-29731556364f64734ce62f64`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1514">Original source, line 1514</a>

Enclosing declaration: [Ballpark::GetBallIdsInRangeOfTriangle](Thunkers.cpp.md#s-f20f57fca438206664e6bebb)

```cpp
Py_DECREF(val)
```

```json
{
  "arguments": [
    "val"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-560596fde33f1ec87653cab9"></a>

## Ballpark::GetBallIdsInCone

**method** · `s-560596fde33f1ec87653cab9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1523">Original source, line 1523</a>

```cpp
PyObject* Ballpark::GetBallIdsInCone(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-5f85b561dd82394256f5393d"></a>

## args

**parameter** · `s-5f85b561dd82394256f5393d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1524">Original source, line 1524</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-56127f80bd4219f22efbfc27"></a>

## srcId

**local** · `s-56127f80bd4219f22efbfc27`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1527">Original source, line 1527</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-95a8d59084bdc9ead4e89598"></a>

## v

**local** · `s-95a8d59084bdc9ead4e89598`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1528">Original source, line 1528</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
Vector3d v;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f0695127fd260858c0385ea1"></a>

## angle

**local** · `s-f0695127fd260858c0385ea1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1529">Original source, line 1529</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
double angle;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-45297755dd3a587bdd9aa202"></a>

## otherBall

**local** · `s-45297755dd3a587bdd9aa202`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1542">Original source, line 1542</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
Ball *otherBall = NULL;
```

```json
{
  "initializer": "NULL",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-c3e2080a5b6ba2672706c344"></a>

## refBall

**local** · `s-c3e2080a5b6ba2672706c344`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1543">Original source, line 1543</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
Ball *refBall = mBalls[srcId];
```

```json
{
  "initializer": "mBalls[srcId]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-7e5dfcf9b85210655ee1c392"></a>

## theBubble

**local** · `s-7e5dfcf9b85210655ee1c392`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1549">Original source, line 1549</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
PyObject *theBubble = GetActiveBubbleForBall(refBall);
```

```json
{
  "initializer": "GetActiveBubbleForBall(refBall)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-249dd69bc4d90749563d2cd1"></a>

## ret

**local** · `s-249dd69bc4d90749563d2cd1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1550">Original source, line 1550</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
PyObject* ret = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-9f871878746c924bafb43d0c"></a>

## center

**local** · `s-9f871878746c924bafb43d0c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1551">Original source, line 1551</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
const Vector3d center = refBall->mNewPos;
```

```json
{
  "initializer": "refBall->mNewPos",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-54d3ac9754c5ae5f23a2d628"></a>

## coneHeight

**local** · `s-54d3ac9754c5ae5f23a2d628`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1552">Original source, line 1552</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
double coneHeight = v.Length();
```

```json
{
  "initializer": "v.Length()",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-3784fdc3c6902427fb682205"></a>

## pos

**local** · `s-3784fdc3c6902427fb682205`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1558">Original source, line 1558</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
Py_ssize_t pos = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "Py_ssize_t"
}
```

```text
// Cycle over all balls
```

<a id="s-45cf59b9a24e56e425a848c3"></a>

## key

**local** · `s-45cf59b9a24e56e425a848c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1559">Original source, line 1559</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
PyObject *key;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-e08522e6a9cf1a386d609eec"></a>

## value

**local** · `s-e08522e6a9cf1a386d609eec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1560">Original source, line 1560</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
PyObject *value;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-cd653b5dff2b6c686b873f3d"></a>

## u

**local** · `s-cd653b5dff2b6c686b873f3d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1562">Original source, line 1562</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
Vector3d u;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-8c0a800c6b85d4af085c522a"></a>

## d

**local** · `s-8c0a800c6b85d4af085c522a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1563">Original source, line 1563</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
Vector3d d;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e451faf3d268b6ac4c8f01e8"></a>

## sinAngle

**local** · `s-e451faf3d268b6ac4c8f01e8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1565">Original source, line 1565</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
double sinAngle = sin(angle);
```

```json
{
  "initializer": "sin(angle)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-268c9e6028f475386e9d5b79"></a>

## cosAngle

**local** · `s-268c9e6028f475386e9d5b79`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1566">Original source, line 1566</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
double cosAngle = cos(angle);
```

```json
{
  "initializer": "cos(angle)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-f7ec3b16450a0c398e70599e"></a>

## sinReciprocal

**local** · `s-f7ec3b16450a0c398e70599e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1567">Original source, line 1567</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
double sinReciprocal;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-ab475a1ce53b9806465e9751"></a>

## sinSq

**local** · `s-ab475a1ce53b9806465e9751`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1576">Original source, line 1576</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
double sinSq = sinAngle * sinAngle;
```

```json
{
  "initializer": "sinAngle * sinAngle",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-ca78e3ae7064576da34545dd"></a>

## cosSq

**local** · `s-ca78e3ae7064576da34545dd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1577">Original source, line 1577</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
double cosSq = cosAngle * cosAngle;
```

```json
{
  "initializer": "cosAngle * cosAngle",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-878cfa8282b55cce91098df2"></a>

## ballRadSq

**local** · `s-878cfa8282b55cce91098df2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1581">Original source, line 1581</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
double ballRadSq = otherBall->mRadius * otherBall->mRadius;
```

```json
{
  "initializer": "otherBall->mRadius * otherBall->mRadius",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-dc42a264a7e5abb39472f75a"></a>

## maxDist

**local** · `s-dc42a264a7e5abb39472f75a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1582">Original source, line 1582</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
double maxDist = (coneHeight + otherBall->mRadius);
```

```json
{
  "initializer": "(coneHeight + otherBall->mRadius)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-739ad44f27ac1c150cd226bd"></a>

## dSq

**local** · `s-739ad44f27ac1c150cd226bd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1592">Original source, line 1592</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
double dSq = d*d;
```

```json
{
  "initializer": "d*d",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-fb3cc098c169b1f8418c77cd"></a>

## e

**local** · `s-fb3cc098c169b1f8418c77cd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1593">Original source, line 1593</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
double e = v*d;
```

```json
{
  "initializer": "v*d",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-332e1562d9c4f1407589f302"></a>

## val

**local** · `s-332e1562d9c4f1407589f302`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1606">Original source, line 1606</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
PyObject *val = PyLong_FromLongLong(otherBall->mId);
```

```json
{
  "initializer": "PyLong_FromLongLong(otherBall->mId)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-aeaa9f1e21cf9aceeab9ea04"></a>

## Py\_DECREF

**macro\_use** · `s-aeaa9f1e21cf9aceeab9ea04`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1608">Original source, line 1608</a>

Enclosing declaration: [Ballpark::GetBallIdsInCone](Thunkers.cpp.md#s-560596fde33f1ec87653cab9)

```cpp
Py_DECREF(val)
```

```json
{
  "arguments": [
    "val"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-81ceae21358c6cd5d02c37ea"></a>

## Ballpark::GetActiveBubbleForBall

**method** · `s-81ceae21358c6cd5d02c37ea`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1615">Original source, line 1615</a>

```cpp
PyObject* Ballpark::GetActiveBubbleForBall(const Ball* ball)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "ball",
      "spelling": "const Ball* ball",
      "type": "const Ball*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-3a1258eaa1efa3d98ab92052"></a>

## ball

**parameter** · `s-3a1258eaa1efa3d98ab92052`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1615">Original source, line 1615</a>

Enclosing declaration: [Ballpark::GetActiveBubbleForBall](Thunkers.cpp.md#s-81ceae21358c6cd5d02c37ea)

```cpp
const Ball* ball
```

```json
{
  "type": "Ball"
}
```

<a id="s-9d1c0a0c84757075d4884fb4"></a>

## bubbleID

**local** · `s-9d1c0a0c84757075d4884fb4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1623">Original source, line 1623</a>

Enclosing declaration: [Ballpark::GetActiveBubbleForBall](Thunkers.cpp.md#s-81ceae21358c6cd5d02c37ea)

```cpp
const long bubbleID = ball->mNewBubble;
```

```json
{
  "initializer": "ball->mNewBubble",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "long"
}
```

<a id="s-c8ad25c393c6db6e87fbb9d4"></a>

## newBubbleId

**local** · `s-c8ad25c393c6db6e87fbb9d4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1637">Original source, line 1637</a>

Enclosing declaration: [Ballpark::GetActiveBubbleForBall](Thunkers.cpp.md#s-81ceae21358c6cd5d02c37ea)

```cpp
PyObject *newBubbleId = PyLong_FromLong(bubbleID);
```

```json
{
  "initializer": "PyLong_FromLong(bubbleID)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-8a8e34b2b157f926d15591c7"></a>

## theBubble

**local** · `s-8a8e34b2b157f926d15591c7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1638">Original source, line 1638</a>

Enclosing declaration: [Ballpark::GetActiveBubbleForBall](Thunkers.cpp.md#s-81ceae21358c6cd5d02c37ea)

```cpp
PyObject *theBubble = PyDict_GetItem(bubbles, newBubbleId);
```

```json
{
  "initializer": "PyDict_GetItem(bubbles, newBubbleId)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-e2c7b750b32f6e4caef12e14"></a>

## Py\_DECREF

**macro\_use** · `s-e2c7b750b32f6e4caef12e14`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1639">Original source, line 1639</a>

Enclosing declaration: [Ballpark::GetActiveBubbleForBall](Thunkers.cpp.md#s-81ceae21358c6cd5d02c37ea)

```cpp
Py_DECREF(newBubbleId)
```

```json
{
  "arguments": [
    "newBubbleId"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-67a5920af970aabbd4388c43"></a>

## Ballpark::BallIsValidForIteration

**method** · `s-67a5920af970aabbd4388c43`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1643">Original source, line 1643</a>

```cpp
bool Ballpark::BallIsValidForIteration(ID ballID, Ball*& ball, const Ball* refBall)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "ballID",
      "spelling": "ID ballID",
      "type": "ID"
    },
    {
      "default": "",
      "name": "ball",
      "spelling": "Ball*& ball",
      "type": "Ball*&"
    },
    {
      "default": "",
      "name": "refBall",
      "spelling": "const Ball* refBall",
      "type": "const Ball*"
    }
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-66c09e5ff8ae9db67fa55ec2"></a>

## ballID

**parameter** · `s-66c09e5ff8ae9db67fa55ec2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1643">Original source, line 1643</a>

Enclosing declaration: [Ballpark::BallIsValidForIteration](Thunkers.cpp.md#s-67a5920af970aabbd4388c43)

```cpp
ID ballID
```

```json
{
  "type": "ID"
}
```

<a id="s-d37b58aa8d9db5a81ec43b0e"></a>

## ball

**parameter** · `s-d37b58aa8d9db5a81ec43b0e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1643">Original source, line 1643</a>

Enclosing declaration: [Ballpark::BallIsValidForIteration](Thunkers.cpp.md#s-67a5920af970aabbd4388c43)

```cpp
Ball*& ball
```

```json
{
  "type": "Ball"
}
```

<a id="s-a6c3a4c8e2d5ab3153247375"></a>

## refBall

**parameter** · `s-a6c3a4c8e2d5ab3153247375`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1643">Original source, line 1643</a>

Enclosing declaration: [Ballpark::BallIsValidForIteration](Thunkers.cpp.md#s-67a5920af970aabbd4388c43)

```cpp
const Ball* refBall
```

```json
{
  "type": "Ball"
}
```

<a id="s-e70f2d305088d80617aa67b6"></a>

## Ballpark::GetNextValidBallInBubble

**method** · `s-e70f2d305088d80617aa67b6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1671">Original source, line 1671</a>

```cpp
int Ballpark::GetNextValidBallInBubble(PyObject* theBubble, Py_ssize_t& pos, PyObject*& key, PyObject*& value, Ball*& otherBall, const Ball* refBall)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "theBubble",
      "spelling": "PyObject* theBubble",
      "type": "PyObject*"
    },
    {
      "default": "",
      "name": "pos",
      "spelling": "Py_ssize_t& pos",
      "type": "Py_ssize_t&"
    },
    {
      "default": "",
      "name": "key",
      "spelling": "PyObject*& key",
      "type": "PyObject*&"
    },
    {
      "default": "",
      "name": "value",
      "spelling": "PyObject*& value",
      "type": "PyObject*&"
    },
    {
      "default": "",
      "name": "otherBall",
      "spelling": "Ball*& otherBall",
      "type": "Ball*&"
    },
    {
      "default": "",
      "name": "refBall",
      "spelling": "const Ball* refBall",
      "type": "const Ball*"
    }
  ],
  "role": "definition",
  "type": "int"
}
```

<a id="s-95e9826c8eff876c11f78fc3"></a>

## theBubble

**parameter** · `s-95e9826c8eff876c11f78fc3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1671">Original source, line 1671</a>

Enclosing declaration: [Ballpark::GetNextValidBallInBubble](Thunkers.cpp.md#s-e70f2d305088d80617aa67b6)

```cpp
PyObject* theBubble
```

```json
{
  "type": "PyObject"
}
```

<a id="s-5067d811f235b85838186d2c"></a>

## pos

**parameter** · `s-5067d811f235b85838186d2c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1671">Original source, line 1671</a>

Enclosing declaration: [Ballpark::GetNextValidBallInBubble](Thunkers.cpp.md#s-e70f2d305088d80617aa67b6)

```cpp
Py_ssize_t& pos
```

```json
{
  "type": "Py_ssize_t"
}
```

<a id="s-795434f6515d3334c9d7a2f2"></a>

## key

**parameter** · `s-795434f6515d3334c9d7a2f2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1671">Original source, line 1671</a>

Enclosing declaration: [Ballpark::GetNextValidBallInBubble](Thunkers.cpp.md#s-e70f2d305088d80617aa67b6)

```cpp
PyObject*& key
```

```json
{
  "type": "PyObject"
}
```

<a id="s-ed56aabb35113750a368787b"></a>

## value

**parameter** · `s-ed56aabb35113750a368787b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1671">Original source, line 1671</a>

Enclosing declaration: [Ballpark::GetNextValidBallInBubble](Thunkers.cpp.md#s-e70f2d305088d80617aa67b6)

```cpp
PyObject*& value
```

```json
{
  "type": "PyObject"
}
```

<a id="s-4052ec263e82730c0db9c546"></a>

## otherBall

**parameter** · `s-4052ec263e82730c0db9c546`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1671">Original source, line 1671</a>

Enclosing declaration: [Ballpark::GetNextValidBallInBubble](Thunkers.cpp.md#s-e70f2d305088d80617aa67b6)

```cpp
Ball*& otherBall
```

```json
{
  "type": "Ball"
}
```

<a id="s-d6794025dc121fdbd4c9b024"></a>

## refBall

**parameter** · `s-d6794025dc121fdbd4c9b024`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1671">Original source, line 1671</a>

Enclosing declaration: [Ballpark::GetNextValidBallInBubble](Thunkers.cpp.md#s-e70f2d305088d80617aa67b6)

```cpp
const Ball* refBall
```

```json
{
  "type": "Ball"
}
```

<a id="s-258bf61a76498f1bcdaa6ddf"></a>

## validBallIndexInDict

**local** · `s-258bf61a76498f1bcdaa6ddf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1673">Original source, line 1673</a>

Enclosing declaration: [Ballpark::GetNextValidBallInBubble](Thunkers.cpp.md#s-e70f2d305088d80617aa67b6)

```cpp
int validBallIndexInDict = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-d583cd3e4fcff156d46ef0c0"></a>

## ballID

**local** · `s-d583cd3e4fcff156d46ef0c0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1679">Original source, line 1679</a>

Enclosing declaration: [Ballpark::GetNextValidBallInBubble](Thunkers.cpp.md#s-e70f2d305088d80617aa67b6)

```cpp
ID ballID = PyLong_AsLongLong(key);
```

```json
{
  "initializer": "PyLong_AsLongLong(key)",
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-03234637cb999fa36d796cf3"></a>

## GetSquaredDistanceFromClosestPointOnLineSegment

**function** · `s-03234637cb999fa36d796cf3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1693">Original source, line 1693</a>

```cpp
double GetSquaredDistanceFromClosestPointOnLineSegment(const Vector3d& a, const Vector3d& ab, const Vector3d& p)
/*
	A is the start point of the line segment AB
	AB is the vector from A to B
	P is the point for which we want to find the squared distance
*/
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "a",
      "spelling": "const Vector3d& a",
      "type": "const Vector3d&"
    },
    {
      "default": "",
      "name": "ab",
      "spelling": "const Vector3d& ab",
      "type": "const Vector3d&"
    },
    {
      "default": "",
      "name": "p",
      "spelling": "const Vector3d& p",
      "type": "const Vector3d&"
    }
  ],
  "role": "definition",
  "type": "double"
}
```

<a id="s-294c2ab184d6ec717a71c085"></a>

## a

**parameter** · `s-294c2ab184d6ec717a71c085`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1693">Original source, line 1693</a>

Enclosing declaration: [GetSquaredDistanceFromClosestPointOnLineSegment](Thunkers.cpp.md#s-03234637cb999fa36d796cf3)

```cpp
const Vector3d& a
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-26f1b1c642a002099c4b7ac6"></a>

## ab

**parameter** · `s-26f1b1c642a002099c4b7ac6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1693">Original source, line 1693</a>

Enclosing declaration: [GetSquaredDistanceFromClosestPointOnLineSegment](Thunkers.cpp.md#s-03234637cb999fa36d796cf3)

```cpp
const Vector3d& ab
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-5194952fbc99e5a1b2568d8a"></a>

## p

**parameter** · `s-5194952fbc99e5a1b2568d8a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1693">Original source, line 1693</a>

Enclosing declaration: [GetSquaredDistanceFromClosestPointOnLineSegment](Thunkers.cpp.md#s-03234637cb999fa36d796cf3)

```cpp
const Vector3d& p
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-adaa8d6b6278ebefffbe25c3"></a>

## ap

**local** · `s-adaa8d6b6278ebefffbe25c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1700">Original source, line 1700</a>

Enclosing declaration: [GetSquaredDistanceFromClosestPointOnLineSegment](Thunkers.cpp.md#s-03234637cb999fa36d796cf3)

```cpp
Vector3d ap = p - a;
```

```json
{
  "initializer": "p - a",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-a298838a78c1c02d0157494c"></a>

## c1

**local** · `s-a298838a78c1c02d0157494c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1701">Original source, line 1701</a>

Enclosing declaration: [GetSquaredDistanceFromClosestPointOnLineSegment](Thunkers.cpp.md#s-03234637cb999fa36d796cf3)

```cpp
double c1 = ap * ab;
```

```json
{
  "initializer": "ap * ab",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-07517d6519d0bd640ea9d0f5"></a>

## c2

**local** · `s-07517d6519d0bd640ea9d0f5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1708">Original source, line 1708</a>

Enclosing declaration: [GetSquaredDistanceFromClosestPointOnLineSegment](Thunkers.cpp.md#s-03234637cb999fa36d796cf3)

```cpp
double c2 = ab * ab;
```

```json
{
  "initializer": "ab * ab",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-b1bc4ec28297c1528f19f4a7"></a>

## b

**local** · `s-b1bc4ec28297c1528f19f4a7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1712">Original source, line 1712</a>

Enclosing declaration: [GetSquaredDistanceFromClosestPointOnLineSegment](Thunkers.cpp.md#s-03234637cb999fa36d796cf3)

```cpp
Vector3d b = a + ab;
```

```json
{
  "initializer": "a + ab",
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// B is the closest point
```

<a id="s-30ab06dcf75117fd174ffe43"></a>

## b

**local** · `s-30ab06dcf75117fd174ffe43`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1717">Original source, line 1717</a>

Enclosing declaration: [GetSquaredDistanceFromClosestPointOnLineSegment](Thunkers.cpp.md#s-03234637cb999fa36d796cf3)

```cpp
double b = c1 / c2;
```

```json
{
  "initializer": "c1 / c2",
  "role": "declaration",
  "type": "double"
}
```

```text
// The closest point is between the ends of the line segment
```

<a id="s-69e4bc6782f7fe7d81882b88"></a>

## closestPoint

**local** · `s-69e4bc6782f7fe7d81882b88`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1718">Original source, line 1718</a>

Enclosing declaration: [GetSquaredDistanceFromClosestPointOnLineSegment](Thunkers.cpp.md#s-03234637cb999fa36d796cf3)

```cpp
Vector3d closestPoint = a + b * ab;
```

```json
{
  "initializer": "a + b * ab",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-8f5ff48afbf33ceedab101e1"></a>

## Ballpark::GetBallIdsInCapsule

**method** · `s-8f5ff48afbf33ceedab101e1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1722">Original source, line 1722</a>

```cpp
PyObject* Ballpark::GetBallIdsInCapsule(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-cece1e24ad8c9458aeb57d9c"></a>

## args

**parameter** · `s-cece1e24ad8c9458aeb57d9c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1723">Original source, line 1723</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-1545edf79d6aab884e7bcdbc"></a>

## srcId

**local** · `s-1545edf79d6aab884e7bcdbc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1726">Original source, line 1726</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-d59064af3d6429cef33dca92"></a>

## v

**local** · `s-d59064af3d6429cef33dca92`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1727">Original source, line 1727</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
Vector3d v;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-2924a09918caf58f516a8141"></a>

## radius

**local** · `s-2924a09918caf58f516a8141`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1728">Original source, line 1728</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
double radius;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-53649fbe2d727ed6b8725cce"></a>

## otherBall

**local** · `s-53649fbe2d727ed6b8725cce`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1740">Original source, line 1740</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
Ball *otherBall = NULL;
```

```json
{
  "initializer": "NULL",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-e91d82740c60f81849c4560c"></a>

## refBall

**local** · `s-e91d82740c60f81849c4560c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1741">Original source, line 1741</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
Ball *refBall = mBalls[srcId];
```

```json
{
  "initializer": "mBalls[srcId]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-5d947ffddefd58ce4d0ee804"></a>

## theBubble

**local** · `s-5d947ffddefd58ce4d0ee804`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1747">Original source, line 1747</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
PyObject *theBubble = GetActiveBubbleForBall(refBall);
```

```json
{
  "initializer": "GetActiveBubbleForBall(refBall)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-bd178856bcb3d6ca6ef82d2f"></a>

## ret

**local** · `s-bd178856bcb3d6ca6ef82d2f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1748">Original source, line 1748</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
PyObject* ret = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-125f7347bb8507086074ae1e"></a>

## center

**local** · `s-125f7347bb8507086074ae1e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1749">Original source, line 1749</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
const Vector3d center = refBall->mNewPos;
```

```json
{
  "initializer": "refBall->mNewPos",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-0da97733349b5f200bc778d4"></a>

## pos

**local** · `s-0da97733349b5f200bc778d4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1754">Original source, line 1754</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
Py_ssize_t pos = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "Py_ssize_t"
}
```

```text
// Cycle over all balls
```

<a id="s-93865c4c6e72c6fe483dcb47"></a>

## key

**local** · `s-93865c4c6e72c6fe483dcb47`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1755">Original source, line 1755</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
PyObject *key;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-42842c7eec3bea78a582c2b3"></a>

## value

**local** · `s-42842c7eec3bea78a582c2b3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1756">Original source, line 1756</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
PyObject *value;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-82aaf1300b59d9f958519db6"></a>

## distanceSq

**local** · `s-82aaf1300b59d9f958519db6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1760">Original source, line 1760</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
double distanceSq = GetSquaredDistanceFromClosestPointOnLineSegment(center, v, otherBall->mNewPos);
```

```json
{
  "initializer": "GetSquaredDistanceFromClosestPointOnLineSegment(center, v, otherBall->mNewPos)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-622d71e0c1b814e9e9083c8c"></a>

## inflatedRadiusSq

**local** · `s-622d71e0c1b814e9e9083c8c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1761">Original source, line 1761</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
double inflatedRadiusSq = (radius + otherBall->mRadius) * (radius + otherBall->mRadius);
```

```json
{
  "initializer": "(radius + otherBall->mRadius) * (radius + otherBall->mRadius)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-66dbc45c825e8bd223b9c993"></a>

## val

**local** · `s-66dbc45c825e8bd223b9c993`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1764">Original source, line 1764</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
PyObject *val = PyLong_FromLongLong(otherBall->mId);
```

```json
{
  "initializer": "PyLong_FromLongLong(otherBall->mId)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-54e82ada8fcef45fb1fa4d9f"></a>

## Py\_DECREF

**macro\_use** · `s-54e82ada8fcef45fb1fa4d9f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1766">Original source, line 1766</a>

Enclosing declaration: [Ballpark::GetBallIdsInCapsule](Thunkers.cpp.md#s-8f5ff48afbf33ceedab101e1)

```cpp
Py_DECREF(val)
```

```json
{
  "arguments": [
    "val"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-7de36a432c313ab8642d93f2"></a>

## Ballpark::PyGetCenterDist

**method** · `s-7de36a432c313ab8642d93f2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1774">Original source, line 1774</a>

```cpp
PyObject* Ballpark::PyGetCenterDist(
    PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-8bd22a0a6132a51be482169f"></a>

## args

**parameter** · `s-8bd22a0a6132a51be482169f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1775">Original source, line 1775</a>

Enclosing declaration: [Ballpark::PyGetCenterDist](Thunkers.cpp.md#s-7de36a432c313ab8642d93f2)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-b8ea70958addb24bba74e154"></a>

## id1

**local** · `s-b8ea70958addb24bba74e154`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1778">Original source, line 1778</a>

Enclosing declaration: [Ballpark::PyGetCenterDist](Thunkers.cpp.md#s-7de36a432c313ab8642d93f2)

```cpp
ID id1;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-c265ad9dc1ad776b1c61f9b0"></a>

## id2

**local** · `s-c265ad9dc1ad776b1c61f9b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1779">Original source, line 1779</a>

Enclosing declaration: [Ballpark::PyGetCenterDist](Thunkers.cpp.md#s-7de36a432c313ab8642d93f2)

```cpp
ID id2;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-7878c1fced0518449ebebcd3"></a>

## ball1

**local** · `s-7878c1fced0518449ebebcd3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1788">Original source, line 1788</a>

Enclosing declaration: [Ballpark::PyGetCenterDist](Thunkers.cpp.md#s-7de36a432c313ab8642d93f2)

```cpp
Ball *ball1,*ball2;
```

```json
{
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-ce46b7b4f71165f7c475db26"></a>

## ball2

**local** · `s-ce46b7b4f71165f7c475db26`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1788">Original source, line 1788</a>

Enclosing declaration: [Ballpark::PyGetCenterDist](Thunkers.cpp.md#s-7de36a432c313ab8642d93f2)

```cpp
Ball *ball1,*ball2;
```

```json
{
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-6458873f68149f5903493e5e"></a>

## Py\_INCREF

**macro\_use** · `s-6458873f68149f5903493e5e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1794">Original source, line 1794</a>

Enclosing declaration: [Ballpark::PyGetCenterDist](Thunkers.cpp.md#s-7de36a432c313ab8642d93f2)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-d4d7c596e13f6fb80fad234c"></a>

## Py\_None

**macro\_use** · `s-d4d7c596e13f6fb80fad234c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1794">Original source, line 1794</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-6458873f68149f5903493e5e)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-180bdae6809125f7e9d143b2"></a>

## Py\_None

**macro\_use** · `s-180bdae6809125f7e9d143b2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1795">Original source, line 1795</a>

Enclosing declaration: [Ballpark::PyGetCenterDist](Thunkers.cpp.md#s-7de36a432c313ab8642d93f2)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-1acfbb3d2580287329872259"></a>

## Ballpark::PyGetSurfaceDist

**method** · `s-1acfbb3d2580287329872259`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1798">Original source, line 1798</a>

```cpp
PyObject* Ballpark::PyGetSurfaceDist(
    PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-84eb19dc2d82caa40ade48d9"></a>

## args

**parameter** · `s-84eb19dc2d82caa40ade48d9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1799">Original source, line 1799</a>

Enclosing declaration: [Ballpark::PyGetSurfaceDist](Thunkers.cpp.md#s-1acfbb3d2580287329872259)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-de98ff82b2fc5858ac54e9a3"></a>

## id1

**local** · `s-de98ff82b2fc5858ac54e9a3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1802">Original source, line 1802</a>

Enclosing declaration: [Ballpark::PyGetSurfaceDist](Thunkers.cpp.md#s-1acfbb3d2580287329872259)

```cpp
ID id1;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-91fde1f6b436db88b33e8ed9"></a>

## id2

**local** · `s-91fde1f6b436db88b33e8ed9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1803">Original source, line 1803</a>

Enclosing declaration: [Ballpark::PyGetSurfaceDist](Thunkers.cpp.md#s-1acfbb3d2580287329872259)

```cpp
ID id2;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-df426fb8abec209a13198201"></a>

## ball1

**local** · `s-df426fb8abec209a13198201`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1812">Original source, line 1812</a>

Enclosing declaration: [Ballpark::PyGetSurfaceDist](Thunkers.cpp.md#s-1acfbb3d2580287329872259)

```cpp
Ball *ball1,*ball2;
```

```json
{
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-597e52c0346e66e2ef5502f3"></a>

## ball2

**local** · `s-597e52c0346e66e2ef5502f3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1812">Original source, line 1812</a>

Enclosing declaration: [Ballpark::PyGetSurfaceDist](Thunkers.cpp.md#s-1acfbb3d2580287329872259)

```cpp
Ball *ball1,*ball2;
```

```json
{
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-cc1b20f723bb712b71f08193"></a>

## Py\_INCREF

**macro\_use** · `s-cc1b20f723bb712b71f08193`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1818">Original source, line 1818</a>

Enclosing declaration: [Ballpark::PyGetSurfaceDist](Thunkers.cpp.md#s-1acfbb3d2580287329872259)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-f7e27a00663dedc769b4499b"></a>

## Py\_None

**macro\_use** · `s-f7e27a00663dedc769b4499b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1818">Original source, line 1818</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-cc1b20f723bb712b71f08193)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-3cc96258aacc20c78ce14c06"></a>

## Py\_None

**macro\_use** · `s-3cc96258aacc20c78ce14c06`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1819">Original source, line 1819</a>

Enclosing declaration: [Ballpark::PyGetSurfaceDist](Thunkers.cpp.md#s-1acfbb3d2580287329872259)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-9fcc4b510bd31cf8648881b5"></a>

## Ballpark::PyCheckVisibility

**method** · `s-9fcc4b510bd31cf8648881b5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1824">Original source, line 1824</a>

```cpp
PyObject* Ballpark::PyCheckVisibility(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyCheckVisibility
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-9eef6080b0ad791327ef3f84"></a>

## args

**parameter** · `s-9eef6080b0ad791327ef3f84`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1825">Original source, line 1825</a>

Enclosing declaration: [Ballpark::PyCheckVisibility](Thunkers.cpp.md#s-9fcc4b510bd31cf8648881b5)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-405f31d457bc0159d2c41142"></a>

## srcId

**local** · `s-405f31d457bc0159d2c41142`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1828">Original source, line 1828</a>

Enclosing declaration: [Ballpark::PyCheckVisibility](Thunkers.cpp.md#s-9fcc4b510bd31cf8648881b5)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-6e262cc280edabdce18f2623"></a>

## dstId

**local** · `s-6e262cc280edabdce18f2623`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1829">Original source, line 1829</a>

Enclosing declaration: [Ballpark::PyCheckVisibility](Thunkers.cpp.md#s-9fcc4b510bd31cf8648881b5)

```cpp
ID dstId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-4854404da0e3a56cc48e4daa"></a>

## visible

**local** · `s-4854404da0e3a56cc48e4daa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1837">Original source, line 1837</a>

Enclosing declaration: [Ballpark::PyCheckVisibility](Thunkers.cpp.md#s-9fcc4b510bd31cf8648881b5)

```cpp
ID visible = CheckVisibility(srcId,dstId);
```

```json
{
  "initializer": "CheckVisibility(srcId,dstId)",
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-532bb9644b7c3b2122511eb1"></a>

## Ballpark::PyCloakBall

**method** · `s-532bb9644b7c3b2122511eb1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1846">Original source, line 1846</a>

```cpp
PyObject* Ballpark::PyCloakBall(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyCloakBall
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-93a37410764a19fff0368320"></a>

## args

**parameter** · `s-93a37410764a19fff0368320`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1847">Original source, line 1847</a>

Enclosing declaration: [Ballpark::PyCloakBall](Thunkers.cpp.md#s-532bb9644b7c3b2122511eb1)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-7606db0228b2461a67a14074"></a>

## srcId

**local** · `s-7606db0228b2461a67a14074`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1850">Original source, line 1850</a>

Enclosing declaration: [Ballpark::PyCloakBall](Thunkers.cpp.md#s-532bb9644b7c3b2122511eb1)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-f4fe646db0a32532f4559132"></a>

## cloakMode

**local** · `s-f4fe646db0a32532f4559132`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1851">Original source, line 1851</a>

Enclosing declaration: [Ballpark::PyCloakBall](Thunkers.cpp.md#s-532bb9644b7c3b2122511eb1)

```cpp
char cloakMode = DSTNORMALCLOAK;
```

```json
{
  "initializer": "DSTNORMALCLOAK",
  "role": "declaration",
  "type": "char"
}
```

<a id="s-f5ca63d9dc760e2bd1992540"></a>

## range

**local** · `s-f5ca63d9dc760e2bd1992540`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1852">Original source, line 1852</a>

Enclosing declaration: [Ballpark::PyCloakBall](Thunkers.cpp.md#s-532bb9644b7c3b2122511eb1)

```cpp
float range = 2000.0;
```

```json
{
  "initializer": "2000.0",
  "role": "declaration",
  "type": "float"
}
```

```text
// Note: optional argument
```

<a id="s-9851db1daa2003e455f0c9f2"></a>

## Py\_INCREF

**macro\_use** · `s-9851db1daa2003e455f0c9f2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1863">Original source, line 1863</a>

Enclosing declaration: [Ballpark::PyCloakBall](Thunkers.cpp.md#s-532bb9644b7c3b2122511eb1)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-e53eaf6216bfa50c4346b9da"></a>

## Py\_None

**macro\_use** · `s-e53eaf6216bfa50c4346b9da`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1863">Original source, line 1863</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-9851db1daa2003e455f0c9f2)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-a8657a7f2ced9a78bfa0743c"></a>

## Py\_None

**macro\_use** · `s-a8657a7f2ced9a78bfa0743c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1864">Original source, line 1864</a>

Enclosing declaration: [Ballpark::PyCloakBall](Thunkers.cpp.md#s-532bb9644b7c3b2122511eb1)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-bc970a6505fde20934fe9167"></a>

## Ballpark::PyUncloakBall

**method** · `s-bc970a6505fde20934fe9167`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1870">Original source, line 1870</a>

```cpp
PyObject* Ballpark::PyUncloakBall(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyUncloakBall
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-19a9a8dcbb49a7a7ba891214"></a>

## args

**parameter** · `s-19a9a8dcbb49a7a7ba891214`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1871">Original source, line 1871</a>

Enclosing declaration: [Ballpark::PyUncloakBall](Thunkers.cpp.md#s-bc970a6505fde20934fe9167)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-11d8c3c69afbdf5aef3b9211"></a>

## srcId

**local** · `s-11d8c3c69afbdf5aef3b9211`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1874">Original source, line 1874</a>

Enclosing declaration: [Ballpark::PyUncloakBall](Thunkers.cpp.md#s-bc970a6505fde20934fe9167)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-44f69ab4addc6d68b4489c56"></a>

## Py\_INCREF

**macro\_use** · `s-44f69ab4addc6d68b4489c56`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1883">Original source, line 1883</a>

Enclosing declaration: [Ballpark::PyUncloakBall](Thunkers.cpp.md#s-bc970a6505fde20934fe9167)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-fd27cbcdf0bfe7681366b989"></a>

## Py\_None

**macro\_use** · `s-fd27cbcdf0bfe7681366b989`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1883">Original source, line 1883</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-44f69ab4addc6d68b4489c56)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-4d448a6c56e6694f0738eea3"></a>

## Py\_None

**macro\_use** · `s-4d448a6c56e6694f0738eea3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1884">Original source, line 1884</a>

Enclosing declaration: [Ballpark::PyUncloakBall](Thunkers.cpp.md#s-bc970a6505fde20934fe9167)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-d9d6c8b683bc697807335d11"></a>

## Ballpark::PySetBallFormation

**method** · `s-d9d6c8b683bc697807335d11`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1899">Original source, line 1899</a>

```cpp
PyObject* Ballpark::PySetBallFormation(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetBallFormation
```

```text
//
```

```text
// WARNING:
```

```text
// The formation code is old abandoned code that needs to get removed or seriously worked on,
```

```text
// because it relies on orientation which is not guaranteed to be equal between server and client
```

```text
// because ball orientation gets "snapped" when a new ball is added to the park, which can result
```

```text
// in inconsistencies between client/server when it comes to rotation for that tick,
```

```text
// at least when using the old collision method. This formation code is not used for the formation
```

```text
// flight which is currently available in Eve Online,
```

```text
// that formation flight behavior was put together in Python
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-645b16a497dc98fdf5223b6d"></a>

## args

**parameter** · `s-645b16a497dc98fdf5223b6d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1900">Original source, line 1900</a>

Enclosing declaration: [Ballpark::PySetBallFormation](Thunkers.cpp.md#s-d9d6c8b683bc697807335d11)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-d9245f58e7f00f8f48a6c216"></a>

## srcId

**local** · `s-d9245f58e7f00f8f48a6c216`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1903">Original source, line 1903</a>

Enclosing declaration: [Ballpark::PySetBallFormation](Thunkers.cpp.md#s-d9d6c8b683bc697807335d11)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-2499d90ef3404cb582864f07"></a>

## formationID

**local** · `s-2499d90ef3404cb582864f07`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1904">Original source, line 1904</a>

Enclosing declaration: [Ballpark::PySetBallFormation](Thunkers.cpp.md#s-d9d6c8b683bc697807335d11)

```cpp
int formationID;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-9830a0f64d6376a4566789f7"></a>

## Py\_INCREF

**macro\_use** · `s-9830a0f64d6376a4566789f7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1914">Original source, line 1914</a>

Enclosing declaration: [Ballpark::PySetBallFormation](Thunkers.cpp.md#s-d9d6c8b683bc697807335d11)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-bf53deafc0a8e3cccd6a0c3d"></a>

## Py\_None

**macro\_use** · `s-bf53deafc0a8e3cccd6a0c3d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1914">Original source, line 1914</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-9830a0f64d6376a4566789f7)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-3ea25b92a68669ec08b7fe11"></a>

## Py\_None

**macro\_use** · `s-3ea25b92a68669ec08b7fe11`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1915">Original source, line 1915</a>

Enclosing declaration: [Ballpark::PySetBallFormation](Thunkers.cpp.md#s-d9d6c8b683bc697807335d11)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-292c862485df0906530d73dd"></a>

## Ballpark::PyLoadFormations

**method** · `s-292c862485df0906530d73dd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1921">Original source, line 1921</a>

```cpp
PyObject* Ballpark::PyLoadFormations(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyLoadFormations
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-7be64daf8345a03d0c06f0b9"></a>

## args

**parameter** · `s-7be64daf8345a03d0c06f0b9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1922">Original source, line 1922</a>

Enclosing declaration: [Ballpark::PyLoadFormations](Thunkers.cpp.md#s-292c862485df0906530d73dd)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-fcb48a1907b2a530c09ee5d5"></a>

## formationList

**local** · `s-fcb48a1907b2a530c09ee5d5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1925">Original source, line 1925</a>

Enclosing declaration: [Ballpark::PyLoadFormations](Thunkers.cpp.md#s-292c862485df0906530d73dd)

```cpp
PyObject *formationList;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-a18cf371fe4cf14123a1ad60"></a>

## numberOfFormations

**local** · `s-a18cf371fe4cf14123a1ad60`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1935">Original source, line 1935</a>

Enclosing declaration: [Ballpark::PyLoadFormations](Thunkers.cpp.md#s-292c862485df0906530d73dd)

```cpp
size_t numberOfFormations = PyTuple_Size(formationList);
```

```json
{
  "initializer": "PyTuple_Size(formationList)",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-ad66d86c79e19f12201d8551"></a>

## i

**local** · `s-ad66d86c79e19f12201d8551`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1936">Original source, line 1936</a>

Enclosing declaration: [Ballpark::PyLoadFormations](Thunkers.cpp.md#s-292c862485df0906530d73dd)

```cpp
size_t i = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-ed192aef9a96f828b9aa97b0"></a>

## formation

**local** · `s-ed192aef9a96f828b9aa97b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1938">Original source, line 1938</a>

Enclosing declaration: [Ballpark::PyLoadFormations](Thunkers.cpp.md#s-292c862485df0906530d73dd)

```cpp
PyObject *formation = PyTuple_GetItem(formationList, i);
```

```json
{
  "initializer": "PyTuple_GetItem(formationList, i)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-4e31b87928a9dc7616a0f704"></a>

## vectorList

**local** · `s-4e31b87928a9dc7616a0f704`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1939">Original source, line 1939</a>

Enclosing declaration: [Ballpark::PyLoadFormations](Thunkers.cpp.md#s-292c862485df0906530d73dd)

```cpp
PyObject *vectorList = PyTuple_GetItem(formation, 1);
```

```json
{
  "initializer": "PyTuple_GetItem(formation, 1)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-e3dc72055da535b8d2aa7c9d"></a>

## Py\_INCREF

**macro\_use** · `s-e3dc72055da535b8d2aa7c9d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1943">Original source, line 1943</a>

Enclosing declaration: [Ballpark::PyLoadFormations](Thunkers.cpp.md#s-292c862485df0906530d73dd)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-7005b7ead2e4cb5e7ce88f62"></a>

## Py\_None

**macro\_use** · `s-7005b7ead2e4cb5e7ce88f62`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1943">Original source, line 1943</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-e3dc72055da535b8d2aa7c9d)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-c208a538dc3eda242ba15e9b"></a>

## Py\_None

**macro\_use** · `s-c208a538dc3eda242ba15e9b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1944">Original source, line 1944</a>

Enclosing declaration: [Ballpark::PyLoadFormations](Thunkers.cpp.md#s-292c862485df0906530d73dd)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-132c123797fc93cf4238a3f0"></a>

## Ballpark::PySetBoxObject

**method** · `s-132c123797fc93cf4238a3f0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1950">Original source, line 1950</a>

```cpp
PyObject* Ballpark::PySetBoxObject(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PySetBoxObject()
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-974b7b63aeba553be2cc2f00"></a>

## args

**parameter** · `s-974b7b63aeba553be2cc2f00`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1951">Original source, line 1951</a>

Enclosing declaration: [Ballpark::PySetBoxObject](Thunkers.cpp.md#s-132c123797fc93cf4238a3f0)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-826ccbf84cc8bfc0863e4248"></a>

## object

**local** · `s-826ccbf84cc8bfc0863e4248`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1954">Original source, line 1954</a>

Enclosing declaration: [Ballpark::PySetBoxObject](Thunkers.cpp.md#s-132c123797fc93cf4238a3f0)

```cpp
PyObject *object;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-b76933732f8ed40bad13e17f"></a>

## x

**local** · `s-b76933732f8ed40bad13e17f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1955">Original source, line 1955</a>

Enclosing declaration: [Ballpark::PySetBoxObject](Thunkers.cpp.md#s-132c123797fc93cf4238a3f0)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-1a78c31239ff48e6e1f4dcbc"></a>

## y

**local** · `s-1a78c31239ff48e6e1f4dcbc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1955">Original source, line 1955</a>

Enclosing declaration: [Ballpark::PySetBoxObject](Thunkers.cpp.md#s-132c123797fc93cf4238a3f0)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4ade7e000f461dcfcfec8aca"></a>

## z

**local** · `s-4ade7e000f461dcfcfec8aca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1955">Original source, line 1955</a>

Enclosing declaration: [Ballpark::PySetBoxObject](Thunkers.cpp.md#s-132c123797fc93cf4238a3f0)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-8cc3ae0586aa40855bc7efc1"></a>

## top

**local** · `s-8cc3ae0586aa40855bc7efc1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1966">Original source, line 1966</a>

Enclosing declaration: [Ballpark::PySetBoxObject](Thunkers.cpp.md#s-132c123797fc93cf4238a3f0)

```cpp
Box *top = mPartition->GetExistingTopBox(Vector3d(x,y,z));
```

```json
{
  "initializer": "mPartition->GetExistingTopBox(Vector3d(x,y,z))",
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-e6501fb56efbe5b99e2fb235"></a>

## success

**local** · `s-e6501fb56efbe5b99e2fb235`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1968">Original source, line 1968</a>

Enclosing declaration: [Ballpark::PySetBoxObject](Thunkers.cpp.md#s-132c123797fc93cf4238a3f0)

```cpp
int success = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-9427aad7e27616450647706d"></a>

## Ballpark::PyGetBoxObject

**method** · `s-9427aad7e27616450647706d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1981">Original source, line 1981</a>

```cpp
PyObject* Ballpark::PyGetBoxObject(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyGetBoxObject()
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-e2ac7739b31190847ba89340"></a>

## args

**parameter** · `s-e2ac7739b31190847ba89340`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1982">Original source, line 1982</a>

Enclosing declaration: [Ballpark::PyGetBoxObject](Thunkers.cpp.md#s-9427aad7e27616450647706d)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-2b214cff528ad614fde9a9ec"></a>

## x

**local** · `s-2b214cff528ad614fde9a9ec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1985">Original source, line 1985</a>

Enclosing declaration: [Ballpark::PyGetBoxObject](Thunkers.cpp.md#s-9427aad7e27616450647706d)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-7773245627890501e4029a84"></a>

## y

**local** · `s-7773245627890501e4029a84`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1985">Original source, line 1985</a>

Enclosing declaration: [Ballpark::PyGetBoxObject](Thunkers.cpp.md#s-9427aad7e27616450647706d)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-f7c46d55585b7ff97ce34e47"></a>

## z

**local** · `s-f7c46d55585b7ff97ce34e47`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1985">Original source, line 1985</a>

Enclosing declaration: [Ballpark::PyGetBoxObject](Thunkers.cpp.md#s-9427aad7e27616450647706d)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-9d4541e646008ddc8953015b"></a>

## top

**local** · `s-9d4541e646008ddc8953015b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1993">Original source, line 1993</a>

Enclosing declaration: [Ballpark::PyGetBoxObject](Thunkers.cpp.md#s-9427aad7e27616450647706d)

```cpp
Box *top = mPartition->GetExistingTopBox(Vector3d(x,y,z));
```

```json
{
  "initializer": "mPartition->GetExistingTopBox(Vector3d(x,y,z))",
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-87a375342e0b08ab91247c2e"></a>

## Py\_INCREF

**macro\_use** · `s-87a375342e0b08ab91247c2e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L1999">Original source, line 1999</a>

Enclosing declaration: [Ballpark::PyGetBoxObject](Thunkers.cpp.md#s-9427aad7e27616450647706d)

```cpp
Py_INCREF(top->mObject)
```

```json
{
  "arguments": [
    "top->mObject"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-99aa54f38b193f15ec3c63ed"></a>

## Py\_INCREF

**macro\_use** · `s-99aa54f38b193f15ec3c63ed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2004">Original source, line 2004</a>

Enclosing declaration: [Ballpark::PyGetBoxObject](Thunkers.cpp.md#s-9427aad7e27616450647706d)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-3d9b982f563e62a0a589c3a3"></a>

## Py\_None

**macro\_use** · `s-3d9b982f563e62a0a589c3a3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2004">Original source, line 2004</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-99aa54f38b193f15ec3c63ed)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-2b7c0a83f41b58c6d545f9b9"></a>

## Py\_None

**macro\_use** · `s-2b7c0a83f41b58c6d545f9b9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2005">Original source, line 2005</a>

Enclosing declaration: [Ballpark::PyGetBoxObject](Thunkers.cpp.md#s-9427aad7e27616450647706d)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-eabaec312091e2dce37aacbe"></a>

## Ballpark::PyGetBubbleAtCoordinates

**method** · `s-eabaec312091e2dce37aacbe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2011">Original source, line 2011</a>

```cpp
PyObject* Ballpark::PyGetBubbleAtCoordinates(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyGetBubbleAtCoordinates()
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-cf31fe713cd4e61fe0e1533c"></a>

## args

**parameter** · `s-cf31fe713cd4e61fe0e1533c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2012">Original source, line 2012</a>

Enclosing declaration: [Ballpark::PyGetBubbleAtCoordinates](Thunkers.cpp.md#s-eabaec312091e2dce37aacbe)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-ebb11fcb3242d4ab821b1992"></a>

## x

**local** · `s-ebb11fcb3242d4ab821b1992`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2015">Original source, line 2015</a>

Enclosing declaration: [Ballpark::PyGetBubbleAtCoordinates](Thunkers.cpp.md#s-eabaec312091e2dce37aacbe)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4807366e77e487c00d6dd6d8"></a>

## y

**local** · `s-4807366e77e487c00d6dd6d8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2015">Original source, line 2015</a>

Enclosing declaration: [Ballpark::PyGetBubbleAtCoordinates](Thunkers.cpp.md#s-eabaec312091e2dce37aacbe)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4e223bef0163687ce2882439"></a>

## z

**local** · `s-4e223bef0163687ce2882439`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2015">Original source, line 2015</a>

Enclosing declaration: [Ballpark::PyGetBubbleAtCoordinates](Thunkers.cpp.md#s-eabaec312091e2dce37aacbe)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-9cd45fcbd2a8c9dceb3edaab"></a>

## top

**local** · `s-9cd45fcbd2a8c9dceb3edaab`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2023">Original source, line 2023</a>

Enclosing declaration: [Ballpark::PyGetBubbleAtCoordinates](Thunkers.cpp.md#s-eabaec312091e2dce37aacbe)

```cpp
Box *top = mPartition->GetExistingTopBox(Vector3d(x,y,z));
```

```json
{
  "initializer": "mPartition->GetExistingTopBox(Vector3d(x,y,z))",
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-4af8ccccbde507ea63681280"></a>

## Py\_INCREF

**macro\_use** · `s-4af8ccccbde507ea63681280`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2028">Original source, line 2028</a>

Enclosing declaration: [Ballpark::PyGetBubbleAtCoordinates](Thunkers.cpp.md#s-eabaec312091e2dce37aacbe)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-328a997314859e671507fe97"></a>

## Py\_None

**macro\_use** · `s-328a997314859e671507fe97`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2028">Original source, line 2028</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-4af8ccccbde507ea63681280)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-7c54b786bf6f235f4521ca0e"></a>

## Py\_None

**macro\_use** · `s-7c54b786bf6f235f4521ca0e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2029">Original source, line 2029</a>

Enclosing declaration: [Ballpark::PyGetBubbleAtCoordinates](Thunkers.cpp.md#s-eabaec312091e2dce37aacbe)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-d3b2f4c95a4e69362ed85a3b"></a>

## Ballpark::PyCopyBubbles

**method** · `s-d3b2f4c95a4e69362ed85a3b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2035">Original source, line 2035</a>

```cpp
PyObject* Ballpark::PyCopyBubbles(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyCopyBubbles
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-be223e6fa8fa34cbed3a1add"></a>

## args

**parameter** · `s-be223e6fa8fa34cbed3a1add`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2036">Original source, line 2036</a>

Enclosing declaration: [Ballpark::PyCopyBubbles](Thunkers.cpp.md#s-d3b2f4c95a4e69362ed85a3b)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-e9aae05d7b5f8bfe8f65b347"></a>

## Py\_INCREF

**macro\_use** · `s-e9aae05d7b5f8bfe8f65b347`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2040">Original source, line 2040</a>

Enclosing declaration: [Ballpark::PyCopyBubbles](Thunkers.cpp.md#s-d3b2f4c95a4e69362ed85a3b)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-9a949e2f9afaa7a35323e820"></a>

## Py\_None

**macro\_use** · `s-9a949e2f9afaa7a35323e820`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2040">Original source, line 2040</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-e9aae05d7b5f8bfe8f65b347)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-601495343c1acbd9af241374"></a>

## Py\_None

**macro\_use** · `s-601495343c1acbd9af241374`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2041">Original source, line 2041</a>

Enclosing declaration: [Ballpark::PyCopyBubbles](Thunkers.cpp.md#s-d3b2f4c95a4e69362ed85a3b)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-7359ee6094df3539891a682a"></a>

## Ballpark::PyGetAccuracy

**method** · `s-7359ee6094df3539891a682a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2044">Original source, line 2044</a>

```cpp
PyObject* Ballpark::PyGetAccuracy(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-d57dbb0fd32be93f39c4120f"></a>

## args

**parameter** · `s-d57dbb0fd32be93f39c4120f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2045">Original source, line 2045</a>

Enclosing declaration: [Ballpark::PyGetAccuracy](Thunkers.cpp.md#s-7359ee6094df3539891a682a)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-55c6590bc4163fef797a9482"></a>

## srcId

**local** · `s-55c6590bc4163fef797a9482`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2048">Original source, line 2048</a>

Enclosing declaration: [Ballpark::PyGetAccuracy](Thunkers.cpp.md#s-7359ee6094df3539891a682a)

```cpp
ID srcId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-efbf62cbd1122a0293b6c858"></a>

## dstId

**local** · `s-efbf62cbd1122a0293b6c858`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2049">Original source, line 2049</a>

Enclosing declaration: [Ballpark::PyGetAccuracy](Thunkers.cpp.md#s-7359ee6094df3539891a682a)

```cpp
ID dstId;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-f42112612ad3736975a1e90f"></a>

## fallOff

**local** · `s-f42112612ad3736975a1e90f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2051">Original source, line 2051</a>

Enclosing declaration: [Ballpark::PyGetAccuracy](Thunkers.cpp.md#s-7359ee6094df3539891a682a)

```cpp
double fallOff;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-1fb4079cd032e80b8f814b26"></a>

## optimalRange

**local** · `s-1fb4079cd032e80b8f814b26`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2052">Original source, line 2052</a>

Enclosing declaration: [Ballpark::PyGetAccuracy](Thunkers.cpp.md#s-7359ee6094df3539891a682a)

```cpp
double optimalRange;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-55486b174e03692f061c0c1b"></a>

## trackingSpeed

**local** · `s-55486b174e03692f061c0c1b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2053">Original source, line 2053</a>

Enclosing declaration: [Ballpark::PyGetAccuracy](Thunkers.cpp.md#s-7359ee6094df3539891a682a)

```cpp
double trackingSpeed;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-3cc7d487b922a0a00141e4ad"></a>

## signatureRadius

**local** · `s-3cc7d487b922a0a00141e4ad`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2054">Original source, line 2054</a>

Enclosing declaration: [Ballpark::PyGetAccuracy](Thunkers.cpp.md#s-7359ee6094df3539891a682a)

```cpp
double signatureRadius;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-122a319c30a58987134743b5"></a>

## optimalSignatureRadius

**local** · `s-122a319c30a58987134743b5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2055">Original source, line 2055</a>

Enclosing declaration: [Ballpark::PyGetAccuracy](Thunkers.cpp.md#s-7359ee6094df3539891a682a)

```cpp
double optimalSignatureRadius;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

```text
// Note: optional argument
```

<a id="s-3e3f309687ef270f6232b84c"></a>

## acc

**local** · `s-3e3f309687ef270f6232b84c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2069">Original source, line 2069</a>

Enclosing declaration: [Ballpark::PyGetAccuracy](Thunkers.cpp.md#s-7359ee6094df3539891a682a)

```cpp
double acc = GetAccuracy(srcId, dstId, optimalRange, fallOff, trackingSpeed, signatureRadius, optimalSignatureRadius);
```

```json
{
  "initializer": "GetAccuracy(srcId, dstId, optimalRange, fallOff, trackingSpeed, signatureRadius, optimalSignatureRadius)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-7a2098eea7cfdcf89d550903"></a>

## list

**local** · `s-7a2098eea7cfdcf89d550903`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2071">Original source, line 2071</a>

Enclosing declaration: [Ballpark::PyGetAccuracy](Thunkers.cpp.md#s-7359ee6094df3539891a682a)

```cpp
PyObject *list = PyList_New(3);
```

```json
{
  "initializer": "PyList_New(3)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-13405bc7ba2da6d6cf5aa99f"></a>

## PyList\_SET\_ITEM

**macro\_use** · `s-13405bc7ba2da6d6cf5aa99f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2072">Original source, line 2072</a>

Enclosing declaration: [Ballpark::PyGetAccuracy](Thunkers.cpp.md#s-7359ee6094df3539891a682a)

```cpp
PyList_SET_ITEM(list,0,PyFloat_FromDouble(acc))
```

```json
{
  "arguments": [
    "list",
    "0",
    "PyFloat_FromDouble(acc)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-2458720c937855b853c84e8b"></a>

## PyList\_SET\_ITEM

**macro\_use** · `s-2458720c937855b853c84e8b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2073">Original source, line 2073</a>

Enclosing declaration: [Ballpark::PyGetAccuracy](Thunkers.cpp.md#s-7359ee6094df3539891a682a)

```cpp
PyList_SET_ITEM(list,1,PyFloat_FromDouble(optimalRange))
```

```json
{
  "arguments": [
    "list",
    "1",
    "PyFloat_FromDouble(optimalRange)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-9849645bed6976a2570623b1"></a>

## PyList\_SET\_ITEM

**macro\_use** · `s-9849645bed6976a2570623b1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2074">Original source, line 2074</a>

Enclosing declaration: [Ballpark::PyGetAccuracy](Thunkers.cpp.md#s-7359ee6094df3539891a682a)

```cpp
PyList_SET_ITEM(list,2,PyFloat_FromDouble(trackingSpeed))
```

```json
{
  "arguments": [
    "list",
    "2",
    "PyFloat_FromDouble(trackingSpeed)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-8d2ae0f75c9333814a0e35ca"></a>

## Ballpark::PyReadFullStateFromStream

**method** · `s-8d2ae0f75c9333814a0e35ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2083">Original source, line 2083</a>

```cpp
PyObject* Ballpark::PyReadFullStateFromStream(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Ballpark::PyApplyDump()
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-6a3619e842bcdadf46ed75a3"></a>

## args

**parameter** · `s-6a3619e842bcdadf46ed75a3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2084">Original source, line 2084</a>

Enclosing declaration: [Ballpark::PyReadFullStateFromStream](Thunkers.cpp.md#s-8d2ae0f75c9333814a0e35ca)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-753389f5f6c30f6df41f5372"></a>

## s

**local** · `s-753389f5f6c30f6df41f5372`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2087">Original source, line 2087</a>

Enclosing declaration: [Ballpark::PyReadFullStateFromStream](Thunkers.cpp.md#s-8d2ae0f75c9333814a0e35ca)

```cpp
PyObject* s;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-fe8b80649a1f20418de56b92"></a>

## partial

**local** · `s-fe8b80649a1f20418de56b92`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2088">Original source, line 2088</a>

Enclosing declaration: [Ballpark::PyReadFullStateFromStream](Thunkers.cpp.md#s-8d2ae0f75c9333814a0e35ca)

```cpp
int partial = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-283ca1811ed4c22e4ea16563"></a>

## sp

**local** · `s-283ca1811ed4c22e4ea16563`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2092">Original source, line 2092</a>

Enclosing declaration: [Ballpark::PyReadFullStateFromStream](Thunkers.cpp.md#s-8d2ae0f75c9333814a0e35ca)

```cpp
IBlueStreamPtr sp(s);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(s)",
  "parenthesized_spelling": "(s)",
  "role": "declaration",
  "type": "IBlueStreamPtr",
  "value_declaration_evidence": [
    "s-753389f5f6c30f6df41f5372"
  ]
}
```

<a id="s-065ea07b37d6153eeff5b17e"></a>

## errorCondition

**local** · `s-065ea07b37d6153eeff5b17e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2099">Original source, line 2099</a>

Enclosing declaration: [Ballpark::PyReadFullStateFromStream](Thunkers.cpp.md#s-8d2ae0f75c9333814a0e35ca)

```cpp
bool errorCondition = false;
```

```json
{
  "initializer": "false",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-e63473684ee479363c8505a0"></a>

## packet

**local** · `s-e63473684ee479363c8505a0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2100">Original source, line 2100</a>

Enclosing declaration: [Ballpark::PyReadFullStateFromStream](Thunkers.cpp.md#s-8d2ae0f75c9333814a0e35ca)

```cpp
char packet;
```

```json
{
  "role": "declaration",
  "type": "char"
}
```

<a id="s-7fe543fa9578b7f398ee2f67"></a>

## tmpCnt

**local** · `s-7fe543fa9578b7f398ee2f67`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2111">Original source, line 2111</a>

Enclosing declaration: [Ballpark::PyReadFullStateFromStream](Thunkers.cpp.md#s-8d2ae0f75c9333814a0e35ca)

```cpp
size_t tmpCnt = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-af6eb836ccb6c23d1468e9ac"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-af6eb836ccb6c23d1468e9ac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2139">Original source, line 2139</a>

Enclosing declaration: [Ballpark::PyReadFullStateFromStream](Thunkers.cpp.md#s-8d2ae0f75c9333814a0e35ca)

```cpp
CCP_LOG_CH( s_chPark,"Read %d bytes from stream", byteCount)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"Read %d bytes from stream\"",
    "byteCount"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-c00f9c1af759706090f9dbc8"></a>

## Py\_INCREF

**macro\_use** · `s-c00f9c1af759706090f9dbc8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2141">Original source, line 2141</a>

Enclosing declaration: [Ballpark::PyReadFullStateFromStream](Thunkers.cpp.md#s-8d2ae0f75c9333814a0e35ca)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-22ab85bd9bcbf83bbc061354"></a>

## Py\_None

**macro\_use** · `s-22ab85bd9bcbf83bbc061354`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2141">Original source, line 2141</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-c00f9c1af759706090f9dbc8)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-6a5dee760c02102f7b239ba9"></a>

## Py\_None

**macro\_use** · `s-6a5dee760c02102f7b239ba9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2142">Original source, line 2142</a>

Enclosing declaration: [Ballpark::PyReadFullStateFromStream](Thunkers.cpp.md#s-8d2ae0f75c9333814a0e35ca)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-53e4df35d0589cae170b7562"></a>

## Ballpark::PyWriteFullStateToStream

**method** · `s-53e4df35d0589cae170b7562`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2145">Original source, line 2145</a>

```cpp
PyObject* Ballpark::PyWriteFullStateToStream(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-203414cb94e49cc2ec16a308"></a>

## args

**parameter** · `s-203414cb94e49cc2ec16a308`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2146">Original source, line 2146</a>

Enclosing declaration: [Ballpark::PyWriteFullStateToStream](Thunkers.cpp.md#s-53e4df35d0589cae170b7562)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-5168395978dbeb32e7b2502f"></a>

## s

**local** · `s-5168395978dbeb32e7b2502f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2149">Original source, line 2149</a>

Enclosing declaration: [Ballpark::PyWriteFullStateToStream](Thunkers.cpp.md#s-53e4df35d0589cae170b7562)

```cpp
PyObject* s;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-2292e275c7b67454008e096e"></a>

## srcID

**local** · `s-2292e275c7b67454008e096e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2150">Original source, line 2150</a>

Enclosing declaration: [Ballpark::PyWriteFullStateToStream](Thunkers.cpp.md#s-53e4df35d0589cae170b7562)

```cpp
ID srcID = -1;
```

```json
{
  "initializer": "-1",
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-bce43dbe629151c3cd9b720d"></a>

## sp

**local** · `s-bce43dbe629151c3cd9b720d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2154">Original source, line 2154</a>

Enclosing declaration: [Ballpark::PyWriteFullStateToStream](Thunkers.cpp.md#s-53e4df35d0589cae170b7562)

```cpp
IBlueStreamPtr sp(s);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(s)",
  "parenthesized_spelling": "(s)",
  "role": "declaration",
  "type": "IBlueStreamPtr",
  "value_declaration_evidence": [
    "s-5168395978dbeb32e7b2502f"
  ]
}
```

<a id="s-7a5f8e35bf308bd4a0d2ade8"></a>

## timestamp

**local** · `s-7a5f8e35bf308bd4a0d2ade8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2161">Original source, line 2161</a>

Enclosing declaration: [Ballpark::PyWriteFullStateToStream](Thunkers.cpp.md#s-53e4df35d0589cae170b7562)

```cpp
int32_t timestamp = int32_t( mCurrentTime );
```

```json
{
  "initializer": "int32_t( mCurrentTime )",
  "role": "declaration",
  "type": "int32_t"
}
```

<a id="s-8d83a414a053d73d494536ef"></a>

## packet

**local** · `s-8d83a414a053d73d494536ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2162">Original source, line 2162</a>

Enclosing declaration: [Ballpark::PyWriteFullStateToStream](Thunkers.cpp.md#s-53e4df35d0589cae170b7562)

```cpp
char packet = DESTINY_FULLSTATE;
```

```json
{
  "initializer": "DESTINY_FULLSTATE",
  "role": "declaration",
  "type": "char"
}
```

<a id="s-1f83f9f00d74ca0e3bcb5c0a"></a>

## it

**local** · `s-1f83f9f00d74ca0e3bcb5c0a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2168">Original source, line 2168</a>

Enclosing declaration: [Ballpark::PyWriteFullStateToStream](Thunkers.cpp.md#s-53e4df35d0589cae170b7562)

```cpp
BallIterator it(&mBalls);
```

```json
{
  "initializer": "(&mBalls)",
  "role": "declaration",
  "type": "BallIterator"
}
```

<a id="s-2b80d01931767e3c6abbae8f"></a>

## b

**local** · `s-2b80d01931767e3c6abbae8f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2169">Original source, line 2169</a>

Enclosing declaration: [Ballpark::PyWriteFullStateToStream](Thunkers.cpp.md#s-53e4df35d0589cae170b7562)

```cpp
Ball* b;
```

```json
{
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-16786727d9c04117030e9d4e"></a>

## src

**local** · `s-16786727d9c04117030e9d4e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2170">Original source, line 2170</a>

Enclosing declaration: [Ballpark::PyWriteFullStateToStream](Thunkers.cpp.md#s-53e4df35d0589cae170b7562)

```cpp
Ball *src = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-d756fe744d3a7c04920fca40"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-d756fe744d3a7c04920fca40`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2197">Original source, line 2197</a>

Enclosing declaration: [Ballpark::PyWriteFullStateToStream](Thunkers.cpp.md#s-53e4df35d0589cae170b7562)

```cpp
CCP_LOG_CH( s_chPark,"Wrote %d bytes to stream", byteCount)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"Wrote %d bytes to stream\"",
    "byteCount"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4cf52d98a0945597db05e428"></a>

## Py\_INCREF

**macro\_use** · `s-4cf52d98a0945597db05e428`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2198">Original source, line 2198</a>

Enclosing declaration: [Ballpark::PyWriteFullStateToStream](Thunkers.cpp.md#s-53e4df35d0589cae170b7562)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-ec648c90a06a922e90d081bc"></a>

## Py\_None

**macro\_use** · `s-ec648c90a06a922e90d081bc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2198">Original source, line 2198</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-4cf52d98a0945597db05e428)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-285d5365ee07ed7859f64c54"></a>

## Py\_None

**macro\_use** · `s-285d5365ee07ed7859f64c54`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2199">Original source, line 2199</a>

Enclosing declaration: [Ballpark::PyWriteFullStateToStream](Thunkers.cpp.md#s-53e4df35d0589cae170b7562)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-8db7c85e50b94986190fb93d"></a>

## Ballpark::PyWriteBallsToStream

**method** · `s-8db7c85e50b94986190fb93d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2202">Original source, line 2202</a>

```cpp
PyObject* Ballpark::PyWriteBallsToStream(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-4ee9f991f3aec5b14ee90fdb"></a>

## args

**parameter** · `s-4ee9f991f3aec5b14ee90fdb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2203">Original source, line 2203</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream](Thunkers.cpp.md#s-8db7c85e50b94986190fb93d)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-80ea56f3500636b3d8724f3c"></a>

## TASKLET

**macro\_use** · `s-80ea56f3500636b3d8724f3c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2206">Original source, line 2206</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream](Thunkers.cpp.md#s-8db7c85e50b94986190fb93d)

```cpp
TASKLET(Timer_WriteBallsToStream)
```

```json
{
  "arguments": [
    "Timer_WriteBallsToStream"
  ],
  "resolution": "source_definition"
}
```

<a id="s-3e49222f97e3ae6b1a8e11b9"></a>

## s

**local** · `s-3e49222f97e3ae6b1a8e11b9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2208">Original source, line 2208</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream](Thunkers.cpp.md#s-8db7c85e50b94986190fb93d)

```cpp
PyObject* s;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-598fd05519137ece74dc24db"></a>

## ballList

**local** · `s-598fd05519137ece74dc24db`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2209">Original source, line 2209</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream](Thunkers.cpp.md#s-8db7c85e50b94986190fb93d)

```cpp
PyObject* ballList;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-4773124a04984263ea9a483f"></a>

## sp

**local** · `s-4773124a04984263ea9a483f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2213">Original source, line 2213</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream](Thunkers.cpp.md#s-8db7c85e50b94986190fb93d)

```cpp
IBlueStreamPtr sp(s);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(s)",
  "parenthesized_spelling": "(s)",
  "role": "declaration",
  "type": "IBlueStreamPtr",
  "value_declaration_evidence": [
    "s-3e49222f97e3ae6b1a8e11b9"
  ]
}
```

<a id="s-a15e7c42dd6c84f6f1559517"></a>

## cnt

**local** · `s-a15e7c42dd6c84f6f1559517`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2220">Original source, line 2220</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream](Thunkers.cpp.md#s-8db7c85e50b94986190fb93d)

```cpp
size_t cnt = PyList_Size(ballList);
```

```json
{
  "initializer": "PyList_Size(ballList)",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-3d8bcd59505ebd2b2ebfcc78"></a>

## timestamp

**local** · `s-3d8bcd59505ebd2b2ebfcc78`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2222">Original source, line 2222</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream](Thunkers.cpp.md#s-8db7c85e50b94986190fb93d)

```cpp
int32_t timestamp = int32_t( mCurrentTime );
```

```json
{
  "initializer": "int32_t( mCurrentTime )",
  "role": "declaration",
  "type": "int32_t"
}
```

<a id="s-4b3fa2be8642479d4e110ccb"></a>

## packet

**local** · `s-4b3fa2be8642479d4e110ccb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2223">Original source, line 2223</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream](Thunkers.cpp.md#s-8db7c85e50b94986190fb93d)

```cpp
char packet = DESTINY_BALLS;
```

```json
{
  "initializer": "DESTINY_BALLS",
  "role": "declaration",
  "type": "char"
}
```

<a id="s-9073c093653298a5f5d8c628"></a>

## i

**local** · `s-9073c093653298a5f5d8c628`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2232">Original source, line 2232</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream](Thunkers.cpp.md#s-8db7c85e50b94986190fb93d)

```cpp
size_t i=0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-904b2fcf043f426337545d8e"></a>

## val

**local** · `s-904b2fcf043f426337545d8e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2234">Original source, line 2234</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream](Thunkers.cpp.md#s-8db7c85e50b94986190fb93d)

```cpp
PyObject *val = PyList_GET_ITEM(ballList, i);
```

```json
{
  "initializer": "PyList_GET_ITEM(ballList, i)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-abc2d8fa96a16a7c22c7e225"></a>

## PyList\_GET\_ITEM

**macro\_use** · `s-abc2d8fa96a16a7c22c7e225`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2234">Original source, line 2234</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream::val](Thunkers.cpp.md#s-904b2fcf043f426337545d8e)

```cpp
PyList_GET_ITEM(ballList, i)
```

```json
{
  "arguments": [
    "ballList",
    "i"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-e6694903d232931c3cfd21f6"></a>

## ballID

**local** · `s-e6694903d232931c3cfd21f6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2235">Original source, line 2235</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream](Thunkers.cpp.md#s-8db7c85e50b94986190fb93d)

```cpp
ID ballID = PyLong_AsLongLong(val);
```

```json
{
  "initializer": "PyLong_AsLongLong(val)",
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-bbfa89bf95d31c970f05a2e8"></a>

## ball

**local** · `s-bbfa89bf95d31c970f05a2e8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2242">Original source, line 2242</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream](Thunkers.cpp.md#s-8db7c85e50b94986190fb93d)

```cpp
Ball *ball = mBalls[ballID];
```

```json
{
  "initializer": "mBalls[ballID]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-a51a819e30fcd88b6593382f"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-a51a819e30fcd88b6593382f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2254">Original source, line 2254</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream](Thunkers.cpp.md#s-8db7c85e50b94986190fb93d)

```cpp
CCP_LOG_CH( s_chPark,"Wrote %d bytes to stream", byteCount)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"Wrote %d bytes to stream\"",
    "byteCount"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-c5f3c2462aa411eda3a731eb"></a>

## Py\_INCREF

**macro\_use** · `s-c5f3c2462aa411eda3a731eb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2255">Original source, line 2255</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream](Thunkers.cpp.md#s-8db7c85e50b94986190fb93d)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-51c8f1e281f507a28417dead"></a>

## Py\_None

**macro\_use** · `s-51c8f1e281f507a28417dead`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2255">Original source, line 2255</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-c5f3c2462aa411eda3a731eb)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-0785be50e2e11a0520052b10"></a>

## Py\_None

**macro\_use** · `s-0785be50e2e11a0520052b10`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2256">Original source, line 2256</a>

Enclosing declaration: [Ballpark::PyWriteBallsToStream](Thunkers.cpp.md#s-8db7c85e50b94986190fb93d)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-03f43d28858313652350291b"></a>

## Ballpark::PyGetBallBox

**method** · `s-03f43d28858313652350291b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2260">Original source, line 2260</a>

```cpp
PyObject* Ballpark::PyGetBallBox(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-cd0548abf8d74b4133528c43"></a>

## args

**parameter** · `s-cd0548abf8d74b4133528c43`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2261">Original source, line 2261</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-9bf5b5449a7215c9a1f25abf"></a>

## srcID

**local** · `s-9bf5b5449a7215c9a1f25abf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2264">Original source, line 2264</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
ID srcID;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-d8339484451f6bd0bcf1350d"></a>

## ball

**local** · `s-d8339484451f6bd0bcf1350d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2271">Original source, line 2271</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
Ball *ball = mBalls[srcID];
```

```json
{
  "initializer": "mBalls[srcID]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-b725762c5ad5b911c8575d05"></a>

## Py\_INCREF

**macro\_use** · `s-b725762c5ad5b911c8575d05`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2275">Original source, line 2275</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-1298711d4ec081b3a321d68d"></a>

## Py\_None

**macro\_use** · `s-1298711d4ec081b3a321d68d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2275">Original source, line 2275</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-b725762c5ad5b911c8575d05)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-4dfaea6eb0a720c1a8237971"></a>

## Py\_None

**macro\_use** · `s-4dfaea6eb0a720c1a8237971`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2276">Original source, line 2276</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-b1a5491682e445408f92386b"></a>

## box

**local** · `s-b1a5491682e445408f92386b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2280">Original source, line 2280</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
Box *box  = ball->mMyBox;
```

```json
{
  "initializer": "ball->mMyBox",
  "role": "declaration",
  "type": "Box"
}
```

```text
// Find the box of that ball
```

<a id="s-87f901b8f3cfdad39b6055c8"></a>

## Py\_INCREF

**macro\_use** · `s-87f901b8f3cfdad39b6055c8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2284">Original source, line 2284</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-4f685d698c1bf65a6a039c1c"></a>

## Py\_None

**macro\_use** · `s-4f685d698c1bf65a6a039c1c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2284">Original source, line 2284</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-87f901b8f3cfdad39b6055c8)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-a6542ee36438da575c166ab3"></a>

## Py\_None

**macro\_use** · `s-a6542ee36438da575c166ab3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2285">Original source, line 2285</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-0df14f44103a859211c4f1c0"></a>

## ret

**local** · `s-0df14f44103a859211c4f1c0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2288">Original source, line 2288</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
PyObject *ret = PyTuple_New(2);
```

```json
{
  "initializer": "PyTuple_New(2)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-3ffe3f601108a60c72088c2b"></a>

## pos

**local** · `s-3ffe3f601108a60c72088c2b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2289">Original source, line 2289</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
PyObject *pos = PyTuple_New(3);
```

```json
{
  "initializer": "PyTuple_New(3)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-0c35bcfd6e1dd529d2878761"></a>

## p

**local** · `s-0c35bcfd6e1dd529d2878761`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2290">Original source, line 2290</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
Vector3d p = box->lo + (box->hi - box->lo)*0.5;
```

```json
{
  "initializer": "box->lo + (box->hi - box->lo)*0.5",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-b8bc356a400cd2f7b3d65756"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-b8bc356a400cd2f7b3d65756`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2292">Original source, line 2292</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
PyTuple_SET_ITEM(pos, 0, PyFloat_FromDouble( p.x ))
```

```json
{
  "arguments": [
    "pos",
    "0",
    "PyFloat_FromDouble( p.x )"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-3c95495dbe2131b65462ae1f"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-3c95495dbe2131b65462ae1f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2293">Original source, line 2293</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
PyTuple_SET_ITEM(pos, 1, PyFloat_FromDouble( p.y ))
```

```json
{
  "arguments": [
    "pos",
    "1",
    "PyFloat_FromDouble( p.y )"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-ee65d7e2f302bf74713c58c9"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-ee65d7e2f302bf74713c58c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2294">Original source, line 2294</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
PyTuple_SET_ITEM(pos, 2, PyFloat_FromDouble( p.z ))
```

```json
{
  "arguments": [
    "pos",
    "2",
    "PyFloat_FromDouble( p.z )"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-abc3927dd475e6743e612c34"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-abc3927dd475e6743e612c34`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2296">Original source, line 2296</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
PyTuple_SET_ITEM(ret, 0, PyFloat_FromDouble( box->hi.x - box->lo.x))
```

```json
{
  "arguments": [
    "ret",
    "0",
    "PyFloat_FromDouble( box->hi.x - box->lo.x)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-08be023df7419ca7b4474741"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-08be023df7419ca7b4474741`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2297">Original source, line 2297</a>

Enclosing declaration: [Ballpark::PyGetBallBox](Thunkers.cpp.md#s-03f43d28858313652350291b)

```cpp
PyTuple_SET_ITEM(ret, 1, pos)
```

```json
{
  "arguments": [
    "ret",
    "1",
    "pos"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-23f2f5af983d6834eff43f79"></a>

## Ballpark::PyGetStaticCollidableBox

**method** · `s-23f2f5af983d6834eff43f79`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2302">Original source, line 2302</a>

```cpp
PyObject* Ballpark::PyGetStaticCollidableBox(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-5f6a8d735fb00c5bd4381d9c"></a>

## args

**parameter** · `s-5f6a8d735fb00c5bd4381d9c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2303">Original source, line 2303</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-65b2baa74328078893252930"></a>

## srcID

**local** · `s-65b2baa74328078893252930`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2306">Original source, line 2306</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
ID srcID;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-2e2dd8ddf565de52dc2be6b7"></a>

## collidable

**local** · `s-2e2dd8ddf565de52dc2be6b7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2313">Original source, line 2313</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
StaticCollidable *collidable;
```

```json
{
  "role": "declaration",
  "type": "StaticCollidable"
}
```

<a id="s-e30411ddb40607a8dc1c0d57"></a>

## it

**local** · `s-e30411ddb40607a8dc1c0d57`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2314">Original source, line 2314</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
auto it = mStaticCollidables.find(srcID);
```

```json
{
  "initializer": "mStaticCollidables.find(srcID)",
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-bfc4647b699aeb2aab78dd66"></a>

## Py\_INCREF

**macro\_use** · `s-bfc4647b699aeb2aab78dd66`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2321">Original source, line 2321</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-2b5fa2e6f8a5ca68a115658c"></a>

## Py\_None

**macro\_use** · `s-2b5fa2e6f8a5ca68a115658c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2321">Original source, line 2321</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-bfc4647b699aeb2aab78dd66)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-0b761020033cf4e8c4471ee4"></a>

## Py\_None

**macro\_use** · `s-0b761020033cf4e8c4471ee4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2322">Original source, line 2322</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-2624112c20ef4bcfc0b43543"></a>

## box

**local** · `s-2624112c20ef4bcfc0b43543`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2326">Original source, line 2326</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
Box *box  = collidable->mMyBox;
```

```json
{
  "initializer": "collidable->mMyBox",
  "role": "declaration",
  "type": "Box"
}
```

```text
// Find the box of that ball
```

<a id="s-4a1e7a930ab944f492cfe128"></a>

## Py\_INCREF

**macro\_use** · `s-4a1e7a930ab944f492cfe128`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2330">Original source, line 2330</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-3649e35d1ca6dabb40959145"></a>

## Py\_None

**macro\_use** · `s-3649e35d1ca6dabb40959145`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2330">Original source, line 2330</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-4a1e7a930ab944f492cfe128)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-3868324306c079fdeee9be26"></a>

## Py\_None

**macro\_use** · `s-3868324306c079fdeee9be26`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2331">Original source, line 2331</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-fd384bf9ac88745ce01b5060"></a>

## ret

**local** · `s-fd384bf9ac88745ce01b5060`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2334">Original source, line 2334</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
PyObject *ret = PyTuple_New(2);
```

```json
{
  "initializer": "PyTuple_New(2)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-eef6269b34741ea2b971da2d"></a>

## pos

**local** · `s-eef6269b34741ea2b971da2d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2335">Original source, line 2335</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
PyObject *pos = PyTuple_New(3);
```

```json
{
  "initializer": "PyTuple_New(3)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-cbf7d40578b7f08878dfe612"></a>

## p

**local** · `s-cbf7d40578b7f08878dfe612`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2336">Original source, line 2336</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
Vector3d p = box->lo + (box->hi - box->lo)*0.5;
```

```json
{
  "initializer": "box->lo + (box->hi - box->lo)*0.5",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-03bbfc428acfdd4c9fd929ad"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-03bbfc428acfdd4c9fd929ad`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2338">Original source, line 2338</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
PyTuple_SET_ITEM(pos, 0, PyFloat_FromDouble( p.x ))
```

```json
{
  "arguments": [
    "pos",
    "0",
    "PyFloat_FromDouble( p.x )"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-572517a9e966caaefcdd0411"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-572517a9e966caaefcdd0411`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2339">Original source, line 2339</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
PyTuple_SET_ITEM(pos, 1, PyFloat_FromDouble( p.y ))
```

```json
{
  "arguments": [
    "pos",
    "1",
    "PyFloat_FromDouble( p.y )"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-d0ebd60c4dd70d765e3304f0"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-d0ebd60c4dd70d765e3304f0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2340">Original source, line 2340</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
PyTuple_SET_ITEM(pos, 2, PyFloat_FromDouble( p.z ))
```

```json
{
  "arguments": [
    "pos",
    "2",
    "PyFloat_FromDouble( p.z )"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-68d72cb550961d0e99bc913c"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-68d72cb550961d0e99bc913c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2342">Original source, line 2342</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
PyTuple_SET_ITEM(ret, 0, PyFloat_FromDouble( box->hi.x - box->lo.x))
```

```json
{
  "arguments": [
    "ret",
    "0",
    "PyFloat_FromDouble( box->hi.x - box->lo.x)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-ea3e4e98dbfe3bd5feda1957"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-ea3e4e98dbfe3bd5feda1957`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2343">Original source, line 2343</a>

Enclosing declaration: [Ballpark::PyGetStaticCollidableBox](Thunkers.cpp.md#s-23f2f5af983d6834eff43f79)

```cpp
PyTuple_SET_ITEM(ret, 1, pos)
```

```json
{
  "arguments": [
    "ret",
    "1",
    "pos"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-3aae0f6b4d78be1c47305504"></a>

## Ballpark::PyGetBoxCenter

**method** · `s-3aae0f6b4d78be1c47305504`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2348">Original source, line 2348</a>

```cpp
PyObject* Ballpark::PyGetBoxCenter(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-27b7c57b8fe8cb8502b4a0d3"></a>

## args

**parameter** · `s-27b7c57b8fe8cb8502b4a0d3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2349">Original source, line 2349</a>

Enclosing declaration: [Ballpark::PyGetBoxCenter](Thunkers.cpp.md#s-3aae0f6b4d78be1c47305504)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-c3335b0a4b173b469eddb575"></a>

## pos

**local** · `s-c3335b0a4b173b469eddb575`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2352">Original source, line 2352</a>

Enclosing declaration: [Ballpark::PyGetBoxCenter](Thunkers.cpp.md#s-3aae0f6b4d78be1c47305504)

```cpp
Vector3d pos;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-7795a15e503e34d383d8c182"></a>

## level

**local** · `s-7795a15e503e34d383d8c182`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2353">Original source, line 2353</a>

Enclosing declaration: [Ballpark::PyGetBoxCenter](Thunkers.cpp.md#s-3aae0f6b4d78be1c47305504)

```cpp
int level;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-a2b06ee07a0a8a2affa38ff3"></a>

## ret

**local** · `s-a2b06ee07a0a8a2affa38ff3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2371">Original source, line 2371</a>

Enclosing declaration: [Ballpark::PyGetBoxCenter](Thunkers.cpp.md#s-3aae0f6b4d78be1c47305504)

```cpp
PyObject *ret = PyTuple_New(3);
```

```json
{
  "initializer": "PyTuple_New(3)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-b6859512b03865e51ee931ee"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-b6859512b03865e51ee931ee`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2372">Original source, line 2372</a>

Enclosing declaration: [Ballpark::PyGetBoxCenter](Thunkers.cpp.md#s-3aae0f6b4d78be1c47305504)

```cpp
PyTuple_SET_ITEM(ret, 0, PyFloat_FromDouble( pos.x ))
```

```json
{
  "arguments": [
    "ret",
    "0",
    "PyFloat_FromDouble( pos.x )"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-83aed25024aada48a3a42481"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-83aed25024aada48a3a42481`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2373">Original source, line 2373</a>

Enclosing declaration: [Ballpark::PyGetBoxCenter](Thunkers.cpp.md#s-3aae0f6b4d78be1c47305504)

```cpp
PyTuple_SET_ITEM(ret, 1, PyFloat_FromDouble( pos.y ))
```

```json
{
  "arguments": [
    "ret",
    "1",
    "PyFloat_FromDouble( pos.y )"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-927c6dc9511bd23b6f4c4a31"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-927c6dc9511bd23b6f4c4a31`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2374">Original source, line 2374</a>

Enclosing declaration: [Ballpark::PyGetBoxCenter](Thunkers.cpp.md#s-3aae0f6b4d78be1c47305504)

```cpp
PyTuple_SET_ITEM(ret, 2, PyFloat_FromDouble( pos.z ))
```

```json
{
  "arguments": [
    "ret",
    "2",
    "PyFloat_FromDouble( pos.z )"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-5b3a855e41359318a552f559"></a>

## Ballpark::PyScanCone

**method** · `s-5b3a855e41359318a552f559`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2379">Original source, line 2379</a>

```cpp
PyObject* Ballpark::PyScanCone(
	 PyObject* args
	 )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-7a6146d2d4afb6276e13d81d"></a>

## args

**parameter** · `s-7a6146d2d4afb6276e13d81d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2380">Original source, line 2380</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-8379c2db0421847b625c6a64"></a>

## angle

**local** · `s-8379c2db0421847b625c6a64`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2383">Original source, line 2383</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
double angle;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-fb9ef9e427a0959e6340a938"></a>

## range

**local** · `s-fb9ef9e427a0959e6340a938`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2384">Original source, line 2384</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
double range;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-f8718a4d19aa8b7f2f21fa50"></a>

## dir

**local** · `s-f8718a4d19aa8b7f2f21fa50`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2385">Original source, line 2385</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
Vector3d dir;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-fcaaf09b6b76739effd168dc"></a>

## srcID

**local** · `s-fcaaf09b6b76739effd168dc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2386">Original source, line 2386</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
ID srcID;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-9772aff162d3062ec41b15d7"></a>

## srcBall

**local** · `s-9772aff162d3062ec41b15d7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2398">Original source, line 2398</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
Ball *srcBall = mBalls[srcID];
```

```json
{
  "initializer": "mBalls[srcID]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-563948c81ba95f4b45c2d0cd"></a>

## Py\_INCREF

**macro\_use** · `s-563948c81ba95f4b45c2d0cd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2403">Original source, line 2403</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-317491b7f7f1c423eb70fae8"></a>

## Py\_None

**macro\_use** · `s-317491b7f7f1c423eb70fae8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2403">Original source, line 2403</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-563948c81ba95f4b45c2d0cd)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-a3cb9845d5452ca72cbe55b6"></a>

## Py\_None

**macro\_use** · `s-a3cb9845d5452ca72cbe55b6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2404">Original source, line 2404</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-82668f6c44ecdfefc313ec32"></a>

## Py\_INCREF

**macro\_use** · `s-82668f6c44ecdfefc313ec32`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2411">Original source, line 2411</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-74aa25aa9e97540321a5187e"></a>

## Py\_None

**macro\_use** · `s-74aa25aa9e97540321a5187e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2411">Original source, line 2411</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-82668f6c44ecdfefc313ec32)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-5fe262701e4bf33b66134331"></a>

## Py\_None

**macro\_use** · `s-5fe262701e4bf33b66134331`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2412">Original source, line 2412</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-4effb3004b0dc21a5b3d95cd"></a>

## addList

**local** · `s-4effb3004b0dc21a5b3d95cd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2416">Original source, line 2416</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
PyObject *addList = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Create a list to hold the return values
```

<a id="s-43b789296435594043d673a6"></a>

## it

**local** · `s-43b789296435594043d673a6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2419">Original source, line 2419</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
BallIterator it(&mBalls);
```

```json
{
  "initializer": "(&mBalls)",
  "role": "declaration",
  "type": "BallIterator"
}
```

```text
// Cycle over all balls
```

<a id="s-8b9b994ba84c28081d997065"></a>

## ball

**local** · `s-8b9b994ba84c28081d997065`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2420">Original source, line 2420</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
Ball *ball;
```

```json
{
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-6a6f6491d826849fd223c30a"></a>

## d0

**local** · `s-6a6f6491d826849fd223c30a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2421">Original source, line 2421</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
Vector3d d0;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-934f374e2fc840484707c254"></a>

## dird0

**local** · `s-934f374e2fc840484707c254`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2422">Original source, line 2422</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
double dird0;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-b516f7b2350b8505edab4e39"></a>

## d0d0

**local** · `s-b516f7b2350b8505edab4e39`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2423">Original source, line 2423</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
double d0d0;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-78122f04724cdedaa08672a1"></a>

## r2

**local** · `s-78122f04724cdedaa08672a1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2424">Original source, line 2424</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
double r2 = range*range;
```

```json
{
  "initializer": "range*range",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-ae5aa8363f33424f45ae6e6b"></a>

## c2

**local** · `s-ae5aa8363f33424f45ae6e6b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2428">Original source, line 2428</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
double c2 = cos(angle)*cos(angle);
```

```json
{
  "initializer": "cos(angle)*cos(angle)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-6b8000e50358ba852aed1bed"></a>

## sphere

**local** · `s-6b8000e50358ba852aed1bed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2429">Original source, line 2429</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
bool sphere = false;
```

```json
{
  "initializer": "false",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-9c914d8dbe4636967465ce9c"></a>

## aKey

**local** · `s-9c914d8dbe4636967465ce9c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2450">Original source, line 2450</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
PyObject *aKey = PyLong_FromLongLong(ball->mId);
```

```json
{
  "initializer": "PyLong_FromLongLong(ball->mId)",
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Add ball to list
```

<a id="s-452984d3071ba139d002a90c"></a>

## Py\_DECREF

**macro\_use** · `s-452984d3071ba139d002a90c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2452">Original source, line 2452</a>

Enclosing declaration: [Ballpark::PyScanCone](Thunkers.cpp.md#s-5b3a855e41359318a552f559)

```cpp
Py_DECREF(aKey)
```

```json
{
  "arguments": [
    "aKey"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-d8afbd12ec3c691c6040b6a4"></a>

## Ballpark::ReadFullStateFromStream

**method** · `s-d8afbd12ec3c691c6040b6a4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2463">Original source, line 2463</a>

```cpp
bool Ballpark::ReadFullStateFromStream(IBlueStreamPtr s, int partial)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "s",
      "spelling": "IBlueStreamPtr s",
      "type": "IBlueStreamPtr"
    },
    {
      "default": "",
      "name": "partial",
      "spelling": "int partial",
      "type": "int"
    }
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-2b5da2f5588edb23b776a54e"></a>

## s

**parameter** · `s-2b5da2f5588edb23b776a54e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2463">Original source, line 2463</a>

Enclosing declaration: [Ballpark::ReadFullStateFromStream](Thunkers.cpp.md#s-d8afbd12ec3c691c6040b6a4)

```cpp
IBlueStreamPtr s
```

```json
{
  "type": "IBlueStreamPtr"
}
```

<a id="s-ceb2f619a54d793196869baa"></a>

## partial

**parameter** · `s-ceb2f619a54d793196869baa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2463">Original source, line 2463</a>

Enclosing declaration: [Ballpark::ReadFullStateFromStream](Thunkers.cpp.md#s-d8afbd12ec3c691c6040b6a4)

```cpp
int partial
```

```json
{
  "type": "int"
}
```

<a id="s-cbac2fb532db5050ef71187e"></a>

## timestamp

**local** · `s-cbac2fb532db5050ef71187e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2465">Original source, line 2465</a>

Enclosing declaration: [Ballpark::ReadFullStateFromStream](Thunkers.cpp.md#s-d8afbd12ec3c691c6040b6a4)

```cpp
int32_t timestamp;
```

```json
{
  "role": "declaration",
  "type": "int32_t"
}
```

<a id="s-026afa78ebd81eff1ecc0197"></a>

## ball

**local** · `s-026afa78ebd81eff1ecc0197`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2470">Original source, line 2470</a>

Enclosing declaration: [Ballpark::ReadFullStateFromStream](Thunkers.cpp.md#s-d8afbd12ec3c691c6040b6a4)

```cpp
Ball *ball;
```

```json
{
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-2062d02aca5d83fce6e13cba"></a>

## l

**local** · `s-2062d02aca5d83fce6e13cba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2471">Original source, line 2471</a>

Enclosing declaration: [Ballpark::ReadFullStateFromStream](Thunkers.cpp.md#s-d8afbd12ec3c691c6040b6a4)

```cpp
VectorOfBalls l;
```

```json
{
  "role": "declaration",
  "type": "VectorOfBalls"
}
```

<a id="s-e27e522e1307639cdab531b0"></a>

## addition

**local** · `s-e27e522e1307639cdab531b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2477">Original source, line 2477</a>

Enclosing declaration: [Ballpark::ReadFullStateFromStream](Thunkers.cpp.md#s-d8afbd12ec3c691c6040b6a4)

```cpp
VectorOfBalls::iterator addition;
```

```json
{
  "role": "declaration",
  "type": "VectorOfBalls::iterator"
}
```

<a id="s-a3af8ebf65b2543cfd57109f"></a>

## b

**local** · `s-a3af8ebf65b2543cfd57109f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2478">Original source, line 2478</a>

Enclosing declaration: [Ballpark::ReadFullStateFromStream](Thunkers.cpp.md#s-d8afbd12ec3c691c6040b6a4)

```cpp
Ball* b;
```

```json
{
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-9f28952bdb9d994d2c379a2c"></a>

## dest

**local** · `s-9f28952bdb9d994d2c379a2c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2489">Original source, line 2489</a>

Enclosing declaration: [Ballpark::ReadFullStateFromStream](Thunkers.cpp.md#s-d8afbd12ec3c691c6040b6a4)

```cpp
Ball *dest = mBalls[ID(b->mFollowId)];
```

```json
{
  "initializer": "mBalls[ID(b->mFollowId)]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-4a98e796175d10f96861fceb"></a>

## ID

**macro\_use** · `s-4a98e796175d10f96861fceb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2489">Original source, line 2489</a>

Enclosing declaration: [Ballpark::ReadFullStateFromStream::dest](Thunkers.cpp.md#s-9f28952bdb9d994d2c379a2c)

```cpp
ID(b->mFollowId)
```

```json
{
  "arguments": [
    "b->mFollowId"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-5f2e83d9ed675caffe9e54cb"></a>

## CCP\_ASSERT

**macro\_use** · `s-5f2e83d9ed675caffe9e54cb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2490">Original source, line 2490</a>

Enclosing declaration: [Ballpark::ReadFullStateFromStream](Thunkers.cpp.md#s-d8afbd12ec3c691c6040b6a4)

```cpp
CCP_ASSERT(dest)
```

```json
{
  "arguments": [
    "dest"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-ba9243d66d8c2ea31ab6ca8a"></a>

## CCP\_LOGERR\_CH

**macro\_use** · `s-ba9243d66d8c2ea31ab6ca8a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2492">Original source, line 2492</a>

Enclosing declaration: [Ballpark::ReadFullStateFromStream](Thunkers.cpp.md#s-d8afbd12ec3c691c6040b6a4)

```cpp
CCP_LOGERR_CH( s_chPark, "ball %I64d to follow not found for ball %I64d", b->mFollowId, b->mId)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"ball %I64d to follow not found for ball %I64d\"",
    "b->mFollowId",
    "b->mId"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-54628050eef9c1eb667f42c9"></a>

## Ballpark::PopulateAddDelForBubble

**method** · `s-54628050eef9c1eb667f42c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2509">Original source, line 2509</a>

```cpp
void Ballpark::PopulateAddDelForBubble(PyObject *bubble, PyObject *bubbleAddList, PyObject *bubbleDelList)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "bubble",
      "spelling": "PyObject *bubble",
      "type": "PyObject *"
    },
    {
      "default": "",
      "name": "bubbleAddList",
      "spelling": "PyObject *bubbleAddList",
      "type": "PyObject *"
    },
    {
      "default": "",
      "name": "bubbleDelList",
      "spelling": "PyObject *bubbleDelList",
      "type": "PyObject *"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-0660a3bafc42412d4c8df34a"></a>

## bubble

**parameter** · `s-0660a3bafc42412d4c8df34a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2509">Original source, line 2509</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
PyObject *bubble
```

```json
{
  "type": "PyObject"
}
```

<a id="s-a2330f9d5f275d86bd600d63"></a>

## bubbleAddList

**parameter** · `s-a2330f9d5f275d86bd600d63`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2509">Original source, line 2509</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
PyObject *bubbleAddList
```

```json
{
  "type": "PyObject"
}
```

<a id="s-88ed2e97fec744f71ff2ba41"></a>

## bubbleDelList

**parameter** · `s-88ed2e97fec744f71ff2ba41`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2509">Original source, line 2509</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
PyObject *bubbleDelList
```

```json
{
  "type": "PyObject"
}
```

<a id="s-a4ac36ecd22bbb804bcdc42e"></a>

## key

**local** · `s-a4ac36ecd22bbb804bcdc42e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2511">Original source, line 2511</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
PyObject *key, *value;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-f56fbb9c0480e7a6e99445a1"></a>

## value

**local** · `s-f56fbb9c0480e7a6e99445a1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2511">Original source, line 2511</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
PyObject *key, *value;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-442d77635c9bded98ecf16f5"></a>

## pos

**local** · `s-442d77635c9bded98ecf16f5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2512">Original source, line 2512</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
Py_ssize_t pos = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "Py_ssize_t"
}
```

<a id="s-2d9dee10d0123033fda1c020"></a>

## ballID

**local** · `s-2d9dee10d0123033fda1c020`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2516">Original source, line 2516</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
ID ballID = PyLong_AsLongLong(key);
```

```json
{
  "initializer": "PyLong_AsLongLong(key)",
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-f9dd561ffa1fdf43d5698321"></a>

## e

**local** · `s-f9dd561ffa1fdf43d5698321`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2520">Original source, line 2520</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
PyObject *e, *v, *t;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Something wrong with key
```

<a id="s-084e9bc8e53be55bf1b6dfe9"></a>

## v

**local** · `s-084e9bc8e53be55bf1b6dfe9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2520">Original source, line 2520</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
PyObject *e, *v, *t;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Something wrong with key
```

<a id="s-96b1c640e9a07c843f5bc386"></a>

## t

**local** · `s-96b1c640e9a07c843f5bc386`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2520">Original source, line 2520</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
PyObject *e, *v, *t;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Something wrong with key
```

<a id="s-8486339ee39bb046898b11bf"></a>

## repr

**local** · `s-8486339ee39bb046898b11bf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2522">Original source, line 2522</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
PyObject *repr = PyObject_Repr(key);
```

```json
{
  "initializer": "PyObject_Repr(key)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-7a609e778428ea90750c7cee"></a>

## CCP\_LOGERR\_CH

**macro\_use** · `s-7a609e778428ea90750c7cee`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2523">Original source, line 2523</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
CCP_LOGERR_CH( s_chPark,"%s, %d: Key is not __int64: type=%s value=%s", __FILE__, __LINE__, key->ob_type->tp_name, repr? PyUnicode_AsUTF8(repr):"<bork>")
```

```json
{
  "arguments": [
    "s_chPark",
    "\"%s, %d: Key is not __int64: type=%s value=%s\"",
    "__FILE__",
    "__LINE__",
    "key->ob_type->tp_name",
    "repr? PyUnicode_AsUTF8(repr):\"<bork>\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-87676b1ca78d0ca2b7c99cd5"></a>

## Py\_XDECREF

**macro\_use** · `s-87676b1ca78d0ca2b7c99cd5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2524">Original source, line 2524</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
Py_XDECREF(repr)
```

```json
{
  "arguments": [
    "repr"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-11f9b03729325206933fdf0a"></a>

## action

**local** · `s-11f9b03729325206933fdf0a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2529">Original source, line 2529</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
long action = PyLong_AS_LONG(value);
```

```json
{
  "initializer": "PyLong_AS_LONG(value)",
  "role": "declaration",
  "type": "long"
}
```

<a id="s-ea69fd5886df7c9967003486"></a>

## PyLong\_AS\_LONG

**macro\_use** · `s-ea69fd5886df7c9967003486`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2529">Original source, line 2529</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble::action](Thunkers.cpp.md#s-11f9b03729325206933fdf0a)

```cpp
PyLong_AS_LONG(value)
```

```json
{
  "arguments": [
    "value"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-05dee9a35358a86f12d21cb2"></a>

## ball

**local** · `s-05dee9a35358a86f12d21cb2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2534">Original source, line 2534</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
Ball *ball = mBalls[ballID];
```

```json
{
  "initializer": "mBalls[ballID]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-4ac2c2857d362945a190a32d"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-4ac2c2857d362945a190a32d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2540">Original source, line 2540</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
CCP_LOGWARN_CH( s_chPark, "[%d] Skipping myself in same", mCurrentTime)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"[%d] Skipping myself in same\"",
    "mCurrentTime"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-d791e04787c278f1ec9a59ea"></a>

## aKey

**local** · `s-d791e04787c278f1ec9a59ea`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2553">Original source, line 2553</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
PyObject *aKey = PyLong_FromLongLong(ballID);
```

```json
{
  "initializer": "PyLong_FromLongLong(ballID)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-a4df897ebd424648bd6a1cba"></a>

## Py\_DECREF

**macro\_use** · `s-a4df897ebd424648bd6a1cba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2555">Original source, line 2555</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
Py_DECREF(aKey)
```

```json
{
  "arguments": [
    "aKey"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-71252fc12a7f82a91f42b737"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-71252fc12a7f82a91f42b737`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2557">Original source, line 2557</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
CCP_LOGWARN_CH( s_chPark, "[%d] Adding myself to same", mCurrentTime)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"[%d] Adding myself to same\"",
    "mCurrentTime"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a6657761a3ad9ea193ca2533"></a>

## aKey

**local** · `s-a6657761a3ad9ea193ca2533`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2561">Original source, line 2561</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
PyObject *aKey = PyLong_FromLongLong(ballID);
```

```json
{
  "initializer": "PyLong_FromLongLong(ballID)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-c22e39d6d029a2f5557ec7a7"></a>

## Py\_DECREF

**macro\_use** · `s-c22e39d6d029a2f5557ec7a7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2563">Original source, line 2563</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
Py_DECREF(aKey)
```

```json
{
  "arguments": [
    "aKey"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-176cbb942afb3d5203eb31f4"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-176cbb942afb3d5203eb31f4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2565">Original source, line 2565</a>

Enclosing declaration: [Ballpark::PopulateAddDelForBubble](Thunkers.cpp.md#s-54628050eef9c1eb667f42c9)

```cpp
CCP_LOGWARN_CH( s_chPark, "[%d] Deleting myself from same", mCurrentTime)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"[%d] Deleting myself from same\"",
    "mCurrentTime"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-36303d02e8c98ad43d198597"></a>

## Ballpark::PyAdditionsAndDeletions

**method** · `s-36303d02e8c98ad43d198597`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2570">Original source, line 2570</a>

```cpp
PyObject* Ballpark::PyAdditionsAndDeletions(PyObject* args)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-6b7edd53082905dcc0bb1175"></a>

## args

**parameter** · `s-6b7edd53082905dcc0bb1175`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2570">Original source, line 2570</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-7af113b5969a034ff8ef200a"></a>

## TASKLET

**macro\_use** · `s-7af113b5969a034ff8ef200a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2588">Original source, line 2588</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
TASKLET(Timer_AdditionsAndDeletions)
```

```json
{
  "arguments": [
    "Timer_AdditionsAndDeletions"
  ],
  "resolution": "source_definition"
}
```

<a id="s-1263eb8cbf06768f377b536d"></a>

## additionsPerPlayer

**local** · `s-1263eb8cbf06768f377b536d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2589">Original source, line 2589</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *additionsPerPlayer = NULL, *deletionsPerPlayer = NULL;
```

```json
{
  "initializer": "NULL",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-4430edae63d127ca4039514a"></a>

## deletionsPerPlayer

**local** · `s-4430edae63d127ca4039514a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2589">Original source, line 2589</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *additionsPerPlayer = NULL, *deletionsPerPlayer = NULL;
```

```json
{
  "initializer": "NULL",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-34e9b527adadabedb2bfec65"></a>

## additionsPerBubble

**local** · `s-34e9b527adadabedb2bfec65`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2590">Original source, line 2590</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *additionsPerBubble = NULL, *deletionsPerBubble = NULL;
```

```json
{
  "initializer": "NULL",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-890ac559eea27768466ec82d"></a>

## deletionsPerBubble

**local** · `s-890ac559eea27768466ec82d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2590">Original source, line 2590</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *additionsPerBubble = NULL, *deletionsPerBubble = NULL;
```

```json
{
  "initializer": "NULL",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-9e31a4e33d79c29c090f125f"></a>

## userShips

**local** · `s-9e31a4e33d79c29c090f125f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2591">Original source, line 2591</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *userShips = NULL;
```

```json
{
  "initializer": "NULL",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-d8e9a1b81b548cb8cf0b45ed"></a>

## key1

**local** · `s-d8e9a1b81b548cb8cf0b45ed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2623">Original source, line 2623</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *key1, *bubble;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// For each bubble, pre-build a list of added/deleted balls, as observed by a user
```

```text
// who was in that bubble last frame and is still there this frame.
```

```text
// (For heavily loaded ballparks (eg a fleet battle), this will probably be most of them)
```

```text
// Then, when iterating over the users, for any user who hasn't changed bubbles,
```

```text
// we can simply give them the bubble-id as an index into these add/delete lists.
```

```text
// For users who have changed bubble since the last tick, we'll need to do a per-user
```

```text
// operation, accounting for the difference between their old and new bubbles
```

<a id="s-6810d3c1664695bc3f7347a4"></a>

## bubble

**local** · `s-6810d3c1664695bc3f7347a4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2623">Original source, line 2623</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *key1, *bubble;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// For each bubble, pre-build a list of added/deleted balls, as observed by a user
```

```text
// who was in that bubble last frame and is still there this frame.
```

```text
// (For heavily loaded ballparks (eg a fleet battle), this will probably be most of them)
```

```text
// Then, when iterating over the users, for any user who hasn't changed bubbles,
```

```text
// we can simply give them the bubble-id as an index into these add/delete lists.
```

```text
// For users who have changed bubble since the last tick, we'll need to do a per-user
```

```text
// operation, accounting for the difference between their old and new bubbles
```

<a id="s-7ebc3d0a8feb1ee0f60d0d1c"></a>

## pos1

**local** · `s-7ebc3d0a8feb1ee0f60d0d1c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2624">Original source, line 2624</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_ssize_t pos1 = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "Py_ssize_t"
}
```

<a id="s-e5a656761772664f048f4607"></a>

## bubbleAddList

**local** · `s-e5a656761772664f048f4607`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2636">Original source, line 2636</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *bubbleAddList = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-59524c55eb8928a37f55c649"></a>

## Py\_DECREF

**macro\_use** · `s-59524c55eb8928a37f55c649`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2638">Original source, line 2638</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_DECREF(bubbleAddList)
```

```json
{
  "arguments": [
    "bubbleAddList"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-cb56eeb8193ab30287f2a114"></a>

## bubbleDelList

**local** · `s-cb56eeb8193ab30287f2a114`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2640">Original source, line 2640</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *bubbleDelList = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-41f56f261da451d79cce9bba"></a>

## Py\_DECREF

**macro\_use** · `s-41f56f261da451d79cce9bba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2642">Original source, line 2642</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_DECREF(bubbleDelList)
```

```json
{
  "arguments": [
    "bubbleDelList"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-91ea7388df44bf92bb7245b0"></a>

## i

**local** · `s-91ea7388df44bf92bb7245b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2648">Original source, line 2648</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
size_t i;
```

```json
{
  "role": "declaration",
  "type": "size_t"
}
```

```text
// We now have a pre-calculated set of added/deleted balls for each bubble containing one or more user ships
```

<a id="s-ccd86bfc6add089959ae2745"></a>

## bounds

**local** · `s-ccd86bfc6add089959ae2745`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2649">Original source, line 2649</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
size_t bounds = PyList_Size(userShips);
```

```json
{
  "initializer": "PyList_Size(userShips)",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-0c4594f9fda44fc742e4e712"></a>

## shipBubbleTransitions

**local** · `s-0c4594f9fda44fc742e4e712`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2650">Original source, line 2650</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *shipBubbleTransitions = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-662593daa0e83a401701ff40"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-662593daa0e83a401701ff40`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2653">Original source, line 2653</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
CCP_LOGWARN_CH( s_chPark, "[%d] Failed to create new list for bubble transitions", mCurrentTime )
```

```json
{
  "arguments": [
    "s_chPark",
    "\"[%d] Failed to create new list for bubble transitions\"",
    "mCurrentTime"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-1cbe60e84e570fbd7c7d7a25"></a>

## key

**local** · `s-1cbe60e84e570fbd7c7d7a25`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2660">Original source, line 2660</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *key;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Cycle over all interactives
```

<a id="s-76a376a6e80f00338a45c904"></a>

## val

**local** · `s-76a376a6e80f00338a45c904`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2661">Original source, line 2661</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *val = PyList_GET_ITEM(userShips, i);
```

```json
{
  "initializer": "PyList_GET_ITEM(userShips, i)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-5967980512e7de4ddd850e58"></a>

## PyList\_GET\_ITEM

**macro\_use** · `s-5967980512e7de4ddd850e58`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2661">Original source, line 2661</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions::val](Thunkers.cpp.md#s-76a376a6e80f00338a45c904)

```cpp
PyList_GET_ITEM(userShips, i)
```

```json
{
  "arguments": [
    "userShips",
    "i"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-43ed76da8d31717309ad73ca"></a>

## userID

**local** · `s-43ed76da8d31717309ad73ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2662">Original source, line 2662</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
ID userID = PyLong_AsLongLong(val);
```

```json
{
  "initializer": "PyLong_AsLongLong(val)",
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-dc460fe8d3a581fdc5db937e"></a>

## e

**local** · `s-dc460fe8d3a581fdc5db937e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2667">Original source, line 2667</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *e, *v, *t;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Something wrong with val
```

<a id="s-5f91a1a4c9077a6f046b1230"></a>

## v

**local** · `s-5f91a1a4c9077a6f046b1230`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2667">Original source, line 2667</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *e, *v, *t;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Something wrong with val
```

<a id="s-15fe1a2640115a99b3879d86"></a>

## t

**local** · `s-15fe1a2640115a99b3879d86`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2667">Original source, line 2667</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *e, *v, *t;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Something wrong with val
```

<a id="s-a24c02ed91a5f9bb709c9402"></a>

## repr

**local** · `s-a24c02ed91a5f9bb709c9402`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2669">Original source, line 2669</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *repr = PyObject_Repr(val);
```

```json
{
  "initializer": "PyObject_Repr(val)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-dbb3b0ea01515c9eca52a8d3"></a>

## CCP\_LOGERR\_CH

**macro\_use** · `s-dbb3b0ea01515c9eca52a8d3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2670">Original source, line 2670</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
CCP_LOGERR_CH( s_chPark,"%s, %d: Value is not __int64: type=%s value=%s", __FILE__, __LINE__, val->ob_type->tp_name, repr? PyUnicode_AsUTF8(repr):"<bork>")
```

```json
{
  "arguments": [
    "s_chPark",
    "\"%s, %d: Value is not __int64: type=%s value=%s\"",
    "__FILE__",
    "__LINE__",
    "val->ob_type->tp_name",
    "repr? PyUnicode_AsUTF8(repr):\"<bork>\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4f1385be4ad622291ad02cd2"></a>

## Py\_XDECREF

**macro\_use** · `s-4f1385be4ad622291ad02cd2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2671">Original source, line 2671</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_XDECREF(repr)
```

```json
{
  "arguments": [
    "repr"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-80d7f04aa91823f7921b021a"></a>

## Py\_XDECREF

**macro\_use** · `s-80d7f04aa91823f7921b021a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2672">Original source, line 2672</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_XDECREF(shipBubbleTransitions)
```

```json
{
  "arguments": [
    "shipBubbleTransitions"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-6cd2a1ae1aa4c0ce62598325"></a>

## uBall

**local** · `s-6cd2a1ae1aa4c0ce62598325`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2678">Original source, line 2678</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Ball *uBall = mBalls[userID];
```

```json
{
  "initializer": "mBalls[userID]",
  "role": "declaration",
  "type": "Ball"
}
```

```text
// This is the ball corresponding to the interactive
```

<a id="s-9f09bb2ddc6ad7202bcecccf"></a>

## bubble

**local** · `s-9f09bb2ddc6ad7202bcecccf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2683">Original source, line 2683</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *bubble = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-47cee1f31ef37e80e5647b0b"></a>

## oldBubble

**local** · `s-47cee1f31ef37e80e5647b0b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2684">Original source, line 2684</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *oldBubble = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-292dfa98239e83599f9e0ac4"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-292dfa98239e83599f9e0ac4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2686">Original source, line 2686</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
CCP_LOGWARN_CH( s_chPark,"[%d] Checking adds and dels", mCurrentTime)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"[%d] Checking adds and dels\"",
    "mCurrentTime"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-96054dbb3d6b8e36691d4970"></a>

## Py\_DECREF

**macro\_use** · `s-96054dbb3d6b8e36691d4970`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2692">Original source, line 2692</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_DECREF(key)
```

```json
{
  "arguments": [
    "key"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-cc10e493e577c6f173148946"></a>

## Py\_DECREF

**macro\_use** · `s-cc10e493e577c6f173148946`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2699">Original source, line 2699</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_DECREF(key)
```

```json
{
  "arguments": [
    "key"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-52023fdf1830cd542e7d8e59"></a>

## isBubbleTheSame

**local** · `s-52023fdf1830cd542e7d8e59`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2705">Original source, line 2705</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
bool isBubbleTheSame = uBall->mNewBubble == uBall->mOldBubble && uBall->mNewBubble != -1 && bubble;
```

```json
{
  "initializer": "uBall->mNewBubble == uBall->mOldBubble && uBall->mNewBubble != -1 && bubble",
  "role": "declaration",
  "type": "bool"
}
```

```text
// First, if old and new bubble haven't changed, then the updates are
```

```text
// straightforward
```

<a id="s-8bf26b93dba6a6b309886b0d"></a>

## bubbleId

**local** · `s-8bf26b93dba6a6b309886b0d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2710">Original source, line 2710</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *bubbleId;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Use the list of per-bubbles adds/deletes that we calculated earlier
```

<a id="s-125dcd9cefc299eff14fff21"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-125dcd9cefc299eff14fff21`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2724">Original source, line 2724</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
CCP_LOGWARN_CH( s_chPark,"%s, %d: Interactive %I64d had no pre-calc add/del lists, despite not changing bubbles (bubble %d) - Perhaps the pilot has just boarded it in space?", __FILE__, __LINE__, userID, uBall->mNewBubble)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"%s, %d: Interactive %I64d had no pre-calc add/del lists, despite not changing bubbles (bubble %d) - Perhaps the pilot has just boarded it in space?\"",
    "__FILE__",
    "__LINE__",
    "userID",
    "uBall->mNewBubble"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-fb50f7b8faea92740066c329"></a>

## addList

**local** · `s-fb50f7b8faea92740066c329`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2727">Original source, line 2727</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *addList = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// We need to build the list of adds/dels now, as it didn't get pre-built earlier
```

<a id="s-7380ffaba288da20e8171efc"></a>

## delList

**local** · `s-7380ffaba288da20e8171efc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2728">Original source, line 2728</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *delList = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-15bf76c705a2d35c6fc31c4f"></a>

## Py\_DECREF

**macro\_use** · `s-15bf76c705a2d35c6fc31c4f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2735">Original source, line 2735</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_DECREF(addList)
```

```json
{
  "arguments": [
    "addList"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-82c1ac7defe3ee22996d01a5"></a>

## Py\_DECREF

**macro\_use** · `s-82c1ac7defe3ee22996d01a5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2736">Original source, line 2736</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_DECREF(delList)
```

```json
{
  "arguments": [
    "delList"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-feb5c5f178f47ad5882617ef"></a>

## Py\_DECREF

**macro\_use** · `s-feb5c5f178f47ad5882617ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2739">Original source, line 2739</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_DECREF(bubbleId)
```

```json
{
  "arguments": [
    "bubbleId"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-c0d6fcd2952ccafee07013d6"></a>

## addList

**local** · `s-c0d6fcd2952ccafee07013d6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2744">Original source, line 2744</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *addList = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Create a list object mapped to the userID, both for additions and deletions
```

<a id="s-3b914036230d909f052f0dea"></a>

## Py\_DECREF

**macro\_use** · `s-3b914036230d909f052f0dea`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2746">Original source, line 2746</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_DECREF(addList)
```

```json
{
  "arguments": [
    "addList"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-484e2e76dec5399262075916"></a>

## delList

**local** · `s-484e2e76dec5399262075916`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2748">Original source, line 2748</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *delList = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-1b9f94c8ab8b06417f0e3aca"></a>

## Py\_DECREF

**macro\_use** · `s-1b9f94c8ab8b06417f0e3aca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2750">Original source, line 2750</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_DECREF(delList)
```

```json
{
  "arguments": [
    "delList"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-1f5d5045e4b33d08bf3d229b"></a>

## pos

**local** · `s-1f5d5045e4b33d08bf3d229b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2754">Original source, line 2754</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_ssize_t pos = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "Py_ssize_t"
}
```

```text
// I have probably changed bubbles
```

```text
// Cycle over elements of the new bubble
```

<a id="s-96af06f4c9f600d280ad8acf"></a>

## value

**local** · `s-96af06f4c9f600d280ad8acf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2755">Original source, line 2755</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *value;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-c739c3054c54e78783dcfc3c"></a>

## ballID

**local** · `s-c739c3054c54e78783dcfc3c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2759">Original source, line 2759</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
ID ballID = PyLong_AsLongLong(key);
```

```json
{
  "initializer": "PyLong_AsLongLong(key)",
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-67e9bfc348c7169139ec4b13"></a>

## e

**local** · `s-67e9bfc348c7169139ec4b13`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2763">Original source, line 2763</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *e, *v, *t;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Something wrong with key
```

<a id="s-fb18545f0b094db8a7abdf8b"></a>

## v

**local** · `s-fb18545f0b094db8a7abdf8b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2763">Original source, line 2763</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *e, *v, *t;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Something wrong with key
```

<a id="s-55a93d9cbe15fa1e678cd16b"></a>

## t

**local** · `s-55a93d9cbe15fa1e678cd16b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2763">Original source, line 2763</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *e, *v, *t;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Something wrong with key
```

<a id="s-7a119cbbf5afeba51e3696f1"></a>

## repr

**local** · `s-7a119cbbf5afeba51e3696f1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2765">Original source, line 2765</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *repr = PyObject_Repr(key);
```

```json
{
  "initializer": "PyObject_Repr(key)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-21ee9633c5671a04d9a2e34b"></a>

## CCP\_LOGERR\_CH

**macro\_use** · `s-21ee9633c5671a04d9a2e34b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2766">Original source, line 2766</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
CCP_LOGERR_CH( s_chPark,"%s, %d: Key is not __int64: type=%s value=%s", __FILE__, __LINE__, key->ob_type->tp_name, repr? PyUnicode_AsUTF8(repr):"<bork>")
```

```json
{
  "arguments": [
    "s_chPark",
    "\"%s, %d: Key is not __int64: type=%s value=%s\"",
    "__FILE__",
    "__LINE__",
    "key->ob_type->tp_name",
    "repr? PyUnicode_AsUTF8(repr):\"<bork>\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-fe5817bbaf797dc8545678a5"></a>

## Py\_XDECREF

**macro\_use** · `s-fe5817bbaf797dc8545678a5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2768">Original source, line 2768</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_XDECREF(repr)
```

```json
{
  "arguments": [
    "repr"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-9363dd06916a174167379a86"></a>

## Py\_XDECREF

**macro\_use** · `s-9363dd06916a174167379a86`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2769">Original source, line 2769</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_XDECREF(shipBubbleTransitions)
```

```json
{
  "arguments": [
    "shipBubbleTransitions"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-d23822ea00764b9d18f13b81"></a>

## action

**local** · `s-d23822ea00764b9d18f13b81`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2773">Original source, line 2773</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
long action = PyLong_AS_LONG(value);
```

```json
{
  "initializer": "PyLong_AS_LONG(value)",
  "role": "declaration",
  "type": "long"
}
```

<a id="s-3474eaedac164962dde51f32"></a>

## PyLong\_AS\_LONG

**macro\_use** · `s-3474eaedac164962dde51f32`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2773">Original source, line 2773</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions::action](Thunkers.cpp.md#s-d23822ea00764b9d18f13b81)

```cpp
PyLong_AS_LONG(value)
```

```json
{
  "arguments": [
    "value"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-ed09594f1e7f63794636ff23"></a>

## ball

**local** · `s-ed09594f1e7f63794636ff23`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2779">Original source, line 2779</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Ball *ball = mBalls[ballID];
```

```json
{
  "initializer": "mBalls[ballID]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-c55b6c0bd0ece180ee4fe618"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-c55b6c0bd0ece180ee4fe618`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2785">Original source, line 2785</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
CCP_LOGWARN_CH( s_chPark, "[%d] Skipping myself in new bubble", mCurrentTime)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"[%d] Skipping myself in new bubble\"",
    "mCurrentTime"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-dc13e57a0b42bf56f7276487"></a>

## wasIn

**local** · `s-dc13e57a0b42bf56f7276487`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2791">Original source, line 2791</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
bool wasIn = false;
```

```json
{
  "initializer": "false",
  "role": "declaration",
  "type": "bool"
}
```

```text
// Must check that this guy wasn't already there
```

<a id="s-16c12fb628387626ed089d03"></a>

## v

**local** · `s-16c12fb628387626ed089d03`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2794">Original source, line 2794</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *v = PyDict_GetItem(oldBubble, key);
```

```json
{
  "initializer": "PyDict_GetItem(oldBubble, key)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-911f5b720cc50b3acf49fa47"></a>

## aKey

**local** · `s-911f5b720cc50b3acf49fa47`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2801">Original source, line 2801</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *aKey = PyLong_FromLongLong(ballID);
```

```json
{
  "initializer": "PyLong_FromLongLong(ballID)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-c494240c668d277c52755d10"></a>

## Py\_DECREF

**macro\_use** · `s-c494240c668d277c52755d10`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2803">Original source, line 2803</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_DECREF(aKey)
```

```json
{
  "arguments": [
    "aKey"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-a291834f323d3e9917e9d2d7"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-a291834f323d3e9917e9d2d7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2805">Original source, line 2805</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
CCP_LOGWARN_CH( s_chPark, "[%d] Adding myself because I wasn't in old bubble", mCurrentTime)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"[%d] Adding myself because I wasn't in old bubble\"",
    "mCurrentTime"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-91d5d018ff3ff96e20697049"></a>

## aKey

**local** · `s-91d5d018ff3ff96e20697049`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2810">Original source, line 2810</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *aKey = PyLong_FromLongLong(ballID);
```

```json
{
  "initializer": "PyLong_FromLongLong(ballID)",
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Will probably never happen
```

<a id="s-482d3ea4e575ee755dcdbb84"></a>

## Py\_DECREF

**macro\_use** · `s-482d3ea4e575ee755dcdbb84`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2812">Original source, line 2812</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_DECREF(aKey)
```

```json
{
  "arguments": [
    "aKey"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-ab94fc951a68fa03e3f2168f"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-ab94fc951a68fa03e3f2168f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2814">Original source, line 2814</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
CCP_LOGWARN_CH( s_chPark, "[%d] Deleting myself from new bubble", mCurrentTime)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"[%d] Deleting myself from new bubble\"",
    "mCurrentTime"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-dc1f4d71f18a967565eccbef"></a>

## ballID

**local** · `s-dc1f4d71f18a967565eccbef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2822">Original source, line 2822</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
ID ballID = PyLong_AsLongLong(key);
```

```json
{
  "initializer": "PyLong_AsLongLong(key)",
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-c660bb7539ee4cc771ee1319"></a>

## e

**local** · `s-c660bb7539ee4cc771ee1319`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2826">Original source, line 2826</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *e, *v, *t;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Something wrong with key
```

<a id="s-18ab901b4c423bf1d3b3a815"></a>

## v

**local** · `s-18ab901b4c423bf1d3b3a815`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2826">Original source, line 2826</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *e, *v, *t;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Something wrong with key
```

<a id="s-fdd0e30a28ae3f8b2f4d2d56"></a>

## t

**local** · `s-fdd0e30a28ae3f8b2f4d2d56`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2826">Original source, line 2826</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *e, *v, *t;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// Something wrong with key
```

<a id="s-e66dd3c6b2d981318a8f9255"></a>

## repr

**local** · `s-e66dd3c6b2d981318a8f9255`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2828">Original source, line 2828</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *repr = PyObject_Repr(key);
```

```json
{
  "initializer": "PyObject_Repr(key)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-949880c7fa8d4a58b567105b"></a>

## CCP\_LOGERR\_CH

**macro\_use** · `s-949880c7fa8d4a58b567105b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2829">Original source, line 2829</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
CCP_LOGERR_CH( s_chPark,"%s, %d: Key is not int: type=%s value=%s", __FILE__, __LINE__, key->ob_type->tp_name, repr? PyUnicode_AsUTF8(repr):"<bork>")
```

```json
{
  "arguments": [
    "s_chPark",
    "\"%s, %d: Key is not int: type=%s value=%s\"",
    "__FILE__",
    "__LINE__",
    "key->ob_type->tp_name",
    "repr? PyUnicode_AsUTF8(repr):\"<bork>\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-f571c54b8b32e9029ab6d554"></a>

## Py\_XDECREF

**macro\_use** · `s-f571c54b8b32e9029ab6d554`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2831">Original source, line 2831</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_XDECREF(repr)
```

```json
{
  "arguments": [
    "repr"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-3538055a2978b921ebed473c"></a>

## Py\_XDECREF

**macro\_use** · `s-3538055a2978b921ebed473c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2832">Original source, line 2832</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_XDECREF(shipBubbleTransitions)
```

```json
{
  "arguments": [
    "shipBubbleTransitions"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-c1fe633181232d91ac6b57b5"></a>

## action

**local** · `s-c1fe633181232d91ac6b57b5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2837">Original source, line 2837</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
long action = PyLong_AS_LONG(value);
```

```json
{
  "initializer": "PyLong_AS_LONG(value)",
  "role": "declaration",
  "type": "long"
}
```

<a id="s-c1b06c94ab28f5f60a6d49b4"></a>

## PyLong\_AS\_LONG

**macro\_use** · `s-c1b06c94ab28f5f60a6d49b4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2837">Original source, line 2837</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions::action](Thunkers.cpp.md#s-c1fe633181232d91ac6b57b5)

```cpp
PyLong_AS_LONG(value)
```

```json
{
  "arguments": [
    "value"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-3c15771b58a6b53f1a1816c1"></a>

## ball

**local** · `s-3c15771b58a6b53f1a1816c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2843">Original source, line 2843</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Ball *ball = mBalls[ballID];
```

```json
{
  "initializer": "mBalls[ballID]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-8ed644c44a1d1101ad8fe1ed"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-8ed644c44a1d1101ad8fe1ed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2854">Original source, line 2854</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
CCP_LOGWARN_CH( s_chPark, "[%d] Skipping myself in old bubble", mCurrentTime)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"[%d] Skipping myself in old bubble\"",
    "mCurrentTime"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7a2da3af41447dbdd78ea94a"></a>

## isIn

**local** · `s-7a2da3af41447dbdd78ea94a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2866">Original source, line 2866</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
bool isIn = false;
```

```json
{
  "initializer": "false",
  "role": "declaration",
  "type": "bool"
}
```

```text
// Must check that this guy isn't in the other place
```

<a id="s-6aceedf5b48b0d8fea03da88"></a>

## v

**local** · `s-6aceedf5b48b0d8fea03da88`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2869">Original source, line 2869</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *v = PyDict_GetItem(bubble, key);
```

```json
{
  "initializer": "PyDict_GetItem(bubble, key)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-2ec16e451b999d0d36eec6c0"></a>

## aKey

**local** · `s-2ec16e451b999d0d36eec6c0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2876">Original source, line 2876</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
PyObject *aKey = PyLong_FromLongLong(ballID);
```

```json
{
  "initializer": "PyLong_FromLongLong(ballID)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-76ddb172eb0049bf483b22dd"></a>

## Py\_DECREF

**macro\_use** · `s-76ddb172eb0049bf483b22dd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2878">Original source, line 2878</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_DECREF(aKey)
```

```json
{
  "arguments": [
    "aKey"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-4eb0d3ed903178310f9b721d"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-4eb0d3ed903178310f9b721d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2880">Original source, line 2880</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
CCP_LOGWARN_CH( s_chPark, "[%d] Removing myself from old bubble", mCurrentTime)
```

```json
{
  "arguments": [
    "s_chPark",
    "\"[%d] Removing myself from old bubble\"",
    "mCurrentTime"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5c9c4413d88b6e1ee509cfbf"></a>

## Py\_XDECREF

**macro\_use** · `s-5c9c4413d88b6e1ee509cfbf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2892">Original source, line 2892</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_XDECREF(shipBubbleTransitions)
```

```json
{
  "arguments": [
    "shipBubbleTransitions"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-90062dbd790f4f30442b6010"></a>

## Py\_INCREF

**macro\_use** · `s-90062dbd790f4f30442b6010`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2893">Original source, line 2893</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-ed45e00acd70fa549e6db1ef"></a>

## Py\_None

**macro\_use** · `s-ed45e00acd70fa549e6db1ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2893">Original source, line 2893</a>

Enclosing declaration: [Py\_INCREF](Thunkers.cpp.md#s-90062dbd790f4f30442b6010)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-260a91b31c71ff872fa37ef0"></a>

## Py\_None

**macro\_use** · `s-260a91b31c71ff872fa37ef0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2894">Original source, line 2894</a>

Enclosing declaration: [Ballpark::PyAdditionsAndDeletions](Thunkers.cpp.md#s-36303d02e8c98ad43d198597)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-62eafcf05aee713b5b6a0c04"></a>

## Ballpark::ReadBallFromStream

**method** · `s-62eafcf05aee713b5b6a0c04`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2897">Original source, line 2897</a>

```cpp
Ball* Ballpark::ReadBallFromStream(IBlueStreamPtr s, int partial)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "s",
      "spelling": "IBlueStreamPtr s",
      "type": "IBlueStreamPtr"
    },
    {
      "default": "",
      "name": "partial",
      "spelling": "int partial",
      "type": "int"
    }
  ],
  "role": "definition",
  "type": "Ball"
}
```

<a id="s-5c04a048f1dfec551f833889"></a>

## s

**parameter** · `s-5c04a048f1dfec551f833889`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2897">Original source, line 2897</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
IBlueStreamPtr s
```

```json
{
  "type": "IBlueStreamPtr"
}
```

<a id="s-06f4fd73410958eb296ac2b4"></a>

## partial

**parameter** · `s-06f4fd73410958eb296ac2b4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2897">Original source, line 2897</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
int partial
```

```json
{
  "type": "int"
}
```

<a id="s-a0dbb2e809312686fe6524a8"></a>

## ball

**local** · `s-a0dbb2e809312686fe6524a8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2899">Original source, line 2899</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
Ball *ball = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-e81518e5cdd23f7525cf58a6"></a>

## id

**local** · `s-e81518e5cdd23f7525cf58a6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2900">Original source, line 2900</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
ID id;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-b5ac85fe6cfd75cb0645b780"></a>

## tmpCnt

**local** · `s-b5ac85fe6cfd75cb0645b780`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2901">Original source, line 2901</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
size_t tmpCnt;
```

```json
{
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-7fca7dc619bc6452fe0e0a30"></a>

## mass

**local** · `s-7fca7dc619bc6452fe0e0a30`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2904">Original source, line 2904</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
double mass = 1.0e34;
```

```json
{
  "initializer": "1.0e34",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-a0a68275f438ff038743db0e"></a>

## radius

**local** · `s-a0a68275f438ff038743db0e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2905">Original source, line 2905</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
float radius;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-80cceba35e69d82e23f8541e"></a>

## pos

**local** · `s-80cceba35e69d82e23f8541e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2906">Original source, line 2906</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
Vector3d pos;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-77470c499592914e72f884f3"></a>

## flags

**local** · `s-77470c499592914e72f884f3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2907">Original source, line 2907</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
uint8_t flags;
```

```json
{
  "role": "declaration",
  "type": "uint8_t"
}
```

<a id="s-46cc9789fb4513565d7d9edf"></a>

## isCloaked

**local** · `s-46cc9789fb4513565d7d9edf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2908">Original source, line 2908</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
int8_t isCloaked = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int8_t"
}
```

<a id="s-fc023d184bdc483ef2e0818c"></a>

## mode

**local** · `s-fc023d184bdc483ef2e0818c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2909">Original source, line 2909</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
uint8_t mode;
```

```json
{
  "role": "declaration",
  "type": "uint8_t"
}
```

<a id="s-a264f5873cbccc5af5fd4fd3"></a>

## maxVel

**local** · `s-a264f5873cbccc5af5fd4fd3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2910">Original source, line 2910</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
float maxVel = 0.0;
```

```json
{
  "initializer": "0.0",
  "role": "declaration",
  "type": "float"
}
```

<a id="s-c5f743aaa143f2a631fd28f8"></a>

## vel

**local** · `s-c5f743aaa143f2a631fd28f8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2911">Original source, line 2911</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
Vector3d vel;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e8692d1c89859520176ab6a1"></a>

## agility

**local** · `s-e8692d1c89859520176ab6a1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2912">Original source, line 2912</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
float agility = 1.0;
```

```json
{
  "initializer": "1.0",
  "role": "declaration",
  "type": "float"
}
```

<a id="s-063fb055ebde0ce690a9f4ba"></a>

## speedFraction

**local** · `s-063fb055ebde0ce690a9f4ba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2913">Original source, line 2913</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
float speedFraction = 0.0;
```

```json
{
  "initializer": "0.0",
  "role": "declaration",
  "type": "float"
}
```

<a id="s-80ff676ac319f14dde5b287c"></a>

## harmonic

**local** · `s-80ff676ac319f14dde5b287c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2914">Original source, line 2914</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
int64_t harmonic = -1;
```

```json
{
  "initializer": "-1",
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-64f6911fd8ac8d809be33617"></a>

## corporationID

**local** · `s-64f6911fd8ac8d809be33617`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2915">Original source, line 2915</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
int32_t corporationID = -1;
```

```json
{
  "initializer": "-1",
  "role": "declaration",
  "type": "int32_t"
}
```

<a id="s-8b3bcdf5a98366d00fc7078f"></a>

## allianceID

**local** · `s-8b3bcdf5a98366d00fc7078f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2916">Original source, line 2916</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
int32_t allianceID = -1;
```

```json
{
  "initializer": "-1",
  "role": "declaration",
  "type": "int32_t"
}
```

<a id="s-68b87e3a1667739f8cb70294"></a>

## rot

**local** · `s-68b87e3a1667739f8cb70294`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2917">Original source, line 2917</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
Quaternion rot( 0.f, 0.f, 0.f, 1.f );
```

```json
{
  "initializer": "( 0.f, 0.f, 0.f, 1.f )",
  "role": "declaration",
  "type": "Quaternion"
}
```

<a id="s-b29c02bddc829d92dd9b2657"></a>

## angVel

**local** · `s-b29c02bddc829d92dd9b2657`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2918">Original source, line 2918</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
Vector3 angVel( 0.f, 0.f, 0.f );
```

```json
{
  "initializer": "( 0.f, 0.f, 0.f )",
  "role": "declaration",
  "type": "Vector3"
}
```

<a id="s-1498a1f8636f45ffc6652736"></a>

## rotAgility

**local** · `s-1498a1f8636f45ffc6652736`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2919">Original source, line 2919</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
float rotAgility( 1.0f );
```

```json
{
  "initializer": "( 1.0f )",
  "role": "declaration",
  "type": "float"
}
```

<a id="s-af53aeb1df580f7d4aa365d3"></a>

## maxAngVel

**local** · `s-af53aeb1df580f7d4aa365d3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2920">Original source, line 2920</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
float maxAngVel( 0.0f );
```

```json
{
  "initializer": "( 0.0f )",
  "role": "declaration",
  "type": "float"
}
```

<a id="s-bc8a4189da3b24dd7e08d5af"></a>

## ID

**macro\_use** · `s-bc8a4189da3b24dd7e08d5af`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2956">Original source, line 2956</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
ID( id )
```

```json
{
  "arguments": [
    "id"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-515854b05d09a27aad0d3562"></a>

## ID

**macro\_use** · `s-515854b05d09a27aad0d3562`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2975">Original source, line 2975</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
ID(id)
```

```json
{
  "arguments": [
    "id"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-b67162597713094f8ecee4f2"></a>

## formationID

**local** · `s-b67162597713094f8ecee4f2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2986">Original source, line 2986</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
int8_t formationID;
```

```json
{
  "role": "declaration",
  "type": "int8_t"
}
```

<a id="s-05660c10fc1725e0d777e47a"></a>

## i

**local** · `s-05660c10fc1725e0d777e47a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2992">Original source, line 2992</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
ssize_t i=ball->mMiniBalls.GetSize()-1 ;
```

```json
{
  "initializer": "ball->mMiniBalls.GetSize()-1",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-95f133af413eee1ca4a6648e"></a>

## mb

**local** · `s-95f133af413eee1ca4a6648e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2994">Original source, line 2994</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
MiniBall *mb = (MiniBall *)(void *)(ball->mMiniBalls.GetAt(i));
```

```json
{
  "initializer": "(MiniBall *)(void *)(ball->mMiniBalls.GetAt(i))",
  "role": "declaration",
  "type": "MiniBall"
}
```

<a id="s-9a93b177b9c1eacbb497e14c"></a>

## i

**local** · `s-9a93b177b9c1eacbb497e14c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L2999">Original source, line 2999</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
ssize_t i=ball->mMiniCapsules.GetSize()-1 ;
```

```json
{
  "initializer": "ball->mMiniCapsules.GetSize()-1",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-cb6889cfc78acb2d548b8765"></a>

## mc

**local** · `s-cb6889cfc78acb2d548b8765`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3001">Original source, line 3001</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
MiniCapsule *mc = (MiniCapsule *)(void *)(ball->mMiniCapsules.GetAt(i));
```

```json
{
  "initializer": "(MiniCapsule *)(void *)(ball->mMiniCapsules.GetAt(i))",
  "role": "declaration",
  "type": "MiniCapsule"
}
```

<a id="s-76debd2de3ec21955d59faab"></a>

## i

**local** · `s-76debd2de3ec21955d59faab`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3006">Original source, line 3006</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
ssize_t i=ball->mMiniBoxes.GetSize()-1 ;
```

```json
{
  "initializer": "ball->mMiniBoxes.GetSize()-1",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-05327eb7d963444dc7f915b1"></a>

## mbo

**local** · `s-05327eb7d963444dc7f915b1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3008">Original source, line 3008</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
MiniBox *mbo = (MiniBox *)(void *)(ball->mMiniBoxes.GetAt(i));
```

```json
{
  "initializer": "(MiniBox *)(void *)(ball->mMiniBoxes.GetAt(i))",
  "role": "declaration",
  "type": "MiniBox"
}
```

<a id="s-474c5eaddb1859996ef24d64"></a>

## effectStamp

**local** · `s-474c5eaddb1859996ef24d64`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3019">Original source, line 3019</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
int32_t effectStamp;
```

```json
{
  "role": "declaration",
  "type": "int32_t"
}
```

<a id="s-ff923424cc8476732706b6d5"></a>

## span

**local** · `s-ff923424cc8476732706b6d5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3079">Original source, line 3079</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
double span;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-502fe3a30a5b226a643b731f"></a>

## CCP\_LOGERR\_CH

**macro\_use** · `s-502fe3a30a5b226a643b731f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3106">Original source, line 3106</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
CCP_LOGERR_CH( s_chPThunk,"ReadBallFromStream: Unknown ball mode %d in dump", mode)
```

```json
{
  "arguments": [
    "s_chPThunk",
    "\"ReadBallFromStream: Unknown ball mode %d in dump\"",
    "mode"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-fcea1832c0df6eb5d8986cf3"></a>

## cnt

**local** · `s-fcea1832c0df6eb5d8986cf3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3116">Original source, line 3116</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
uint16_t cnt;
```

```json
{
  "role": "declaration",
  "type": "uint16_t"
}
```

<a id="s-45a667ac711312acffe6573d"></a>

## i

**local** · `s-45a667ac711312acffe6573d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3118">Original source, line 3118</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
int i = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-cee298baaa1070d50156391d"></a>

## center

**local** · `s-cee298baaa1070d50156391d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3120">Original source, line 3120</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
Vector3d center;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-3a8b4d5edc8c7bf20aef89d1"></a>

## radius

**local** · `s-3a8b4d5edc8c7bf20aef89d1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3121">Original source, line 3121</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
float radius;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-6a9cf892626b274e046728ab"></a>

## capsuleCnt

**local** · `s-6a9cf892626b274e046728ab`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3134">Original source, line 3134</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
uint16_t capsuleCnt;
```

```json
{
  "role": "declaration",
  "type": "uint16_t"
}
```

<a id="s-b8367bf862f06103e2489a9e"></a>

## i

**local** · `s-b8367bf862f06103e2489a9e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3136">Original source, line 3136</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
int i = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-5809583b09cf450c8884dd24"></a>

## hemisphereA

**local** · `s-5809583b09cf450c8884dd24`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3138">Original source, line 3138</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
Vector3d hemisphereA;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-2e2ff4162b95a752c5f151ae"></a>

## hemisphereB

**local** · `s-2e2ff4162b95a752c5f151ae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3139">Original source, line 3139</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
Vector3d hemisphereB;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-bcbe86bc09af3d817b43da7f"></a>

## radius

**local** · `s-bcbe86bc09af3d817b43da7f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3140">Original source, line 3140</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
float radius;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-52f9f189c1b8946ff88cf607"></a>

## boxCnt

**local** · `s-52f9f189c1b8946ff88cf607`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3156">Original source, line 3156</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
uint16_t boxCnt;
```

```json
{
  "role": "declaration",
  "type": "uint16_t"
}
```

<a id="s-5715fd47f248e22422056fe5"></a>

## i

**local** · `s-5715fd47f248e22422056fe5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3158">Original source, line 3158</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
int i = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-8e3158bd29c2b9ead673d12d"></a>

## corner

**local** · `s-8e3158bd29c2b9ead673d12d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3160">Original source, line 3160</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
Vector3d corner;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-c20c407ebd96255c88977680"></a>

## localX

**local** · `s-c20c407ebd96255c88977680`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3161">Original source, line 3161</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
Vector3d localX;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-4052f50783c0d57ec2ddde4d"></a>

## localY

**local** · `s-4052f50783c0d57ec2ddde4d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3162">Original source, line 3162</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
Vector3d localY;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-d4f5271ca0b9f5390a696793"></a>

## localZ

**local** · `s-d4f5271ca0b9f5390a696793`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3163">Original source, line 3163</a>

Enclosing declaration: [Ballpark::ReadBallFromStream](Thunkers.cpp.md#s-62eafcf05aee713b5b6a0c04)

```cpp
Vector3d localZ;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-4b6531ed5051676fe7dbcc9b"></a>

## Ballpark::WriteBallToStream

**method** · `s-4b6531ed5051676fe7dbcc9b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3180">Original source, line 3180</a>

```cpp
void Ballpark::WriteBallToStream(Ball* b, IBlueStreamPtr s)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "b",
      "spelling": "Ball* b",
      "type": "Ball*"
    },
    {
      "default": "",
      "name": "s",
      "spelling": "IBlueStreamPtr s",
      "type": "IBlueStreamPtr"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-912916f0643ccbdf7ed97f1b"></a>

## b

**parameter** · `s-912916f0643ccbdf7ed97f1b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3180">Original source, line 3180</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
Ball* b
```

```json
{
  "type": "Ball"
}
```

<a id="s-283ed8e56a723a7f009e49c6"></a>

## s

**parameter** · `s-283ed8e56a723a7f009e49c6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3180">Original source, line 3180</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
IBlueStreamPtr s
```

```json
{
  "type": "IBlueStreamPtr"
}
```

<a id="s-d19997af344b66b6eda1c527"></a>

## id

**local** · `s-d19997af344b66b6eda1c527`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3190">Original source, line 3190</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
ID id = b->mId;
```

```json
{
  "initializer": "b->mId",
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-bec644fc4448fedc3fd25664"></a>

## mass

**local** · `s-bec644fc4448fedc3fd25664`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3191">Original source, line 3191</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
double mass = b->mMass;
```

```json
{
  "initializer": "b->mMass",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-3e81b47dd2cc8e487fcd8753"></a>

## radius

**local** · `s-3e81b47dd2cc8e487fcd8753`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3192">Original source, line 3192</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
float radius = b->mRadius;
```

```json
{
  "initializer": "b->mRadius",
  "role": "declaration",
  "type": "float"
}
```

<a id="s-53b35f26373f13b0ac9094d3"></a>

## pos

**local** · `s-53b35f26373f13b0ac9094d3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3193">Original source, line 3193</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
Vector3d pos = b->mNewPos;
```

```json
{
  "initializer": "b->mNewPos",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e3901124a8ca8e6ac0fbcee2"></a>

## flags

**local** · `s-e3901124a8ca8e6ac0fbcee2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3194">Original source, line 3194</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
uint8_t flags = (b->isFree?DSTBALL_ISFREE:0) |(b->isGlobal?DSTBALL_ISGLOBAL:0) |(b->isMassive?DSTBALL_ISMASSIVE:0)|(b->isInteractive?DSTBALL_ISINTERACTIVE:0)|(b->isSpaceJunk?DSTBALL_ISSPACEJUNK:0);
```

```json
{
  "initializer": "(b->isFree?DSTBALL_ISFREE:0) |(b->isGlobal?DSTBALL_ISGLOBAL:0) |(b->isMassive?DSTBALL_ISMASSIVE:0)|(b->isInteractive?DSTBALL_ISINTERACTIVE:0)|(b->isSpaceJunk?DSTBALL_ISSPACEJUNK:0)",
  "role": "declaration",
  "type": "uint8_t"
}
```

<a id="s-16793f0e4dcba9648a44995f"></a>

## isCloaked

**local** · `s-16793f0e4dcba9648a44995f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3195">Original source, line 3195</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
int8_t isCloaked = b->isCloaked;
```

```json
{
  "initializer": "b->isCloaked",
  "role": "declaration",
  "type": "int8_t"
}
```

<a id="s-c749f22dd3f82c7a8955cc38"></a>

## miniBallCnt

**local** · `s-c749f22dd3f82c7a8955cc38`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3196">Original source, line 3196</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
uint16_t miniBallCnt = (unsigned short)(b->mMiniBalls.GetSize());
```

```json
{
  "initializer": "(unsigned short)(b->mMiniBalls.GetSize())",
  "role": "declaration",
  "type": "uint16_t"
}
```

<a id="s-c1e3be10afbfa3067a7c6336"></a>

## miniBoxCnt

**local** · `s-c1e3be10afbfa3067a7c6336`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3197">Original source, line 3197</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
uint16_t miniBoxCnt = (unsigned short)(b->mMiniBoxes.GetSize());
```

```json
{
  "initializer": "(unsigned short)(b->mMiniBoxes.GetSize())",
  "role": "declaration",
  "type": "uint16_t"
}
```

<a id="s-b716d9198b96d4f7694906d7"></a>

## miniCapsuleCnt

**local** · `s-b716d9198b96d4f7694906d7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3198">Original source, line 3198</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
uint16_t miniCapsuleCnt = (unsigned short)(b->mMiniCapsules.GetSize());
```

```json
{
  "initializer": "(unsigned short)(b->mMiniCapsules.GetSize())",
  "role": "declaration",
  "type": "uint16_t"
}
```

<a id="s-cfba13a1a7c829e048108dca"></a>

## mode

**local** · `s-cfba13a1a7c829e048108dca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3208">Original source, line 3208</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
uint8_t mode = b->mMode;
```

```json
{
  "initializer": "b->mMode",
  "role": "declaration",
  "type": "uint8_t"
}
```

<a id="s-8f212d08e4026a78f660e52d"></a>

## maxVel

**local** · `s-8f212d08e4026a78f660e52d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3209">Original source, line 3209</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
float maxVel = b->mMaxVel;
```

```json
{
  "initializer": "b->mMaxVel",
  "role": "declaration",
  "type": "float"
}
```

<a id="s-1c97da1de0896726b0137833"></a>

## vel

**local** · `s-1c97da1de0896726b0137833`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3210">Original source, line 3210</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
Vector3d vel = b->mNewVel;
```

```json
{
  "initializer": "b->mNewVel",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-585f9c5d8be384280ad3c5ac"></a>

## agility

**local** · `s-585f9c5d8be384280ad3c5ac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3211">Original source, line 3211</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
float agility = b->mAgility;
```

```json
{
  "initializer": "b->mAgility",
  "role": "declaration",
  "type": "float"
}
```

<a id="s-c55cab912efc3c71b36c88f1"></a>

## speedFraction

**local** · `s-c55cab912efc3c71b36c88f1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3212">Original source, line 3212</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
float speedFraction = b->mSpeedFraction;
```

```json
{
  "initializer": "b->mSpeedFraction",
  "role": "declaration",
  "type": "float"
}
```

<a id="s-7186df12a44a1045a83dfd09"></a>

## rot

**local** · `s-7186df12a44a1045a83dfd09`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3213">Original source, line 3213</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
Quaternion rot = b->mNewRot;
```

```json
{
  "initializer": "b->mNewRot",
  "role": "declaration",
  "type": "Quaternion"
}
```

<a id="s-db4aac7d751f2a91e5ee71cb"></a>

## angVel

**local** · `s-db4aac7d751f2a91e5ee71cb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3214">Original source, line 3214</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
Vector3 angVel = b->mNewAngVel;
```

```json
{
  "initializer": "b->mNewAngVel",
  "role": "declaration",
  "type": "Vector3"
}
```

<a id="s-73b0d36d70ca2f32116aec68"></a>

## rotAgility

**local** · `s-73b0d36d70ca2f32116aec68`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3215">Original source, line 3215</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
float rotAgility = b->mRotAgility;
```

```json
{
  "initializer": "b->mRotAgility",
  "role": "declaration",
  "type": "float"
}
```

<a id="s-729cbce3f605f1697d6fd30a"></a>

## maxAngVel

**local** · `s-729cbce3f605f1697d6fd30a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3216">Original source, line 3216</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
float maxAngVel = b->mMaxAngVel;
```

```json
{
  "initializer": "b->mMaxAngVel",
  "role": "declaration",
  "type": "float"
}
```

<a id="s-691e93bc19359800dcb0fa1f"></a>

## corporationID

**local** · `s-691e93bc19359800dcb0fa1f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3229">Original source, line 3229</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
int32_t corporationID = int32_t( b->mCorporationID );
```

```json
{
  "initializer": "int32_t( b->mCorporationID )",
  "role": "declaration",
  "type": "int32_t"
}
```

<a id="s-ef8bdf6ccbc9b3ecde464e9b"></a>

## allianceID

**local** · `s-ef8bdf6ccbc9b3ecde464e9b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3231">Original source, line 3231</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
int32_t allianceID = int32_t( b->mAllianceID );
```

```json
{
  "initializer": "int32_t( b->mAllianceID )",
  "role": "declaration",
  "type": "int32_t"
}
```

<a id="s-1afdb6b2d0e312695daf335f"></a>

## formationID

**local** · `s-1afdb6b2d0e312695daf335f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3250">Original source, line 3250</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
int8_t formationID = int8_t( b->mFormationID );
```

```json
{
  "initializer": "int8_t( b->mFormationID )",
  "role": "declaration",
  "type": "int8_t"
}
```

<a id="s-68ef178f3cba0497912f1ab2"></a>

## effectStamp

**local** · `s-68ef178f3cba0497912f1ab2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3252">Original source, line 3252</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
int32_t effectStamp = int32_t( b->mEffectStamp );
```

```json
{
  "initializer": "int32_t( b->mEffectStamp )",
  "role": "declaration",
  "type": "int32_t"
}
```

<a id="s-9d367486cb873604fdc68c53"></a>

## span

**local** · `s-9d367486cb873604fdc68c53`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3310">Original source, line 3310</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
double span = b->mGoto.x;
```

```json
{
  "initializer": "b->mGoto.x",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-a16e32d57d20b5ad4d0f109b"></a>

## CCP\_LOGERR\_CH

**macro\_use** · `s-a16e32d57d20b5ad4d0f109b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3335">Original source, line 3335</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
CCP_LOGERR_CH( s_chPThunk,"WriteBallToStream: Unknown ball mode %d in dump", mode)
```

```json
{
  "arguments": [
    "s_chPThunk",
    "\"WriteBallToStream: Unknown ball mode %d in dump\"",
    "mode"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6eccce6183be5ce54e67c48b"></a>

## i

**local** · `s-6eccce6183be5ce54e67c48b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3346">Original source, line 3346</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
int i = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-2feae5f7cc157832963180ba"></a>

## mb

**local** · `s-2feae5f7cc157832963180ba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3348">Original source, line 3348</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
MiniBall *mb = (MiniBall *)(void *)(b->mMiniBalls.GetAt(i));
```

```json
{
  "initializer": "(MiniBall *)(void *)(b->mMiniBalls.GetAt(i))",
  "role": "declaration",
  "type": "MiniBall"
}
```

<a id="s-4ea4694c32ddb6b561ccb92b"></a>

## i

**local** · `s-4ea4694c32ddb6b561ccb92b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3357">Original source, line 3357</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
int i =0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-85ebf20ceaf92b086a7075cc"></a>

## mc

**local** · `s-85ebf20ceaf92b086a7075cc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3359">Original source, line 3359</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
MiniCapsule *mc = (MiniCapsule *)(void *)(b->mMiniCapsules.GetAt(i));
```

```json
{
  "initializer": "(MiniCapsule *)(void *)(b->mMiniCapsules.GetAt(i))",
  "role": "declaration",
  "type": "MiniCapsule"
}
```

<a id="s-4249d658c8e40a565883a10a"></a>

## i

**local** · `s-4249d658c8e40a565883a10a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3369">Original source, line 3369</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
int i = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-ba62b757c896e03d326663ec"></a>

## mc

**local** · `s-ba62b757c896e03d326663ec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3371">Original source, line 3371</a>

Enclosing declaration: [Ballpark::WriteBallToStream](Thunkers.cpp.md#s-4b6531ed5051676fe7dbcc9b)

```cpp
MiniBox *mc = (MiniBox *)(void *)(b->mMiniBoxes.GetAt(i));
```

```json
{
  "initializer": "(MiniBox *)(void *)(b->mMiniBoxes.GetAt(i))",
  "role": "declaration",
  "type": "MiniBox"
}
```

<a id="s-9af6729c7076a24dfbdd0332"></a>

## Ballpark::PyGetCurrentEgoPos

**method** · `s-9af6729c7076a24dfbdd0332`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3379">Original source, line 3379</a>

```cpp
PyObject* Ballpark::PyGetCurrentEgoPos(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-72bcd139d18777cb831f05cd"></a>

## args

**parameter** · `s-72bcd139d18777cb831f05cd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3380">Original source, line 3380</a>

Enclosing declaration: [Ballpark::PyGetCurrentEgoPos](Thunkers.cpp.md#s-9af6729c7076a24dfbdd0332)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-022be22a9840d50cfdf284a0"></a>

## pos

**local** · `s-022be22a9840d50cfdf284a0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3383">Original source, line 3383</a>

Enclosing declaration: [Ballpark::PyGetCurrentEgoPos](Thunkers.cpp.md#s-9af6729c7076a24dfbdd0332)

```cpp
Vector3d pos;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-5d0b1cbc19d62daa3ef88ef6"></a>

## ret

**local** · `s-5d0b1cbc19d62daa3ef88ef6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3390">Original source, line 3390</a>

Enclosing declaration: [Ballpark::PyGetCurrentEgoPos](Thunkers.cpp.md#s-9af6729c7076a24dfbdd0332)

```cpp
PyObject *ret = PyTuple_New(3);
```

```json
{
  "initializer": "PyTuple_New(3)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-0c3f5dc51ede1f5a56580179"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-0c3f5dc51ede1f5a56580179`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3391">Original source, line 3391</a>

Enclosing declaration: [Ballpark::PyGetCurrentEgoPos](Thunkers.cpp.md#s-9af6729c7076a24dfbdd0332)

```cpp
PyTuple_SET_ITEM(ret, 0, PyFloat_FromDouble( pos.x ))
```

```json
{
  "arguments": [
    "ret",
    "0",
    "PyFloat_FromDouble( pos.x )"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-8bd27b5dd7fef7d350092472"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-8bd27b5dd7fef7d350092472`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3392">Original source, line 3392</a>

Enclosing declaration: [Ballpark::PyGetCurrentEgoPos](Thunkers.cpp.md#s-9af6729c7076a24dfbdd0332)

```cpp
PyTuple_SET_ITEM(ret, 1, PyFloat_FromDouble( pos.y ))
```

```json
{
  "arguments": [
    "ret",
    "1",
    "PyFloat_FromDouble( pos.y )"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-efd6f9f6b6fcc1a7ed8a9230"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-efd6f9f6b6fcc1a7ed8a9230`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3393">Original source, line 3393</a>

Enclosing declaration: [Ballpark::PyGetCurrentEgoPos](Thunkers.cpp.md#s-9af6729c7076a24dfbdd0332)

```cpp
PyTuple_SET_ITEM(ret, 2, PyFloat_FromDouble( pos.z ))
```

```json
{
  "arguments": [
    "ret",
    "2",
    "PyFloat_FromDouble( pos.z )"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-ca4b607ac0f5e673f0755952"></a>

## Ballpark::PyGetBallBoxKeys

**method** · `s-ca4b607ac0f5e673f0755952`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3398">Original source, line 3398</a>

```cpp
PyObject* Ballpark::PyGetBallBoxKeys(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-25f34ad0d2f44f5572cce36a"></a>

## args

**parameter** · `s-25f34ad0d2f44f5572cce36a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3399">Original source, line 3399</a>

Enclosing declaration: [Ballpark::PyGetBallBoxKeys](Thunkers.cpp.md#s-ca4b607ac0f5e673f0755952)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-67bcccac58337145745a27e0"></a>

## srcID

**local** · `s-67bcccac58337145745a27e0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3402">Original source, line 3402</a>

Enclosing declaration: [Ballpark::PyGetBallBoxKeys](Thunkers.cpp.md#s-ca4b607ac0f5e673f0755952)

```cpp
ID srcID;
```

```json
{
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-30287c4a8bf2d0a8597e1d8c"></a>

## boxList

**local** · `s-30287c4a8bf2d0a8597e1d8c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3409">Original source, line 3409</a>

Enclosing declaration: [Ballpark::PyGetBallBoxKeys](Thunkers.cpp.md#s-ca4b607ac0f5e673f0755952)

```cpp
PyObject* boxList = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-65105596b11907bb49698f21"></a>

## ball

**local** · `s-65105596b11907bb49698f21`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3411">Original source, line 3411</a>

Enclosing declaration: [Ballpark::PyGetBallBoxKeys](Thunkers.cpp.md#s-ca4b607ac0f5e673f0755952)

```cpp
Ball *ball = mBalls[srcID];
```

```json
{
  "initializer": "mBalls[srcID]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-792ce116d880add6dca5a7a7"></a>

## it\_boxes

**local** · `s-792ce116d880add6dca5a7a7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3414">Original source, line 3414</a>

Enclosing declaration: [Ballpark::PyGetBallBoxKeys](Thunkers.cpp.md#s-ca4b607ac0f5e673f0755952)

```cpp
SortedSetOfBoxes::iterator it_boxes;
```

```json
{
  "role": "declaration",
  "type": "SortedSetOfBoxes::iterator"
}
```

<a id="s-fb57cc61e260e961bf3d5ef0"></a>

## box

**local** · `s-fb57cc61e260e961bf3d5ef0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3415">Original source, line 3415</a>

Enclosing declaration: [Ballpark::PyGetBallBoxKeys](Thunkers.cpp.md#s-ca4b607ac0f5e673f0755952)

```cpp
Box* box;
```

```json
{
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-3fdfd58558d3dcd328f57b45"></a>

## tuple

**local** · `s-3fdfd58558d3dcd328f57b45`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3420">Original source, line 3420</a>

Enclosing declaration: [Ballpark::PyGetBallBoxKeys](Thunkers.cpp.md#s-ca4b607ac0f5e673f0755952)

```cpp
PyObject *tuple = PyTuple_New(4);
```

```json
{
  "initializer": "PyTuple_New(4)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-fd7b5b9f0d9db0479083dd32"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-fd7b5b9f0d9db0479083dd32`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3421">Original source, line 3421</a>

Enclosing declaration: [Ballpark::PyGetBallBoxKeys](Thunkers.cpp.md#s-ca4b607ac0f5e673f0755952)

```cpp
PyTuple_SET_ITEM(tuple, 0, PyLong_FromLong(box->mLevel))
```

```json
{
  "arguments": [
    "tuple",
    "0",
    "PyLong_FromLong(box->mLevel)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-372439c4a0890d0eb0b01761"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-372439c4a0890d0eb0b01761`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3422">Original source, line 3422</a>

Enclosing declaration: [Ballpark::PyGetBallBoxKeys](Thunkers.cpp.md#s-ca4b607ac0f5e673f0755952)

```cpp
PyTuple_SET_ITEM(tuple, 1, PyLong_FromLongLong(box->mKey.ix))
```

```json
{
  "arguments": [
    "tuple",
    "1",
    "PyLong_FromLongLong(box->mKey.ix)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-e1f99dc6b028a5a8da74eab7"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-e1f99dc6b028a5a8da74eab7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3423">Original source, line 3423</a>

Enclosing declaration: [Ballpark::PyGetBallBoxKeys](Thunkers.cpp.md#s-ca4b607ac0f5e673f0755952)

```cpp
PyTuple_SET_ITEM(tuple, 2, PyLong_FromLongLong(box->mKey.iy))
```

```json
{
  "arguments": [
    "tuple",
    "2",
    "PyLong_FromLongLong(box->mKey.iy)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-96e0bdd844de987622998c52"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-96e0bdd844de987622998c52`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3424">Original source, line 3424</a>

Enclosing declaration: [Ballpark::PyGetBallBoxKeys](Thunkers.cpp.md#s-ca4b607ac0f5e673f0755952)

```cpp
PyTuple_SET_ITEM(tuple, 3, PyLong_FromLongLong(box->mKey.iz))
```

```json
{
  "arguments": [
    "tuple",
    "3",
    "PyLong_FromLongLong(box->mKey.iz)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-113432f0dd9d5bf92b0a636b"></a>

## Py\_DECREF

**macro\_use** · `s-113432f0dd9d5bf92b0a636b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3426">Original source, line 3426</a>

Enclosing declaration: [Ballpark::PyGetBallBoxKeys](Thunkers.cpp.md#s-ca4b607ac0f5e673f0755952)

```cpp
Py_DECREF(tuple)
```

```json
{
  "arguments": [
    "tuple"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-ed353ef134c61a09673c5caf"></a>

## Ballpark::PyGetBoxChildren

**method** · `s-ed353ef134c61a09673c5caf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3432">Original source, line 3432</a>

```cpp
PyObject* Ballpark::PyGetBoxChildren(
	PyObject* args
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-03d1f93a8b7b2d3ef07116ca"></a>

## args

**parameter** · `s-03d1f93a8b7b2d3ef07116ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3433">Original source, line 3433</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-f9bdd60fcc8cd3d0b17cd430"></a>

## level

**local** · `s-f9bdd60fcc8cd3d0b17cd430`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3436">Original source, line 3436</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
int level;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-11d795e60638df72a8875c1c"></a>

## ix

**local** · `s-11d795e60638df72a8875c1c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3437">Original source, line 3437</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
int64_t ix, iy, iz;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-b7a2daf43515e152eaa19de3"></a>

## iy

**local** · `s-b7a2daf43515e152eaa19de3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3437">Original source, line 3437</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
int64_t ix, iy, iz;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-bba31f1c647bb3cb75b97df8"></a>

## iz

**local** · `s-bba31f1c647bb3cb75b97df8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3437">Original source, line 3437</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
int64_t ix, iy, iz;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-a259337f659d3d397d1a26ae"></a>

## childBoxList

**local** · `s-a259337f659d3d397d1a26ae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3447">Original source, line 3447</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyObject* childBoxList = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-7100fdce37d1f0a313dab81c"></a>

## childBallList

**local** · `s-7100fdce37d1f0a313dab81c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3448">Original source, line 3448</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyObject* childBallList = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-e402258be037ab7157179698"></a>

## childStaticCollidableList

**local** · `s-e402258be037ab7157179698`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3449">Original source, line 3449</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyObject* childStaticCollidableList = PyList_New(0);
```

```json
{
  "initializer": "PyList_New(0)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-b358f6a47ceaaef9cb092148"></a>

## parentBox

**local** · `s-b358f6a47ceaaef9cb092148`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3451">Original source, line 3451</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
Box* parentBox = mPartition->CheckBox(ix, iy, iz, level);
```

```json
{
  "initializer": "mPartition->CheckBox(ix, iy, iz, level)",
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-8ae203169e62e58b9186ee62"></a>

## it\_boxes

**local** · `s-8ae203169e62e58b9186ee62`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3454">Original source, line 3454</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
SortedSetOfBoxes::iterator it_boxes;
```

```json
{
  "role": "declaration",
  "type": "SortedSetOfBoxes::iterator"
}
```

<a id="s-d926ce1a53be92f45abaa71d"></a>

## childBox

**local** · `s-d926ce1a53be92f45abaa71d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3455">Original source, line 3455</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
Box* childBox;
```

```json
{
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-b73d76a2dc8a64b61c7568e6"></a>

## tuple

**local** · `s-b73d76a2dc8a64b61c7568e6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3460">Original source, line 3460</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyObject *tuple = PyTuple_New(4);
```

```json
{
  "initializer": "PyTuple_New(4)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-c769929d02cd305e289ee1a5"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-c769929d02cd305e289ee1a5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3461">Original source, line 3461</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyTuple_SET_ITEM(tuple, 0, PyLong_FromLong(childBox->mLevel))
```

```json
{
  "arguments": [
    "tuple",
    "0",
    "PyLong_FromLong(childBox->mLevel)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-3422c16541fe39abe4b23946"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-3422c16541fe39abe4b23946`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3462">Original source, line 3462</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyTuple_SET_ITEM(tuple, 1, PyLong_FromLongLong(childBox->mKey.ix))
```

```json
{
  "arguments": [
    "tuple",
    "1",
    "PyLong_FromLongLong(childBox->mKey.ix)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-2e0fbb89f823a293bdc18d45"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-2e0fbb89f823a293bdc18d45`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3463">Original source, line 3463</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyTuple_SET_ITEM(tuple, 2, PyLong_FromLongLong(childBox->mKey.iy))
```

```json
{
  "arguments": [
    "tuple",
    "2",
    "PyLong_FromLongLong(childBox->mKey.iy)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-7f8a48edab2b44f07732f201"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-7f8a48edab2b44f07732f201`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3464">Original source, line 3464</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyTuple_SET_ITEM(tuple, 3, PyLong_FromLongLong(childBox->mKey.iz))
```

```json
{
  "arguments": [
    "tuple",
    "3",
    "PyLong_FromLongLong(childBox->mKey.iz)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-fa57d3edd5cf755e9890e9d3"></a>

## Py\_DECREF

**macro\_use** · `s-fa57d3edd5cf755e9890e9d3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3466">Original source, line 3466</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
Py_DECREF(tuple)
```

```json
{
  "arguments": [
    "tuple"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-3ecb1f091ecaa79ccdf7fbfd"></a>

## it\_balls

**local** · `s-3ecb1f091ecaa79ccdf7fbfd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3469">Original source, line 3469</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
SortedSetOfBalls::iterator it_balls;
```

```json
{
  "role": "declaration",
  "type": "SortedSetOfBalls::iterator"
}
```

<a id="s-20ca14d8ce795949b54bf07e"></a>

## ball

**local** · `s-20ca14d8ce795949b54bf07e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3470">Original source, line 3470</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
Ball* ball;
```

```json
{
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-0ea14965a4b981dacc2ed940"></a>

## val

**local** · `s-0ea14965a4b981dacc2ed940`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3475">Original source, line 3475</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyObject *val = PyLong_FromLongLong(ball->mId);
```

```json
{
  "initializer": "PyLong_FromLongLong(ball->mId)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-73ac36596e79d190ed9273d6"></a>

## Py\_DECREF

**macro\_use** · `s-73ac36596e79d190ed9273d6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3477">Original source, line 3477</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
Py_DECREF(val)
```

```json
{
  "arguments": [
    "val"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-cc8c73e9fba5a888eadd0cef"></a>

## it\_staticCollidables

**local** · `s-cc8c73e9fba5a888eadd0cef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3480">Original source, line 3480</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
SortedSetOfStaticCollidables::iterator it_staticCollidables;
```

```json
{
  "role": "declaration",
  "type": "SortedSetOfStaticCollidables::iterator"
}
```

<a id="s-ccbe352c67d4433d5deab9de"></a>

## staticCollidable

**local** · `s-ccbe352c67d4433d5deab9de`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3481">Original source, line 3481</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
StaticCollidable* staticCollidable;
```

```json
{
  "role": "declaration",
  "type": "StaticCollidable"
}
```

<a id="s-84406b12fabfd0170afafb51"></a>

## tuple

**local** · `s-84406b12fabfd0170afafb51`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3486">Original source, line 3486</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyObject *tuple = PyTuple_New(2);
```

```json
{
  "initializer": "PyTuple_New(2)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-f5a7da22cb049f5de8114a36"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-f5a7da22cb049f5de8114a36`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3487">Original source, line 3487</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyTuple_SET_ITEM(tuple, 0, PyLong_FromLongLong(staticCollidable->mId))
```

```json
{
  "arguments": [
    "tuple",
    "0",
    "PyLong_FromLongLong(staticCollidable->mId)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-835bd5fb9a33a9dc5512f44c"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-835bd5fb9a33a9dc5512f44c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3488">Original source, line 3488</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyTuple_SET_ITEM(tuple, 1, PyLong_FromLongLong(staticCollidable->mParentBallId))
```

```json
{
  "arguments": [
    "tuple",
    "1",
    "PyLong_FromLongLong(staticCollidable->mParentBallId)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-f1ee7261f098f5fc6b9f9806"></a>

## Py\_DECREF

**macro\_use** · `s-f1ee7261f098f5fc6b9f9806`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3490">Original source, line 3490</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
Py_DECREF(tuple)
```

```json
{
  "arguments": [
    "tuple"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-19bfa41bb40db4200b9bef9c"></a>

## ret

**local** · `s-19bfa41bb40db4200b9bef9c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3494">Original source, line 3494</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyObject *ret = PyTuple_New(3);
```

```json
{
  "initializer": "PyTuple_New(3)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-1d1b240d3dd9af7748bfd6c0"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-1d1b240d3dd9af7748bfd6c0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3495">Original source, line 3495</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyTuple_SET_ITEM(ret, 0, childBoxList)
```

```json
{
  "arguments": [
    "ret",
    "0",
    "childBoxList"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-04703e23641270d06d6a260b"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-04703e23641270d06d6a260b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3496">Original source, line 3496</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyTuple_SET_ITEM(ret, 1, childBallList)
```

```json
{
  "arguments": [
    "ret",
    "1",
    "childBallList"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-1d306e48eb73a5248b926849"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-1d306e48eb73a5248b926849`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3497">Original source, line 3497</a>

Enclosing declaration: [Ballpark::PyGetBoxChildren](Thunkers.cpp.md#s-ed353ef134c61a09673c5caf)

```cpp
PyTuple_SET_ITEM(ret, 2, childStaticCollidableList)
```

```json
{
  "arguments": [
    "ret",
    "2",
    "childStaticCollidableList"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-e0f4927580522690090db08a"></a>

## Ballpark::PyGetBoxKey

**method** · `s-e0f4927580522690090db08a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3501">Original source, line 3501</a>

```cpp
PyObject* Ballpark::PyGetBoxKey(
    PyObject* args
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-129af9d28a724a442ed8212b"></a>

## args

**parameter** · `s-129af9d28a724a442ed8212b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3502">Original source, line 3502</a>

Enclosing declaration: [Ballpark::PyGetBoxKey](Thunkers.cpp.md#s-e0f4927580522690090db08a)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-4a0db434224d9e5b3692935c"></a>

## pos

**local** · `s-4a0db434224d9e5b3692935c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3505">Original source, line 3505</a>

Enclosing declaration: [Ballpark::PyGetBoxKey](Thunkers.cpp.md#s-e0f4927580522690090db08a)

```cpp
Vector3d pos;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-2d94f01b986a278636df7bae"></a>

## level

**local** · `s-2d94f01b986a278636df7bae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3506">Original source, line 3506</a>

Enclosing declaration: [Ballpark::PyGetBoxKey](Thunkers.cpp.md#s-e0f4927580522690090db08a)

```cpp
int level;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-10a936b80faff35045a80cbf"></a>

## ix

**local** · `s-10a936b80faff35045a80cbf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3522">Original source, line 3522</a>

Enclosing declaration: [Ballpark::PyGetBoxKey](Thunkers.cpp.md#s-e0f4927580522690090db08a)

```cpp
int64_t ix, iy, iz;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-f6064183a9744529a7f08739"></a>

## iy

**local** · `s-f6064183a9744529a7f08739`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3522">Original source, line 3522</a>

Enclosing declaration: [Ballpark::PyGetBoxKey](Thunkers.cpp.md#s-e0f4927580522690090db08a)

```cpp
int64_t ix, iy, iz;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-5cb69e9c0659c771a87d362b"></a>

## iz

**local** · `s-5cb69e9c0659c771a87d362b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3522">Original source, line 3522</a>

Enclosing declaration: [Ballpark::PyGetBoxKey](Thunkers.cpp.md#s-e0f4927580522690090db08a)

```cpp
int64_t ix, iy, iz;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-0ecc9698ed23786518b661eb"></a>

## ret

**local** · `s-0ecc9698ed23786518b661eb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3525">Original source, line 3525</a>

Enclosing declaration: [Ballpark::PyGetBoxKey](Thunkers.cpp.md#s-e0f4927580522690090db08a)

```cpp
PyObject *ret = PyTuple_New(3);
```

```json
{
  "initializer": "PyTuple_New(3)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-9486d2dd08b13472e88fe7e0"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-9486d2dd08b13472e88fe7e0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3526">Original source, line 3526</a>

Enclosing declaration: [Ballpark::PyGetBoxKey](Thunkers.cpp.md#s-e0f4927580522690090db08a)

```cpp
PyTuple_SET_ITEM(ret, 0, PyLong_FromLongLong(ix))
```

```json
{
  "arguments": [
    "ret",
    "0",
    "PyLong_FromLongLong(ix)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-cd77b30175d184e84eaf2d8d"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-cd77b30175d184e84eaf2d8d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3527">Original source, line 3527</a>

Enclosing declaration: [Ballpark::PyGetBoxKey](Thunkers.cpp.md#s-e0f4927580522690090db08a)

```cpp
PyTuple_SET_ITEM(ret, 1, PyLong_FromLongLong(iy))
```

```json
{
  "arguments": [
    "ret",
    "1",
    "PyLong_FromLongLong(iy)"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-0c7a52b2cf077bbc533cd78c"></a>

## PyTuple\_SET\_ITEM

**macro\_use** · `s-0c7a52b2cf077bbc533cd78c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Thunkers.cpp#L3528">Original source, line 3528</a>

Enclosing declaration: [Ballpark::PyGetBoxKey](Thunkers.cpp.md#s-e0f4927580522690090db08a)

```cpp
PyTuple_SET_ITEM(ret, 2, PyLong_FromLongLong(iz))
```

```json
{
  "arguments": [
    "ret",
    "2",
    "PyLong_FromLongLong(iz)"
  ],
  "resolution": "external_candidate"
}
```
