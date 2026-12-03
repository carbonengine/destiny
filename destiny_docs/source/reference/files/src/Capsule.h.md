# src/Capsule.h

Source SHA-256: `42295c4d67f46395a3aeae761e735183e7c368e881b78e0e9373cf20e7267df1`

[Catalog](../../index.md)

<a id="s-55f3633b9d200c07b763ef57"></a>

## \_CAPSULE\_H\_

**macro\_definition** · `s-55f3633b9d200c07b763ef57`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L4">Original source, line 4</a>

```cpp
#define _CAPSULE_H_
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-663757ea389b1fd1c07f7dae"></a>

## "Ball.h"

**include** · `s-663757ea389b1fd1c07f7dae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L6">Original source, line 6</a>

```cpp
#include "Ball.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-c7c364a0acbf82ff82c96c1d"></a>

## "Ballpark.h"

**include** · `s-c7c364a0acbf82ff82c96c1d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L7">Original source, line 7</a>

```cpp
#include "Ballpark.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-20e0386435d0b16da38b26d9"></a>

## "Collision.h"

**include** · `s-20e0386435d0b16da38b26d9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L8">Original source, line 8</a>

```cpp
#include "Collision.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-4499814063c2b15a72b4c81c"></a>

## "StaticCollidable.h"

**include** · `s-4499814063c2b15a72b4c81c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L9">Original source, line 9</a>

```cpp
#include "StaticCollidable.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-f347bb4a842ae5e227cbc194"></a>

## Capsule

**class** · `s-f347bb4a842ae5e227cbc194`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L11">Original source, line 11</a>

```cpp
BLUE_CLASS( Capsule ) : public IRoot, public StaticCollidable
```

```json
{
  "bases": [
    ": public IRoot, public StaticCollidable"
  ],
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "BLUE_CLASS"
}
```

<a id="s-e8fd7dc19c5e88e956696c7d"></a>

## BLUE\_CLASS

**macro\_use** · `s-e8fd7dc19c5e88e956696c7d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L11">Original source, line 11</a>

