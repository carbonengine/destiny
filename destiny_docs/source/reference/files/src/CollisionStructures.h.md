# src/CollisionStructures.h

Source SHA-256: `cd6b5985a1b40dd4749fe6a321a4d7cbe1fcc37bb7b8ba2db39da2bd4dd80a26`

[Catalog](../../index.md)

<a id="s-7f97ea35da8a25bd31084b94"></a>

## once

**directive** · `s-7f97ea35da8a25bd31084b94`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L3">Original source, line 3</a>

```cpp
#pragma once
```

```text
// Copyright © 2023 CCP ehf.
```

<a id="s-486e9d48dcd255e3da632955"></a>

## COLLISION\_STRUCTURES\_H

**macro\_definition** · `s-486e9d48dcd255e3da632955`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L5">Original source, line 5</a>

```cpp
#define COLLISION_STRUCTURES_H
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ]
}
```

<a id="s-6d17b48fc03d8dd06796355b"></a>

## "Partitionable.h"

**include** · `s-6d17b48fc03d8dd06796355b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L8">Original source, line 8</a>

```cpp
#include "Partitionable.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ]
}
```

<a id="s-dcd80f7df65d1c0efb3e64f9"></a>

## CollisionImpact

**struct** · `s-dcd80f7df65d1c0efb3e64f9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L11">Original source, line 11</a>

```cpp
struct CollisionImpact
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "struct_specifier"
}
```

```text
// This is for convenience to pass into the CollisionBallProperties
```

<a id="s-b6daf4e20d4aabc1bcab8e6d"></a>

## timeOfImpact

**field** · `s-b6daf4e20d4aabc1bcab8e6d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L13">Original source, line 13</a>

Enclosing declaration: [CollisionImpact](CollisionStructures.h.md#s-dcd80f7df65d1c0efb3e64f9)

```cpp
double timeOfImpact;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-495286f4752d63399d2202d5"></a>

## collider

**field** · `s-495286f4752d63399d2202d5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L14">Original source, line 14</a>

Enclosing declaration: [CollisionImpact](CollisionStructures.h.md#s-dcd80f7df65d1c0efb3e64f9)

```cpp
ID collider;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-471c3e63e659339f095dfbd3"></a>

## velocityChange

**field** · `s-471c3e63e659339f095dfbd3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L15">Original source, line 15</a>

Enclosing declaration: [CollisionImpact](CollisionStructures.h.md#s-dcd80f7df65d1c0efb3e64f9)

```cpp
Vector3d velocityChange;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-42527cfa2858cba3fcc19c58"></a>

## angularVelocityChange

**field** · `s-42527cfa2858cba3fcc19c58`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L16">Original source, line 16</a>

