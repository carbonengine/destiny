# src/Collision.h

Source SHA-256: `6ccc852b58dc3558d5a64b24383ed559b1b5008b1e92e434d2b993d2961f5679`

[Catalog](../../index.md)

<a id="s-cc401267533320f75ea80353"></a>

## \_COLLISION\_H\_

**macro\_definition** · `s-cc401267533320f75ea80353`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L4">Original source, line 4</a>

```cpp
#define _COLLISION_H_
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-271f82fe09cee6c155386ec5"></a>

## "Plane.h"

**include** · `s-271f82fe09cee6c155386ec5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L6">Original source, line 6</a>

```cpp
#include "Plane.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-b746fb13c12cf207f460a852"></a>

## "Triangle.h"

**include** · `s-b746fb13c12cf207f460a852`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L7">Original source, line 7</a>

```cpp
#include "Triangle.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-39cbf62ede8e02fc4091ac1a"></a>

## GetPointOnBallThatFirstIntersectsPlane

**function** · `s-39cbf62ede8e02fc4091ac1a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L9">Original source, line 9</a>

```cpp
Vector3d GetPointOnBallThatFirstIntersectsPlane(Vector3d ballPos, double ballRadius, Vector3d planeNormal);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "ballPos",
      "spelling": "Vector3d ballPos",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "ballRadius",
      "spelling": "double ballRadius",
      "type": "double"
    },
    {
      "default": "",
      "name": "planeNormal",
      "spelling": "Vector3d planeNormal",
      "type": "Vector3d"
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-723e875b16368bf2453f1012"></a>

## ballPos

**parameter** · `s-723e875b16368bf2453f1012`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L9">Original source, line 9</a>

Enclosing declaration: [GetPointOnBallThatFirstIntersectsPlane](Collision.h.md#s-39cbf62ede8e02fc4091ac1a)

```cpp
Vector3d ballPos
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-7a295c5b6c5612f990f60d21"></a>

## ballRadius

**parameter** · `s-7a295c5b6c5612f990f60d21`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L9">Original source, line 9</a>

Enclosing declaration: [GetPointOnBallThatFirstIntersectsPlane](Collision.h.md#s-39cbf62ede8e02fc4091ac1a)

```cpp
double ballRadius
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-4696d09d2a2243f383e5fa36"></a>

## planeNormal

**parameter** · `s-4696d09d2a2243f383e5fa36`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L9">Original source, line 9</a>

Enclosing declaration: [GetPointOnBallThatFirstIntersectsPlane](Collision.h.md#s-39cbf62ede8e02fc4091ac1a)

```cpp
Vector3d planeNormal
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-e6bef793d8c731a19b0a9acd"></a>

## IntersectSegmentPlane

**function** · `s-e6bef793d8c731a19b0a9acd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L10">Original source, line 10</a>

```cpp
bool IntersectSegmentPlane(Vector3d p0, Vector3d p1, Planed plane, Vector3d & collisionPoint, double & collisionTime);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "p0",
      "spelling": "Vector3d p0",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "p1",
      "spelling": "Vector3d p1",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "plane",
      "spelling": "Planed plane",
      "type": "Planed"
    },
    {
      "default": "",
      "name": "collisionPoint",
      "spelling": "Vector3d & collisionPoint",
      "type": "Vector3d &"
    },
    {
      "default": "",
      "name": "collisionTime",
      "spelling": "double & collisionTime",
      "type": "double &"
    }
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-7a194319172d9f13941bb1f3"></a>

## p0

**parameter** · `s-7a194319172d9f13941bb1f3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L10">Original source, line 10</a>

Enclosing declaration: [IntersectSegmentPlane](Collision.h.md#s-e6bef793d8c731a19b0a9acd)

```cpp
Vector3d p0
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-6fac07635fbaad87b4c99ab7"></a>

## p1

**parameter** · `s-6fac07635fbaad87b4c99ab7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L10">Original source, line 10</a>

Enclosing declaration: [IntersectSegmentPlane](Collision.h.md#s-e6bef793d8c731a19b0a9acd)

```cpp
Vector3d p1
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-92be831825084e2ba16a2d0d"></a>

## plane

**parameter** · `s-92be831825084e2ba16a2d0d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L10">Original source, line 10</a>

Enclosing declaration: [IntersectSegmentPlane](Collision.h.md#s-e6bef793d8c731a19b0a9acd)

```cpp
Planed plane
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Planed"
}
```

<a id="s-b94ebddb0fec7167fa546b92"></a>

## collisionPoint

**parameter** · `s-b94ebddb0fec7167fa546b92`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L10">Original source, line 10</a>

Enclosing declaration: [IntersectSegmentPlane](Collision.h.md#s-e6bef793d8c731a19b0a9acd)

```cpp
Vector3d & collisionPoint
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-898277bd823d8818baaf3077"></a>

## collisionTime

**parameter** · `s-898277bd823d8818baaf3077`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L10">Original source, line 10</a>

Enclosing declaration: [IntersectSegmentPlane](Collision.h.md#s-e6bef793d8c731a19b0a9acd)

```cpp
double & collisionTime
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-085ef28c91c263d1f5e52785"></a>

## IntersectSegmentSphere

**function** · `s-085ef28c91c263d1f5e52785`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L11">Original source, line 11</a>

```cpp
bool IntersectSegmentSphere(Vector3d p0, Vector3d p1, Vector3d spherePos, double sphereRad, Vector3d & collisionPoint, double & collisionTime);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "p0",
      "spelling": "Vector3d p0",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "p1",
      "spelling": "Vector3d p1",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "spherePos",
      "spelling": "Vector3d spherePos",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "sphereRad",
      "spelling": "double sphereRad",
      "type": "double"
    },
    {
      "default": "",
      "name": "collisionPoint",
      "spelling": "Vector3d & collisionPoint",
      "type": "Vector3d &"
    },
    {
      "default": "",
      "name": "collisionTime",
      "spelling": "double & collisionTime",
      "type": "double &"
    }
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-f47f444793ba1a61005d01dc"></a>

## p0

**parameter** · `s-f47f444793ba1a61005d01dc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L11">Original source, line 11</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.h.md#s-085ef28c91c263d1f5e52785)

```cpp
Vector3d p0
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-c3e4104012d8a89a6ade490b"></a>

## p1

**parameter** · `s-c3e4104012d8a89a6ade490b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L11">Original source, line 11</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.h.md#s-085ef28c91c263d1f5e52785)

```cpp
Vector3d p1
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-e882de4e285c18f325423522"></a>

## spherePos

**parameter** · `s-e882de4e285c18f325423522`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L11">Original source, line 11</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.h.md#s-085ef28c91c263d1f5e52785)

```cpp
Vector3d spherePos
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-2e363bc1fbb3e164e1a5b01e"></a>

## sphereRad

**parameter** · `s-2e363bc1fbb3e164e1a5b01e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L11">Original source, line 11</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.h.md#s-085ef28c91c263d1f5e52785)

```cpp
double sphereRad
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-4e1d818f1fb5975b589f215c"></a>

## collisionPoint

**parameter** · `s-4e1d818f1fb5975b589f215c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L11">Original source, line 11</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.h.md#s-085ef28c91c263d1f5e52785)

```cpp
Vector3d & collisionPoint
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-d5a07153b48854b1ab9eff2d"></a>

## collisionTime

**parameter** · `s-d5a07153b48854b1ab9eff2d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L11">Original source, line 11</a>

Enclosing declaration: [IntersectSegmentSphere](Collision.h.md#s-085ef28c91c263d1f5e52785)

```cpp
double & collisionTime
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-63c028a2b65e9a2fa5c28cb6"></a>

## IntersectSphereTriangle

**function** · `s-63c028a2b65e9a2fa5c28cb6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L12">Original source, line 12</a>

```cpp
bool IntersectSphereTriangle(Vector3d spherePosition, double sphereRadius, Vector3d sphereVelocity, Triangle triangle, Vector3d & collisionPoint, double & collisionTime, Vector3d& normal);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "spherePosition",
      "spelling": "Vector3d spherePosition",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "sphereRadius",
      "spelling": "double sphereRadius",
      "type": "double"
    },
    {
      "default": "",
      "name": "sphereVelocity",
      "spelling": "Vector3d sphereVelocity",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "triangle",
      "spelling": "Triangle triangle",
      "type": "Triangle"
    },
    {
      "default": "",
      "name": "collisionPoint",
      "spelling": "Vector3d & collisionPoint",
      "type": "Vector3d &"
    },
    {
      "default": "",
      "name": "collisionTime",
      "spelling": "double & collisionTime",
      "type": "double &"
    },
    {
      "default": "",
      "name": "normal",
      "spelling": "Vector3d& normal",
      "type": "Vector3d&"
    }
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-2839c24223c93970dbbb375b"></a>

## spherePosition

**parameter** · `s-2839c24223c93970dbbb375b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L12">Original source, line 12</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.h.md#s-63c028a2b65e9a2fa5c28cb6)

```cpp
Vector3d spherePosition
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-37cedeb7fdc953d487ac88d5"></a>

## sphereRadius

**parameter** · `s-37cedeb7fdc953d487ac88d5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L12">Original source, line 12</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.h.md#s-63c028a2b65e9a2fa5c28cb6)

```cpp
double sphereRadius
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-9d81649f84ead805676768c4"></a>

## sphereVelocity

**parameter** · `s-9d81649f84ead805676768c4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L12">Original source, line 12</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.h.md#s-63c028a2b65e9a2fa5c28cb6)

```cpp
Vector3d sphereVelocity
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-7565cf9885a2040575285d12"></a>

## triangle

**parameter** · `s-7565cf9885a2040575285d12`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L12">Original source, line 12</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.h.md#s-63c028a2b65e9a2fa5c28cb6)

```cpp
Triangle triangle
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Triangle"
}
```

<a id="s-c45669d7900bcbcd4fc5f511"></a>

## collisionPoint

**parameter** · `s-c45669d7900bcbcd4fc5f511`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L12">Original source, line 12</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.h.md#s-63c028a2b65e9a2fa5c28cb6)

```cpp
Vector3d & collisionPoint
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-0c21761ebb90495acad74527"></a>

## collisionTime

**parameter** · `s-0c21761ebb90495acad74527`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L12">Original source, line 12</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.h.md#s-63c028a2b65e9a2fa5c28cb6)

```cpp
double & collisionTime
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-18263ffc4d01d36e27ac03f9"></a>

## normal

**parameter** · `s-18263ffc4d01d36e27ac03f9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L12">Original source, line 12</a>

Enclosing declaration: [IntersectSphereTriangle](Collision.h.md#s-63c028a2b65e9a2fa5c28cb6)

```cpp
Vector3d& normal
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-5739e2d57be79d5e124bcc81"></a>

## Quadratic

**function** · `s-5739e2d57be79d5e124bcc81`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L30">Original source, line 30</a>

```cpp
bool Quadratic(double& v1, double& v2, double a, double b, double c);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "v1",
      "spelling": "double& v1",
      "type": "double&"
    },
    {
      "default": "",
      "name": "v2",
      "spelling": "double& v2",
      "type": "double&"
    },
    {
      "default": "",
      "name": "a",
      "spelling": "double a",
      "type": "double"
    },
    {
      "default": "",
      "name": "b",
      "spelling": "double b",
      "type": "double"
    },
    {
      "default": "",
      "name": "c",
      "spelling": "double c",
      "type": "double"
    }
  ],
  "role": "declaration",
  "type": "bool"
}
```

```text
// -------------------------------------------------------------
```

```text
// Description:
```

```text
//   Finds two solutions (roots) of a quadratic equation using
```

```text
//   the quadradric formula a*x**2 + b*x + c == 0
```

```text
//   https://en.wikipedia.org/wiki/Quadratic_formula
```

```text
//   The roots represent the values at which the parabola
```

```text
//   defined by the equation crosses the X axis.
```

```text
// Arguments:
```

```text
//   v1 (out) - The first solution
```

```text
//   v2 (out) - The second solution
```

```text
//   a - The a (quadratic) component of the quadratic equation
```

```text
//   b - The b (linear) component of the quadratic equation
```

```text
//   c - The c (constant) component of the quadratic equation
```

```text
// Return Value:
```

```text
//   True if solutions are found.
```

```text
// -------------------------------------------------------------
```

<a id="s-bd3440d7e2b27d14822f156a"></a>

## v1

**parameter** · `s-bd3440d7e2b27d14822f156a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L30">Original source, line 30</a>

Enclosing declaration: [Quadratic](Collision.h.md#s-5739e2d57be79d5e124bcc81)

```cpp
double& v1
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-e2a3a709e1d356fae61137e2"></a>

## v2

**parameter** · `s-e2a3a709e1d356fae61137e2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L30">Original source, line 30</a>

Enclosing declaration: [Quadratic](Collision.h.md#s-5739e2d57be79d5e124bcc81)

```cpp
double& v2
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-cd1b32544654f6065feabf86"></a>

## a

**parameter** · `s-cd1b32544654f6065feabf86`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L30">Original source, line 30</a>

Enclosing declaration: [Quadratic](Collision.h.md#s-5739e2d57be79d5e124bcc81)

```cpp
double a
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-73bda1e0fa1f2fdc52646bd9"></a>

## b

**parameter** · `s-73bda1e0fa1f2fdc52646bd9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L30">Original source, line 30</a>

Enclosing declaration: [Quadratic](Collision.h.md#s-5739e2d57be79d5e124bcc81)

```cpp
double b
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-9e76b0856fd17c088709a51a"></a>

## c

**parameter** · `s-9e76b0856fd17c088709a51a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L30">Original source, line 30</a>

Enclosing declaration: [Quadratic](Collision.h.md#s-5739e2d57be79d5e124bcc81)

```cpp
double c
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-a149ea40b34f6bd23635475a"></a>

## CollideTwoSpheres

**function** · `s-a149ea40b34f6bd23635475a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L44">Original source, line 44</a>

```cpp
double CollideTwoSpheres(const Vector3d& p0, const Vector3d& p1, const Vector3d& q0, const Vector3d& q1, const double collRadius);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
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
      "name": "q0",
      "spelling": "const Vector3d& q0",
      "type": "const Vector3d&"
    },
    {
      "default": "",
      "name": "q1",
      "spelling": "const Vector3d& q1",
      "type": "const Vector3d&"
    },
    {
      "default": "",
      "name": "collRadius",
      "spelling": "const double collRadius",
      "type": "const double"
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

```text
// -------------------------------------------------------------
```

```text
// Description:
```

```text
//   Finds the time of collision between two spheres p and q
```

```text
// Arguments:
```

```text
//   p0 - The location of sphere p at the start of the tick
```

```text
//   p1 - The location of sphere p at the end of the tick
```

```text
//   q0 - The location of sphere q at the start of the tick
```

```text
//   q1 - The location of sphere q at the end of the tick
```

```text
//   collRadius - The combined radius of the two spheres
```

```text
// Return Value:
```

```text
//   The point in time during the time interval at which
```

```text
//   collision occurs, or -1.0 if there is no collision
```

```text
// -------------------------------------------------------------
```

<a id="s-6df6f87e590f285933bc6647"></a>

## p0

**parameter** · `s-6df6f87e590f285933bc6647`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L44">Original source, line 44</a>

Enclosing declaration: [CollideTwoSpheres](Collision.h.md#s-a149ea40b34f6bd23635475a)

```cpp
const Vector3d& p0
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-5aa83e4da8fc100bd6231940"></a>

## p1

**parameter** · `s-5aa83e4da8fc100bd6231940`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L44">Original source, line 44</a>

Enclosing declaration: [CollideTwoSpheres](Collision.h.md#s-a149ea40b34f6bd23635475a)

```cpp
const Vector3d& p1
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-2c9181a7f4e9ed5008253599"></a>

## q0

**parameter** · `s-2c9181a7f4e9ed5008253599`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L44">Original source, line 44</a>

Enclosing declaration: [CollideTwoSpheres](Collision.h.md#s-a149ea40b34f6bd23635475a)

```cpp
const Vector3d& q0
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-063edd1a52b16795f48c6940"></a>

## q1

**parameter** · `s-063edd1a52b16795f48c6940`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L44">Original source, line 44</a>

Enclosing declaration: [CollideTwoSpheres](Collision.h.md#s-a149ea40b34f6bd23635475a)

```cpp
const Vector3d& q1
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-05e63c16729c44afba000f80"></a>

## collRadius

**parameter** · `s-05e63c16729c44afba000f80`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Collision.h#L44">Original source, line 44</a>

Enclosing declaration: [CollideTwoSpheres](Collision.h.md#s-a149ea40b34f6bd23635475a)

```cpp
const double collRadius
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _COLLISION_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```
