# src/StaticCollidable.h

Source SHA-256: `a295866dc809a2237f41de304b270ab79d78f733ba4ca498735616d8c9ee7e84`

[Catalog](../../index.md)

<a id="s-ce01ee084c35fa45a328a0df"></a>

## \_STATIC\_COLLIDABLE\_H\_

**macro\_definition** · `s-ce01ee084c35fa45a328a0df`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L4">Original source, line 4</a>

```cpp
#define _STATIC_COLLIDABLE_H_
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-3fe0608d8b385a92ea25c2a5"></a>

## "Box.h"

**include** · `s-3fe0608d8b385a92ea25c2a5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L6">Original source, line 6</a>

```cpp
#include "Box.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-6b1ab7431d98ceb16a8bbe65"></a>

## "Partitionable.h"

**include** · `s-6b1ab7431d98ceb16a8bbe65`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L7">Original source, line 7</a>

```cpp
#include "Partitionable.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-03afe1301ab74cbab5c720df"></a>

## StaticCollidable

**class** · `s-03afe1301ab74cbab5c720df`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L10">Original source, line 10</a>

```cpp
class StaticCollidable : public Partitionable
```

```json
{
  "bases": [
    ": public Partitionable"
  ],
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-01da8062825f0377b690c0a9"></a>

## StaticCollidable

**constructor** · `s-01da8062825f0377b690c0a9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L13">Original source, line 13</a>

