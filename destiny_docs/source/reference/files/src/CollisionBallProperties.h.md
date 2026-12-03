# src/CollisionBallProperties.h

Source SHA-256: `3dac15d8d5999e10b4df0ed0c8c098170eb188ba9037805b1b2cdf27bd5790d2`

[Catalog](../../index.md)

<a id="s-15e09b8ba108d57516e86fa8"></a>

## once

**directive** · `s-15e09b8ba108d57516e86fa8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L3">Original source, line 3</a>

```cpp
#pragma once
```

```text
// Copyright © 2023 CCP ehf.
```

<a id="s-e120cb095202837a97fc0154"></a>

## "CollisionStructures.h"

**include** · `s-e120cb095202837a97fc0154`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L5">Original source, line 5</a>

```cpp
#include "CollisionStructures.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ]
}
```

<a id="s-7609471c46f5a56e088d7f91"></a>

## "Ball.h"

**include** · `s-7609471c46f5a56e088d7f91`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L6">Original source, line 6</a>

```cpp
#include "Ball.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ]
}
```

<a id="s-16abe492d06342ebad4b07be"></a>

## CollisionBallProperties

**class** · `s-16abe492d06342ebad4b07be`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L12">Original source, line 12</a>

```cpp
class CollisionBallProperties
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

```text
// To save CPU cycles, cache the dynamical information for each ball
```

```text
// through the entire checks.  This information is anyway calculated
```

```text
// later in the Evolve call to update the information.  Keep track of
```

```text
// all collisions.
```

<a id="s-629bea019c54013e15117e50"></a>

## m\_fuzzyDelta

**field** · `s-629bea019c54013e15117e50`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L16">Original source, line 16</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
const double m_fuzzyDelta;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "double"
}
```

```text
// The fudge factor we use when comparing times.
```

<a id="s-abae73a32bd3692d44a62c8c"></a>

## m\_ball

**field** · `s-abae73a32bd3692d44a62c8c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L19">Original source, line 19</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
Ball* m_ball;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Ball"
}
```

```text
// We need to know what we are working with
```

<a id="s-1f274df67a2985a3598da9f7"></a>

## m\_locations

**field** · `s-1f274df67a2985a3598da9f7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L25">Original source, line 25</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
std::vector<BallLocation> m_locations;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::vector<BallLocation>"
}
```

```text
// Stores ball locations for at least t=0 and t=dt.
```

```text
// Stored in order, pre-allocated memory for the maximum number of iterations.
```

```text
// Any addition of an impact invalidates later location, so having it in order
```

```text
// is perfectly fine.
```

<a id="s-b71207430b43a09b39ef9746"></a>

## m\_maxTime

**field** · `s-b71207430b43a09b39ef9746`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L28">Original source, line 28</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
double m_maxTime;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

```text
// This is the maximum time allowed.  Set when initialized.
```

<a id="s-f2485238d29dc3f32594a633"></a>

## m\_tStart

**field** · `s-f2485238d29dc3f32594a633`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L31">Original source, line 31</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
double m_tStart, m_tEnd;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

```text
// Keep track of times to check for new collisions
```

<a id="s-455fd2a0f859a1beea5f5a36"></a>

## m\_tEnd

**field** · `s-455fd2a0f859a1beea5f5a36`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L31">Original source, line 31</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
double m_tStart, m_tEnd;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

```text
// Keep track of times to check for new collisions
```

<a id="s-39f3e3686784b2a5ce628b10"></a>

## m\_tau

**field** · `s-39f3e3686784b2a5ce628b10`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L34">Original source, line 34</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
float m_tau;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "float"
}
```

```text
// Pre-calculate for convenience
```

<a id="s-a76f759d9a9ac2fd2add916f"></a>

## CollisionBallProperties

**constructor** · `s-a76f759d9a9ac2fd2add916f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L37">Original source, line 37</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
CollisionBallProperties();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration"
}
```

```text
// Default initialization of the variables
```

<a id="s-d80eb51565c0a6f98fb06694"></a>

## Initialize

**method** · `s-d80eb51565c0a6f98fb06694`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L41">Original source, line 41</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
void Initialize( Ball* ball, double t_end );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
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
      "name": "t_end",
      "spelling": "double t_end",
      "type": "double"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

```text
// Invalidates all data and calculates the locations for t=0 and t=t_end
```

```text
// t_end should be the end of the timestep, which is stored for later reference.
```

<a id="s-4372f3e85e3437c2e817da46"></a>

## ball

**parameter** · `s-4372f3e85e3437c2e817da46`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L41">Original source, line 41</a>