Enclosing declaration: [CollisionImpact](CollisionStructures.h.md#s-dcd80f7df65d1c0efb3e64f9)

```cpp
Vector3 angularVelocityChange;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3"
}
```

<a id="s-a1b3edd3d599553ae6d252ad"></a>

## CollisionItem

**struct** · `s-a1b3edd3d599553ae6d252ad`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L23">Original source, line 23</a>

```cpp
struct CollisionItem
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "struct_specifier"
}
```

```text
// To save CPU cycles, only calculate the impact that happens first for each
```

```text
// ball.  Need only store the time of impact, the normal, the collider, and the
```

```text
// indices to the miniballs involved in the impact.  mbIndex2 is set to -2 if
```

```text
// the collider is static.
```

<a id="s-ec6fe46e445c1c90e3d29bf7"></a>

## timeOfImpact

**field** · `s-ec6fe46e445c1c90e3d29bf7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L25">Original source, line 25</a>

Enclosing declaration: [CollisionItem](CollisionStructures.h.md#s-a1b3edd3d599553ae6d252ad)

```cpp
double timeOfImpact;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

```text
// The time of impact, measure from current new time.
```

<a id="s-c9ea8a0928518db3f5d2ade5"></a>

## normal

**field** · `s-c9ea8a0928518db3f5d2ade5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L26">Original source, line 26</a>

Enclosing declaration: [CollisionItem](CollisionStructures.h.md#s-a1b3edd3d599553ae6d252ad)

```cpp
Vector3d normal;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// This should point towards the current ball, always.
```

<a id="s-c3a12df7dc98fff0bfe92fc2"></a>

## collider

**field** · `s-c3a12df7dc98fff0bfe92fc2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L27">Original source, line 27</a>

Enclosing declaration: [CollisionItem](CollisionStructures.h.md#s-a1b3edd3d599553ae6d252ad)

```cpp
Partitionable* collider;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Partitionable"
}
```

```text
// The item we are colliding with.
```

<a id="s-25bb456479d38ce9ad013e63"></a>

## mbIndex1

**field** · `s-25bb456479d38ce9ad013e63`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L28">Original source, line 28</a>

Enclosing declaration: [CollisionItem](CollisionStructures.h.md#s-a1b3edd3d599553ae6d252ad)

```cpp
int mbIndex1, mbIndex2;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "int"
}
```

```text
// The miniball indices in the collision, second only if colliding with another free ball
```

<a id="s-ba3af3255a14ef5d89e2c29d"></a>

## mbIndex2

**field** · `s-ba3af3255a14ef5d89e2c29d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L28">Original source, line 28</a>

Enclosing declaration: [CollisionItem](CollisionStructures.h.md#s-a1b3edd3d599553ae6d252ad)

```cpp
int mbIndex1, mbIndex2;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "int"
}
```

```text
// The miniball indices in the collision, second only if colliding with another free ball
```

<a id="s-c435b70b061e503373d887c1"></a>

## impact

**field** · `s-c435b70b061e503373d887c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L29">Original source, line 29</a>

Enclosing declaration: [CollisionItem](CollisionStructures.h.md#s-a1b3edd3d599553ae6d252ad)

```cpp
std::unique_ptr<CollisionImpact> impact;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::unique_ptr<CollisionImpact>"
}
```

<a id="s-140d73125235b9b4f43c5a2c"></a>

## CollisionItem

**constructor** · `s-140d73125235b9b4f43c5a2c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L32">Original source, line 32</a>

Enclosing declaration: [CollisionItem](CollisionStructures.h.md#s-a1b3edd3d599553ae6d252ad)

```cpp
CollisionItem();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration"
}
```

```text
// Proper initialization of mbIndex2
```

<a id="s-cd7bd218932bb9697256721c"></a>

## BallLocation

**struct** · `s-cd7bd218932bb9697256721c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L36">Original source, line 36</a>

```cpp
struct BallLocation
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "struct_specifier"
}
```

```text
// Structure for storing information on a single point in the calculation
```

<a id="s-92e8fe77c201058d828b7f7b"></a>

## time

**field** · `s-92e8fe77c201058d828b7f7b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L38">Original source, line 38</a>

Enclosing declaration: [BallLocation](CollisionStructures.h.md#s-cd7bd218932bb9697256721c)

```cpp
double time;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

```text
// The time of the calculation
```

<a id="s-0d4abe41169291e5aa0cbc50"></a>

## collider

**field** · `s-0d4abe41169291e5aa0cbc50`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L39">Original source, line 39</a>

Enclosing declaration: [BallLocation](CollisionStructures.h.md#s-cd7bd218932bb9697256721c)

```cpp
ID collider;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "ID"
}
```

```text
// Set to -1 if there is no collision, applies to start and end only
```

<a id="s-f8613042809f52b924e785c2"></a>

## p

**field** · `s-f8613042809f52b924e785c2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L40">Original source, line 40</a>

Enclosing declaration: [BallLocation](CollisionStructures.h.md#s-cd7bd218932bb9697256721c)

```cpp
Vector3d p, v;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// Position at impact, velocity after impact
```

<a id="s-8f05725d09ae88191b1f5794"></a>

## v

**field** · `s-8f05725d09ae88191b1f5794`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L40">Original source, line 40</a>

Enclosing declaration: [BallLocation](CollisionStructures.h.md#s-cd7bd218932bb9697256721c)

```cpp
Vector3d p, v;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// Position at impact, velocity after impact
```

<a id="s-d1234200e64bfda94919731e"></a>

## omega

**field** · `s-d1234200e64bfda94919731e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L41">Original source, line 41</a>

Enclosing declaration: [BallLocation](CollisionStructures.h.md#s-cd7bd218932bb9697256721c)

```cpp
Vector3 omega;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3"
}
```

```text
// rotational velocity after impact
```

<a id="s-ae241d5c85daf9d20b56617f"></a>

## rot

**field** · `s-ae241d5c85daf9d20b56617f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L42">Original source, line 42</a>

Enclosing declaration: [BallLocation](CollisionStructures.h.md#s-cd7bd218932bb9697256721c)

```cpp
Quaternion rot;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Quaternion"
}
```

```text
// Rotation at impact
```

<a id="s-35c998d98b66d6e26f6dd1c6"></a>

## BallLocation

**constructor** · `s-35c998d98b66d6e26f6dd1c6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.h#L44">Original source, line 44</a>

Enclosing declaration: [BallLocation](CollisionStructures.h.md#s-cd7bd218932bb9697256721c)

```cpp
BallLocation();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef COLLISION_STRUCTURES_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration"
}
```

```text
// Need to set time and collider to default values
```