Enclosing declaration: [StaticCollidable](StaticCollidable.h.md#s-03afe1301ab74cbab5c720df)

```cpp
StaticCollidable();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration"
}
```

<a id="s-7a4e5ef30ddf09fd5e770181"></a>

## GetCenter

**method** · `s-7a4e5ef30ddf09fd5e770181`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L14">Original source, line 14</a>

Enclosing declaration: [StaticCollidable](StaticCollidable.h.md#s-03afe1301ab74cbab5c720df)

```cpp
virtual Vector3d GetCenter() = 0;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "qualifiers": [
    "virtual"
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-6f57e68d6743026211447233"></a>

## CollideWithBall

**method** · `s-6f57e68d6743026211447233`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L15">Original source, line 15</a>

Enclosing declaration: [StaticCollidable](StaticCollidable.h.md#s-03afe1301ab74cbab5c720df)

```cpp
virtual void CollideWithBall(Ball* ball) = 0;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "parameters": [
    {
      "default": "",
      "name": "ball",
      "spelling": "Ball* ball",
      "type": "Ball*"
    }
  ],
  "qualifiers": [
    "virtual"
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-abdafed5e840f0426504e072"></a>

## ball

**parameter** · `s-abdafed5e840f0426504e072`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L15">Original source, line 15</a>

Enclosing declaration: [StaticCollidable::CollideWithBall](StaticCollidable.h.md#s-6f57e68d6743026211447233)

```cpp
Ball* ball
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Ball"
}
```

<a id="s-4925f37df9fb38e4ce7b448d"></a>

## CheckCollision

**method** · `s-4925f37df9fb38e4ce7b448d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L28">Original source, line 28</a>

Enclosing declaration: [StaticCollidable](StaticCollidable.h.md#s-03afe1301ab74cbab5c720df)

```cpp
virtual bool CheckCollision(const Vector3d &p0, const Vector3d &p1, float radius, Vector3d& normal, double& timeOfImpact) = 0;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "parameters": [
    {
      "default": "",
      "name": "p0",
      "spelling": "const Vector3d &p0",
      "type": "const Vector3d &"
    },
    {
      "default": "",
      "name": "p1",
      "spelling": "const Vector3d &p1",
      "type": "const Vector3d &"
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
    "virtual"
  ],
  "role": "declaration",
  "type": "bool"
}
```

```text
// -------------------------------------------
```

```text
// Description:
```

```text
//    Checks for collision with a ball. Calculates time of impact and normal if collision exists.
```

```text
// Arguments:
```

```text
//    p0 - location of the ball at the start of the time step.
```

```text
//    p1 - location of the ball at the end of the time step if no collision occurs.
```

```text
//    radius - radius of the ball
```

```text
//    normal (out) - A normal vector pointing in the direction of the collision impact.
```

```text
//    timeOfImpact (out) - The time of impact in the range between 0.0 and 1.0 as a fraction of the time step.
```

```text
// Return Value:
```

```text
//    True if collision takes place, false otherwise.
```

```text
// -------------------------------------------
```

<a id="s-6b97222c672acd656a660a57"></a>

## p0

**parameter** · `s-6b97222c672acd656a660a57`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L28">Original source, line 28</a>

Enclosing declaration: [StaticCollidable::CheckCollision](StaticCollidable.h.md#s-4925f37df9fb38e4ce7b448d)

```cpp
const Vector3d &p0
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-ffd35160429625144b3b852e"></a>

## p1

**parameter** · `s-ffd35160429625144b3b852e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L28">Original source, line 28</a>

Enclosing declaration: [StaticCollidable::CheckCollision](StaticCollidable.h.md#s-4925f37df9fb38e4ce7b448d)

```cpp
const Vector3d &p1
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-471e5c8753bd4b5c96407ed5"></a>

## radius

**parameter** · `s-471e5c8753bd4b5c96407ed5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L28">Original source, line 28</a>

Enclosing declaration: [StaticCollidable::CheckCollision](StaticCollidable.h.md#s-4925f37df9fb38e4ce7b448d)

```cpp
float radius
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "float"
}
```

<a id="s-6e2682abf4ece659c384562c"></a>

## normal

**parameter** · `s-6e2682abf4ece659c384562c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L28">Original source, line 28</a>

Enclosing declaration: [StaticCollidable::CheckCollision](StaticCollidable.h.md#s-4925f37df9fb38e4ce7b448d)

```cpp
Vector3d& normal
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-6c69bcd70ce4a4b0a99246a2"></a>

## timeOfImpact

**parameter** · `s-6c69bcd70ce4a4b0a99246a2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L28">Original source, line 28</a>

Enclosing declaration: [StaticCollidable::CheckCollision](StaticCollidable.h.md#s-4925f37df9fb38e4ce7b448d)

```cpp
double& timeOfImpact
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-f929cfb8a0fe6b416d5d53db"></a>

## ClearBoxes

**method** · `s-f929cfb8a0fe6b416d5d53db`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L30">Original source, line 30</a>

Enclosing declaration: [StaticCollidable](StaticCollidable.h.md#s-03afe1301ab74cbab5c720df)

```cpp
void ClearBoxes();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-91c3b3c427b24a941b620cd4"></a>

## DeleteFromBoxes

**method** · `s-91c3b3c427b24a941b620cd4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L31">Original source, line 31</a>

Enclosing declaration: [StaticCollidable](StaticCollidable.h.md#s-03afe1301ab74cbab5c720df)

```cpp
void DeleteFromBoxes();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-af4adc8368466e90d8f6fdf1"></a>

## InsertInBox

**method** · `s-af4adc8368466e90d8f6fdf1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L32">Original source, line 32</a>

Enclosing declaration: [StaticCollidable](StaticCollidable.h.md#s-03afe1301ab74cbab5c720df)

```cpp
void InsertInBox(Box *box);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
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

<a id="s-892a5bf1c1f514de04e45a6e"></a>

## box

**parameter** · `s-892a5bf1c1f514de04e45a6e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L32">Original source, line 32</a>

Enclosing declaration: [StaticCollidable::InsertInBox](StaticCollidable.h.md#s-af4adc8368466e90d8f6fdf1)

```cpp
Box *box
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-2a593ba3821e574c3bca8f74"></a>

## GetBoundingRadius

**method** · `s-2a593ba3821e574c3bca8f74`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L34">Original source, line 34</a>

Enclosing declaration: [StaticCollidable](StaticCollidable.h.md#s-03afe1301ab74cbab5c720df)

```cpp
virtual float GetBoundingRadius() = 0;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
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

<a id="s-8c89e846b217ca782b96349c"></a>

## SetBoxActive

**method** · `s-8c89e846b217ca782b96349c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L35">Original source, line 35</a>

Enclosing declaration: [StaticCollidable](StaticCollidable.h.md#s-03afe1301ab74cbab5c720df)

```cpp
void SetBoxActive(int boxId, bool isActive){};
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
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
  "role": "declaration",
  "type": "void"
}
```

```text
// Static objects don't make a box active.
```

<a id="s-2a0a2ea3d1a1b89e79e732b3"></a>

## boxId

**parameter** · `s-2a0a2ea3d1a1b89e79e732b3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L35">Original source, line 35</a>

Enclosing declaration: [StaticCollidable::SetBoxActive](StaticCollidable.h.md#s-8c89e846b217ca782b96349c)

```cpp
int boxId
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int"
}
```

<a id="s-101dc57da50101f05ebbc8a0"></a>

## isActive

**parameter** · `s-101dc57da50101f05ebbc8a0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L35">Original source, line 35</a>

Enclosing declaration: [StaticCollidable::SetBoxActive](StaticCollidable.h.md#s-8c89e846b217ca782b96349c)

```cpp
bool isActive
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "bool"
}
```

<a id="s-ae923e29d756de871125952c"></a>

## GetInflatedRadius

**method** · `s-ae923e29d756de871125952c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L37">Original source, line 37</a>

Enclosing declaration: [StaticCollidable](StaticCollidable.h.md#s-03afe1301ab74cbab5c720df)

```cpp
double GetInflatedRadius(double dt);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "dt",
      "spelling": "double dt",
      "type": "double"
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-a777bfc41321e48000bd9292"></a>

## dt

**parameter** · `s-a777bfc41321e48000bd9292`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L37">Original source, line 37</a>

Enclosing declaration: [StaticCollidable::GetInflatedRadius](StaticCollidable.h.md#s-ae923e29d756de871125952c)

```cpp
double dt
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-32a1e758f9b9698b4c5c2028"></a>

## mParentBallId

**field** · `s-32a1e758f9b9698b4c5c2028`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StaticCollidable.h#L42">Original source, line 42</a>

Enclosing declaration: [StaticCollidable](StaticCollidable.h.md#s-03afe1301ab74cbab5c720df)

```cpp
ID mParentBallId;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _STATIC_COLLIDABLE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "ID"
}
```

```text
// When mId is local to the server/client (ie for negative ID cases such as mini-capsules) it will not be consistent across clients.
```

```text
// We track the parent's ID (which IS consistent) so that we can ensure equal sorting order for all clients.
```

```text
// (Within a single ball, its mini capsules/boxes are always sent in a consistent order)
```