Enclosing declaration: [CollisionBallProperties::Initialize](CollisionBallProperties.h.md#s-d80eb51565c0a6f98fb06694)

```cpp
Ball* ball
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Ball"
}
```

<a id="s-d4a2ecf1a7c643ad2b5026d7"></a>

## t\_end

**parameter** · `s-d4a2ecf1a7c643ad2b5026d7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L41">Original source, line 41</a>

Enclosing declaration: [CollisionBallProperties::Initialize](CollisionBallProperties.h.md#s-d80eb51565c0a6f98fb06694)

```cpp
double t_end
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-d52481c0b32d818a79fea9d5"></a>

## AddImpact

**method** · `s-d52481c0b32d818a79fea9d5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L48">Original source, line 48</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
std::vector<std::pair<double, ID>> AddImpact( const CollisionImpact& impact );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "impact",
      "spelling": "const CollisionImpact& impact",
      "type": "const CollisionImpact&"
    }
  ],
  "role": "declaration",
  "type": "std::vector<std::pair<double, ID>>"
}
```

```text
// Adds the impact to the current structure.
```

```text
// Invalidates any later impacts and sets the index to this impact as
```

```text
// the latest index.
```

```text
// Returns times and IDs of the colliders of any removed impact that must be
```

```text
// checked for free balls.
```

<a id="s-909a376e5999069d9a58f44a"></a>

## impact

**parameter** · `s-909a376e5999069d9a58f44a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L48">Original source, line 48</a>

Enclosing declaration: [CollisionBallProperties::AddImpact](CollisionBallProperties.h.md#s-d52481c0b32d818a79fea9d5)

```cpp
const CollisionImpact& impact
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "CollisionImpact"
}
```

<a id="s-29dd5fd2be9fa5574ed56e63"></a>

## RemoveImpact

**method** · `s-29dd5fd2be9fa5574ed56e63`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L53">Original source, line 53</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
std::vector<std::pair<double, ID>> RemoveImpact( double time, ID collider );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "time",
      "spelling": "double time",
      "type": "double"
    },
    {
      "default": "",
      "name": "collider",
      "spelling": "ID collider",
      "type": "ID"
    }
  ],
  "role": "declaration",
  "type": "std::vector<std::pair<double, ID>>"
}
```

```text
// Removes the impact from the structure.  Needed for when
```

```text
// collision with another free ball is invalidated.
```

```text
// Returns IDs and times to colliders of any other impact removed.
```

<a id="s-ed81da3effc1ee33aa80cf16"></a>

## time

**parameter** · `s-ed81da3effc1ee33aa80cf16`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L53">Original source, line 53</a>

Enclosing declaration: [CollisionBallProperties::RemoveImpact](CollisionBallProperties.h.md#s-29dd5fd2be9fa5574ed56e63)

```cpp
double time
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-c1152c46bad1f2b9a4da1035"></a>

## collider

**parameter** · `s-c1152c46bad1f2b9a4da1035`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L53">Original source, line 53</a>

Enclosing declaration: [CollisionBallProperties::RemoveImpact](CollisionBallProperties.h.md#s-29dd5fd2be9fa5574ed56e63)

```cpp
ID collider
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "ID"
}
```

<a id="s-b29f0c687b0005ea7bf47ed3"></a>

## CalculateEnd

**method** · `s-b29f0c687b0005ea7bf47ed3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L58">Original source, line 58</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
void CalculateEnd();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

```text
// This is entended to be used to update the calculations at dt, given in the initialization.
```

```text
// Adds one location at m_maxTime, assuming it is larger then the current
```

```text
// last point.  Updates index_to_last to point to this
```

<a id="s-e9a9fce3d711cc0b6e19e38d"></a>

## IgnoreCollision

**method** · `s-e9a9fce3d711cc0b6e19e38d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L62">Original source, line 62</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
bool IgnoreCollision( ID colliderID, double timeOfImpact );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "colliderID",
      "spelling": "ID colliderID",
      "type": "ID"
    },
    {
      "default": "",
      "name": "timeOfImpact",
      "spelling": "double timeOfImpact",
      "type": "double"
    }
  ],
  "role": "declaration",
  "type": "bool"
}
```

```text
// Returns true if colliderID is already involved in collisions within fuzzy delta
```

```text
// Time of impact is fraction in last step from locations[-2] to locations[-1]
```

<a id="s-9b3f940c3660e22cfe9fffd9"></a>

## colliderID

**parameter** · `s-9b3f940c3660e22cfe9fffd9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L62">Original source, line 62</a>

Enclosing declaration: [CollisionBallProperties::IgnoreCollision](CollisionBallProperties.h.md#s-e9a9fce3d711cc0b6e19e38d)

```cpp
ID colliderID
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "ID"
}
```

<a id="s-ae5defe9e2a4e67806308efb"></a>

## timeOfImpact

**parameter** · `s-ae5defe9e2a4e67806308efb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L62">Original source, line 62</a>