Enclosing declaration: [Capsule](Capsule.h.md#s-f347bb4a842ae5e227cbc194)

```cpp
BLUE_CLASS( Capsule )
```

```json
{
  "arguments": [
    "Capsule"
  ],
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-992c17d236eae6ce1a1667ff"></a>

## EXPOSE\_TO\_BLUE

**macro\_use** · `s-992c17d236eae6ce1a1667ff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L14">Original source, line 14</a>

Enclosing declaration: [Capsule](Capsule.h.md#s-f347bb4a842ae5e227cbc194)

```cpp
EXPOSE_TO_BLUE()
```

```json
{
  "arguments": [
    ""
  ],
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-34b666addecdef51cf4dd3f4"></a>

## Initialize

**method** · `s-34b666addecdef51cf4dd3f4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L15">Original source, line 15</a>

Enclosing declaration: [Capsule](Capsule.h.md#s-f347bb4a842ae5e227cbc194)

```cpp
void Initialize(ID theID, ID parentObjectId, double ax, double ay, double az, double bx, double by, double bz, float radius);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "theID",
      "spelling": "ID theID",
      "type": "ID"
    },
    {
      "default": "",
      "name": "parentObjectId",
      "spelling": "ID parentObjectId",
      "type": "ID"
    },
    {
      "default": "",
      "name": "ax",
      "spelling": "double ax",
      "type": "double"
    },
    {
      "default": "",
      "name": "ay",
      "spelling": "double ay",
      "type": "double"
    },
    {
      "default": "",
      "name": "az",
      "spelling": "double az",
      "type": "double"
    },
    {
      "default": "",
      "name": "bx",
      "spelling": "double bx",
      "type": "double"
    },
    {
      "default": "",
      "name": "by",
      "spelling": "double by",
      "type": "double"
    },
    {
      "default": "",
      "name": "bz",
      "spelling": "double bz",
      "type": "double"
    },
    {
      "default": "",
      "name": "radius",
      "spelling": "float radius",
      "type": "float"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-97e3f3fa90b0a856fadba6f3"></a>

## theID

**parameter** · `s-97e3f3fa90b0a856fadba6f3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L15">Original source, line 15</a>

Enclosing declaration: [Capsule::Initialize](Capsule.h.md#s-34b666addecdef51cf4dd3f4)

```cpp
ID theID
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "ID"
}
```

<a id="s-13f770e423f9b7381af66603"></a>

## parentObjectId

**parameter** · `s-13f770e423f9b7381af66603`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L15">Original source, line 15</a>

Enclosing declaration: [Capsule::Initialize](Capsule.h.md#s-34b666addecdef51cf4dd3f4)

```cpp
ID parentObjectId
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "ID"
}
```

<a id="s-2d94ad0efaf61a0a0575dc74"></a>

## ax

**parameter** · `s-2d94ad0efaf61a0a0575dc74`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L15">Original source, line 15</a>

Enclosing declaration: [Capsule::Initialize](Capsule.h.md#s-34b666addecdef51cf4dd3f4)

```cpp
double ax
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-6e70837a869eca44f516b688"></a>

## ay

**parameter** · `s-6e70837a869eca44f516b688`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L15">Original source, line 15</a>

Enclosing declaration: [Capsule::Initialize](Capsule.h.md#s-34b666addecdef51cf4dd3f4)

```cpp
double ay
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-c8784846ad706945915ea996"></a>

## az

**parameter** · `s-c8784846ad706945915ea996`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L15">Original source, line 15</a>

Enclosing declaration: [Capsule::Initialize](Capsule.h.md#s-34b666addecdef51cf4dd3f4)

```cpp
double az
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-6eeac385d088bbeba24db4ec"></a>

## bx

**parameter** · `s-6eeac385d088bbeba24db4ec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L15">Original source, line 15</a>

Enclosing declaration: [Capsule::Initialize](Capsule.h.md#s-34b666addecdef51cf4dd3f4)

```cpp
double bx
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-1c87dbf35175f631d8588a00"></a>

## by

**parameter** · `s-1c87dbf35175f631d8588a00`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L15">Original source, line 15</a>

Enclosing declaration: [Capsule::Initialize](Capsule.h.md#s-34b666addecdef51cf4dd3f4)

```cpp
double by
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-24964c8b39a92f259675851f"></a>

## bz

**parameter** · `s-24964c8b39a92f259675851f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L15">Original source, line 15</a>

Enclosing declaration: [Capsule::Initialize](Capsule.h.md#s-34b666addecdef51cf4dd3f4)

```cpp
double bz
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-ffc00e0ac373f1f295fa8b8f"></a>

## radius

**parameter** · `s-ffc00e0ac373f1f295fa8b8f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L15">Original source, line 15</a>

Enclosing declaration: [Capsule::Initialize](Capsule.h.md#s-34b666addecdef51cf4dd3f4)

```cpp
float radius
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "float"
}
```

<a id="s-68d4d57a09257431a6d2043f"></a>

## GetBoundingRadius

**method** · `s-68d4d57a09257431a6d2043f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L18">Original source, line 18</a>

Enclosing declaration: [Capsule](Capsule.h.md#s-f347bb4a842ae5e227cbc194)

```cpp
float GetBoundingRadius() override;
```

```json
{
  "access": "public",
  "callable_suffix": "override",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "override"
  ],
  "role": "declaration",
  "type": "float"
}
```

```text
//StaticCollidable abstract functions
```

<a id="s-781dca93fa8b865a546bb3c4"></a>

## GetCenter

**method** · `s-781dca93fa8b865a546bb3c4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L19">Original source, line 19</a>

Enclosing declaration: [Capsule](Capsule.h.md#s-f347bb4a842ae5e227cbc194)

```cpp
Vector3d GetCenter() override;
```

```json
{
  "access": "public",
  "callable_suffix": "override",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "override"
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-52f14cd4acce813d9c903085"></a>

## CollideWithBall

**method** · `s-52f14cd4acce813d9c903085`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L20">Original source, line 20</a>

Enclosing declaration: [Capsule](Capsule.h.md#s-f347bb4a842ae5e227cbc194)

```cpp
void CollideWithBall(Ball* ball) override;
```

```json
{
  "access": "public",
  "callable_suffix": "override",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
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
    }
  ],
  "qualifiers": [
    "override"
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-f9c3152d69573ca301da5d0b"></a>

## ball

**parameter** · `s-f9c3152d69573ca301da5d0b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L20">Original source, line 20</a>

Enclosing declaration: [Capsule::CollideWithBall](Capsule.h.md#s-52f14cd4acce813d9c903085)

```cpp
Ball* ball
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Ball"
}
```

<a id="s-4dca4967ab3a7daba8407b40"></a>

## CheckCollision

**method** · `s-4dca4967ab3a7daba8407b40`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L21">Original source, line 21</a>

Enclosing declaration: [Capsule](Capsule.h.md#s-f347bb4a842ae5e227cbc194)

```cpp
bool CheckCollision(const Vector3d& p0, const Vector3d& p1, float radius, Vector3d& normal, double& timeOfImpact) override;
```

```json
{
  "access": "public",
  "callable_suffix": "override",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "p0",
      "spelling": "const Vector3d& p0",
      "type": "const Vector3d&"
    },
    {
      "default": "",
      "name": "p1",
      "spelling": "const Vector3d& p1",
      "type": "const Vector3d&"
    },
    {
      "default": "",
      "name": "radius",
      "spelling": "float radius",
      "type": "float"
    },
    {
      "default": "",
      "name": "normal",
      "spelling": "Vector3d& normal",
      "type": "Vector3d&"
    },
    {
      "default": "",
      "name": "timeOfImpact",
      "spelling": "double& timeOfImpact",
      "type": "double&"
    }
  ],
  "qualifiers": [
    "override"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-54b4795ff1cff5e280574def"></a>

## p0

**parameter** · `s-54b4795ff1cff5e280574def`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L21">Original source, line 21</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.h.md#s-4dca4967ab3a7daba8407b40)

```cpp
const Vector3d& p0
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-a5e5c1f3b39991092a32d691"></a>

## p1

**parameter** · `s-a5e5c1f3b39991092a32d691`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L21">Original source, line 21</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.h.md#s-4dca4967ab3a7daba8407b40)

```cpp
const Vector3d& p1
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-c904f413b3daeb7d6f0fec3b"></a>

## radius

**parameter** · `s-c904f413b3daeb7d6f0fec3b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L21">Original source, line 21</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.h.md#s-4dca4967ab3a7daba8407b40)

```cpp
float radius
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "float"
}
```

<a id="s-edb44003c286dbf669d82965"></a>

## normal

**parameter** · `s-edb44003c286dbf669d82965`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L21">Original source, line 21</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.h.md#s-4dca4967ab3a7daba8407b40)

```cpp
Vector3d& normal
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-b0f81172887e8e7239ca7a9b"></a>

## timeOfImpact

**parameter** · `s-b0f81172887e8e7239ca7a9b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L21">Original source, line 21</a>

Enclosing declaration: [Capsule::CheckCollision](Capsule.h.md#s-4dca4967ab3a7daba8407b40)

```cpp
double& timeOfImpact
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-cc6328996af55411ea48682e"></a>

## InsertInBoxes

**method** · `s-cc6328996af55411ea48682e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L22">Original source, line 22</a>

Enclosing declaration: [Capsule](Capsule.h.md#s-f347bb4a842ae5e227cbc194)

```cpp
void InsertInBoxes(Box* box1, Box* top, long newBubbleId) override;
```

```json
{
  "access": "public",
  "callable_suffix": "override",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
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
    "override"
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-bb1c63b9a5f8a6322f418095"></a>

## box1

**parameter** · `s-bb1c63b9a5f8a6322f418095`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L22">Original source, line 22</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.h.md#s-cc6328996af55411ea48682e)

```cpp
Box* box1
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-f711e18aa4719a0a3a2e9e07"></a>

## top

**parameter** · `s-f711e18aa4719a0a3a2e9e07`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L22">Original source, line 22</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.h.md#s-cc6328996af55411ea48682e)

```cpp
Box* top
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-a4cb0ea62ebe29741b04c4d6"></a>

## newBubbleId

**parameter** · `s-a4cb0ea62ebe29741b04c4d6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L22">Original source, line 22</a>

Enclosing declaration: [Capsule::InsertInBoxes](Capsule.h.md#s-cc6328996af55411ea48682e)

```cpp
long newBubbleId
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "long"
}
```

<a id="s-eb364217086ded75593a1c23"></a>

## ReactToCollision

**method** · `s-eb364217086ded75593a1c23`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L25">Original source, line 25</a>

Enclosing declaration: [Capsule](Capsule.h.md#s-f347bb4a842ae5e227cbc194)

```cpp
void ReactToCollision(Ball* ball, Vector3d& ballPosition, Vector3d& ballVelocity, double m1, Vector3d& normal, double timeOfImpact);
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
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
      "name": "ballPosition",
      "spelling": "Vector3d& ballPosition",
      "type": "Vector3d&"
    },
    {
      "default": "",
      "name": "ballVelocity",
      "spelling": "Vector3d& ballVelocity",
      "type": "Vector3d&"
    },
    {
      "default": "",
      "name": "m1",
      "spelling": "double m1",
      "type": "double"
    },
    {
      "default": "",
      "name": "normal",
      "spelling": "Vector3d& normal",
      "type": "Vector3d&"
    },
    {
      "default": "",
      "name": "timeOfImpact",
      "spelling": "double timeOfImpact",
      "type": "double"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-ffb0ef6368ed26d753970b65"></a>

## ball

**parameter** · `s-ffb0ef6368ed26d753970b65`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L25">Original source, line 25</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.h.md#s-eb364217086ded75593a1c23)

```cpp
Ball* ball
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Ball"
}
```

<a id="s-bc2b9cbae3df469d2d894ce7"></a>

## ballPosition

**parameter** · `s-bc2b9cbae3df469d2d894ce7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L25">Original source, line 25</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.h.md#s-eb364217086ded75593a1c23)

```cpp
Vector3d& ballPosition
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-a8044addee84b8f79fdbac41"></a>

## ballVelocity

**parameter** · `s-a8044addee84b8f79fdbac41`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L25">Original source, line 25</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.h.md#s-eb364217086ded75593a1c23)

```cpp
Vector3d& ballVelocity
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-8fa7f50330ce4c3d91dcd4ed"></a>

## m1

**parameter** · `s-8fa7f50330ce4c3d91dcd4ed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L25">Original source, line 25</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.h.md#s-eb364217086ded75593a1c23)

```cpp
double m1
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-64a6b573169a9f98f054099c"></a>

## normal

**parameter** · `s-64a6b573169a9f98f054099c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L25">Original source, line 25</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.h.md#s-eb364217086ded75593a1c23)

```cpp
Vector3d& normal
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-fdae5a9fa2721bcf51b6492b"></a>

## timeOfImpact

**parameter** · `s-fdae5a9fa2721bcf51b6492b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L25">Original source, line 25</a>

Enclosing declaration: [Capsule::ReactToCollision](Capsule.h.md#s-eb364217086ded75593a1c23)

```cpp
double timeOfImpact
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-029f621ac2bd18761942d6fc"></a>

## HandleCollisionNonIteratively

**method** · `s-029f621ac2bd18761942d6fc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L26">Original source, line 26</a>

Enclosing declaration: [Capsule](Capsule.h.md#s-f347bb4a842ae5e227cbc194)

```cpp
void HandleCollisionNonIteratively(Ball* ball, Vector3d startPos, Vector3d endPos, double mass, Vector3d velocity);
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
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
      "name": "startPos",
      "spelling": "Vector3d startPos",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "endPos",
      "spelling": "Vector3d endPos",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "mass",
      "spelling": "double mass",
      "type": "double"
    },
    {
      "default": "",
      "name": "velocity",
      "spelling": "Vector3d velocity",
      "type": "Vector3d"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-454f3fbd4b6f01743421c7c5"></a>

## ball

**parameter** · `s-454f3fbd4b6f01743421c7c5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L26">Original source, line 26</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.h.md#s-029f621ac2bd18761942d6fc)

```cpp
Ball* ball
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Ball"
}
```

<a id="s-0f13a4966da2200e21e57792"></a>

## startPos

**parameter** · `s-0f13a4966da2200e21e57792`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L26">Original source, line 26</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.h.md#s-029f621ac2bd18761942d6fc)

```cpp
Vector3d startPos
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-c47eb6c6df312ec7785afe05"></a>

## endPos

**parameter** · `s-c47eb6c6df312ec7785afe05`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L26">Original source, line 26</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.h.md#s-029f621ac2bd18761942d6fc)

```cpp
Vector3d endPos
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-8980a406bf7dc806c5da0877"></a>

## mass

**parameter** · `s-8980a406bf7dc806c5da0877`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L26">Original source, line 26</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.h.md#s-029f621ac2bd18761942d6fc)

```cpp
double mass
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-b086abc06e9260b582c6365a"></a>

## velocity

**parameter** · `s-b086abc06e9260b582c6365a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L26">Original source, line 26</a>

Enclosing declaration: [Capsule::HandleCollisionNonIteratively](Capsule.h.md#s-029f621ac2bd18761942d6fc)

```cpp
Vector3d velocity
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-dc9268c0ed91fa4ad62e7ac5"></a>

## mHemisphereA

**field** · `s-dc9268c0ed91fa4ad62e7ac5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L27">Original source, line 27</a>

Enclosing declaration: [Capsule](Capsule.h.md#s-f347bb4a842ae5e227cbc194)

```cpp
Vector3d mHemisphereA;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-a83d5c263e244deb57a2c501"></a>

## mHemisphereB

**field** · `s-a83d5c263e244deb57a2c501`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L28">Original source, line 28</a>

Enclosing declaration: [Capsule](Capsule.h.md#s-f347bb4a842ae5e227cbc194)

```cpp
Vector3d mHemisphereB;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-4d28d6c876a98e6c4105017f"></a>

## mRadius

**field** · `s-4d28d6c876a98e6c4105017f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L29">Original source, line 29</a>

Enclosing declaration: [Capsule](Capsule.h.md#s-f347bb4a842ae5e227cbc194)

```cpp
float mRadius;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "float"
}
```

<a id="s-4958fc6bfade7ba2c99e9d9c"></a>

## mAB

**field** · `s-4958fc6bfade7ba2c99e9d9c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L30">Original source, line 30</a>

Enclosing declaration: [Capsule](Capsule.h.md#s-f347bb4a842ae5e227cbc194)

```cpp
Vector3d mAB;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-60a96ab0960b280918d06b28"></a>

## TYPEDEF\_BLUECLASS

**macro\_use** · `s-60a96ab0960b280918d06b28`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Capsule.h#L32">Original source, line 32</a>

```cpp
TYPEDEF_BLUECLASS( Capsule )
```

```json
{
  "arguments": [
    "Capsule"
  ],
  "conditions": [
    {
      "directive": "#ifndef _CAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```