Enclosing declaration: [CollisionBallProperties::IgnoreCollision](CollisionBallProperties.h.md#s-e9a9fce3d711cc0b6e19e38d)

```cpp
double timeOfImpact
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-89de26d6ce38652483b7ee2d"></a>

## FindLocationsIndex

**method** · `s-89de26d6ce38652483b7ee2d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L68">Original source, line 68</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
size_t FindLocationsIndex( double time );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "time",
      "spelling": "double time",
      "type": "double"
    }
  ],
  "role": "declaration",
  "type": "size_t"
}
```

```text
// Find the index in the locations, given time
```

```text
// The index should point to a place in the location so time falls
```

```text
// in the range [index, index+1), with a fuzzy boundary.
```

```text
// If the index is the last one, it is because it is equal to the last one.
```

<a id="s-9e1f1746434fac253aedc206"></a>

## time

**parameter** · `s-9e1f1746434fac253aedc206`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L68">Original source, line 68</a>

Enclosing declaration: [CollisionBallProperties::FindLocationsIndex](CollisionBallProperties.h.md#s-89de26d6ce38652483b7ee2d)

```cpp
double time
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-b9d009b02ef00d7fe75080aa"></a>

## CalculatePosition

**method** · `s-b9d009b02ef00d7fe75080aa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L71">Original source, line 71</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
void CalculatePosition( Vector3d& position, Vector3d& velocity, double time );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "position",
      "spelling": "Vector3d& position",
      "type": "Vector3d&"
    },
    {
      "default": "",
      "name": "velocity",
      "spelling": "Vector3d& velocity",
      "type": "Vector3d&"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "double time",
      "type": "double"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

```text
// Calculate a position for any time.
```

<a id="s-1fac44827891131e63c3f689"></a>

## position

**parameter** · `s-1fac44827891131e63c3f689`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L71">Original source, line 71</a>

Enclosing declaration: [CollisionBallProperties::CalculatePosition](CollisionBallProperties.h.md#s-b9d009b02ef00d7fe75080aa)

```cpp
Vector3d& position
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-12ddb84854bd95155ec42b86"></a>

## velocity

**parameter** · `s-12ddb84854bd95155ec42b86`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L71">Original source, line 71</a>

Enclosing declaration: [CollisionBallProperties::CalculatePosition](CollisionBallProperties.h.md#s-b9d009b02ef00d7fe75080aa)

```cpp
Vector3d& velocity
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-8027e16f16e1a8b6e897d980"></a>

## time

**parameter** · `s-8027e16f16e1a8b6e897d980`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L71">Original source, line 71</a>

Enclosing declaration: [CollisionBallProperties::CalculatePosition](CollisionBallProperties.h.md#s-b9d009b02ef00d7fe75080aa)

```cpp
double time
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-9239444b1dd2ad2d4bc358f7"></a>

## CalculateRotation

**method** · `s-9239444b1dd2ad2d4bc358f7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L74">Original source, line 74</a>

Enclosing declaration: [CollisionBallProperties](CollisionBallProperties.h.md#s-16abe492d06342ebad4b07be)

```cpp
void CalculateRotation( Quaternion& rotation, Vector3& omega, double time );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "rotation",
      "spelling": "Quaternion& rotation",
      "type": "Quaternion&"
    },
    {
      "default": "",
      "name": "omega",
      "spelling": "Vector3& omega",
      "type": "Vector3&"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "double time",
      "type": "double"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

```text
// Get rotations for any time
```

<a id="s-fcb7dd7ef90b18a510dc46fa"></a>

## rotation

**parameter** · `s-fcb7dd7ef90b18a510dc46fa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L74">Original source, line 74</a>

Enclosing declaration: [CollisionBallProperties::CalculateRotation](CollisionBallProperties.h.md#s-9239444b1dd2ad2d4bc358f7)

```cpp
Quaternion& rotation
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Quaternion"
}
```

<a id="s-e4c465229940f18fd6b25fd6"></a>

## omega

**parameter** · `s-e4c465229940f18fd6b25fd6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L74">Original source, line 74</a>

Enclosing declaration: [CollisionBallProperties::CalculateRotation](CollisionBallProperties.h.md#s-9239444b1dd2ad2d4bc358f7)

```cpp
Vector3& omega
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3"
}
```

<a id="s-a216e5061be85d5212aab9be"></a>

## time

**parameter** · `s-a216e5061be85d5212aab9be`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L74">Original source, line 74</a>

Enclosing declaration: [CollisionBallProperties::CalculateRotation](CollisionBallProperties.h.md#s-9239444b1dd2ad2d4bc358f7)

```cpp
double time
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-20e5a032e0b940b6ac23627f"></a>

## COLLISION\_BALL\_PROPERTIES\_H

**macro\_definition** · `s-20e5a032e0b940b6ac23627f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.h#L77">Original source, line 77</a>

```cpp
#define COLLISION_BALL_PROPERTIES_H
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef COLLISION_BALL_PROPERTIES_H",
      "line": 4,
      "previous_branches": []
    }
  ]
}
```
