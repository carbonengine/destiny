# src/OrientedBox.h

Source SHA-256: `cf9d293a4271f2f83a150643da53a991c6a37ec239399d9cfbf0c3cf631e85df`

[Catalog](../../index.md)

<a id="s-773c75fac11f77ae3ab03c1c"></a>

## \_ORIENTED\_BOX\_H\_

**macro\_definition** · `s-773c75fac11f77ae3ab03c1c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L4">Original source, line 4</a>

```cpp
#define _ORIENTED_BOX_H_
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-adab1ec63164d6f6ae8471a9"></a>

## "Ball.h"

**include** · `s-adab1ec63164d6f6ae8471a9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L6">Original source, line 6</a>

```cpp
#include "Ball.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-21eb331760e43052cfbb7c0b"></a>

## "Ballpark.h"

**include** · `s-21eb331760e43052cfbb7c0b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L7">Original source, line 7</a>

```cpp
#include "Ballpark.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-3789150199d35185c3e612af"></a>

## "StaticCollidable.h"

**include** · `s-3789150199d35185c3e612af`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L8">Original source, line 8</a>

```cpp
#include "StaticCollidable.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-45ad357ddc91a26266b14201"></a>

## "BoxShape.h"

**include** · `s-45ad357ddc91a26266b14201`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L9">Original source, line 9</a>

```cpp
#include "BoxShape.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-8bdf2b885bd38f61a2c0c80d"></a>

## "AABB.h"

**include** · `s-8bdf2b885bd38f61a2c0c80d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L10">Original source, line 10</a>

```cpp
#include "AABB.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-f559c73277fb46ccfcac3dca"></a>

## OrientedBox

**class** · `s-f559c73277fb46ccfcac3dca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L12">Original source, line 12</a>

```cpp
BLUE_CLASS( OrientedBox ) : public IRoot, public StaticCollidable
```

```json
{
  "bases": [
    ": public IRoot, public StaticCollidable"
  ],
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "BLUE_CLASS"
}
```

<a id="s-10f64dc5f422a0da9353110d"></a>

## BLUE\_CLASS

**macro\_use** · `s-10f64dc5f422a0da9353110d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L12">Original source, line 12</a>

Enclosing declaration: [OrientedBox](OrientedBox.h.md#s-f559c73277fb46ccfcac3dca)

```cpp
BLUE_CLASS( OrientedBox )
```

```json
{
  "arguments": [
    "OrientedBox"
  ],
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b81a45198fcebe8e69599a0c"></a>

## EXPOSE\_TO\_BLUE

**macro\_use** · `s-b81a45198fcebe8e69599a0c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L15">Original source, line 15</a>

Enclosing declaration: [OrientedBox](OrientedBox.h.md#s-f559c73277fb46ccfcac3dca)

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
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6d56a902d6e95d6a2e13be9d"></a>

## Initialize

**method** · `s-6d56a902d6e95d6a2e13be9d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L16">Original source, line 16</a>

Enclosing declaration: [OrientedBox](OrientedBox.h.md#s-f559c73277fb46ccfcac3dca)

```cpp
void Initialize(
	    ID theID,
	    ID parentObjectId,
		double c0, double c1, double c2,
		double x0, double x1, double x2,
		double y0, double y1, double y2,
		double z0, double z1, double z2 );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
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
      "name": "c0",
      "spelling": "double c0",
      "type": "double"
    },
    {
      "default": "",
      "name": "c1",
      "spelling": "double c1",
      "type": "double"
    },
    {
      "default": "",
      "name": "c2",
      "spelling": "double c2",
      "type": "double"
    },
    {
      "default": "",
      "name": "x0",
      "spelling": "double x0",
      "type": "double"
    },
    {
      "default": "",
      "name": "x1",
      "spelling": "double x1",
      "type": "double"
    },
    {
      "default": "",
      "name": "x2",
      "spelling": "double x2",
      "type": "double"
    },
    {
      "default": "",
      "name": "y0",
      "spelling": "double y0",
      "type": "double"
    },
    {
      "default": "",
      "name": "y1",
      "spelling": "double y1",
      "type": "double"
    },
    {
      "default": "",
      "name": "y2",
      "spelling": "double y2",
      "type": "double"
    },
    {
      "default": "",
      "name": "z0",
      "spelling": "double z0",
      "type": "double"
    },
    {
      "default": "",
      "name": "z1",
      "spelling": "double z1",
      "type": "double"
    },
    {
      "default": "",
      "name": "z2",
      "spelling": "double z2",
      "type": "double"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-73de00a1ef902a28799c5ca6"></a>

## theID

**parameter** · `s-73de00a1ef902a28799c5ca6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L17">Original source, line 17</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.h.md#s-6d56a902d6e95d6a2e13be9d)

```cpp
ID theID
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "ID"
}
```

<a id="s-04de566578aab1e4525a3229"></a>

## parentObjectId

**parameter** · `s-04de566578aab1e4525a3229`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L18">Original source, line 18</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.h.md#s-6d56a902d6e95d6a2e13be9d)

```cpp
ID parentObjectId
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "ID"
}
```

<a id="s-eebe59e6b0a2afd2556aa014"></a>

## c0

**parameter** · `s-eebe59e6b0a2afd2556aa014`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L19">Original source, line 19</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.h.md#s-6d56a902d6e95d6a2e13be9d)

```cpp
double c0
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-d6d5a50f61e9c5276f0f2b4d"></a>

## c1

**parameter** · `s-d6d5a50f61e9c5276f0f2b4d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L19">Original source, line 19</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.h.md#s-6d56a902d6e95d6a2e13be9d)

```cpp
double c1
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-86d27a7b8d13ade6772a462f"></a>

## c2

**parameter** · `s-86d27a7b8d13ade6772a462f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L19">Original source, line 19</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.h.md#s-6d56a902d6e95d6a2e13be9d)

```cpp
double c2
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-5a16f29dfc97687681ed17df"></a>

## x0

**parameter** · `s-5a16f29dfc97687681ed17df`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L20">Original source, line 20</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.h.md#s-6d56a902d6e95d6a2e13be9d)

```cpp
double x0
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-326452066c5fbee2b7aefb8e"></a>

## x1

**parameter** · `s-326452066c5fbee2b7aefb8e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L20">Original source, line 20</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.h.md#s-6d56a902d6e95d6a2e13be9d)

```cpp
double x1
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-3d50370c4d7a23527b16ad29"></a>

## x2

**parameter** · `s-3d50370c4d7a23527b16ad29`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L20">Original source, line 20</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.h.md#s-6d56a902d6e95d6a2e13be9d)

```cpp
double x2
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-aed92d39767bdafe6c48a65a"></a>

## y0

**parameter** · `s-aed92d39767bdafe6c48a65a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L21">Original source, line 21</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.h.md#s-6d56a902d6e95d6a2e13be9d)

```cpp
double y0
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-3c0ec4d78ddd537b05ff62fd"></a>

## y1

**parameter** · `s-3c0ec4d78ddd537b05ff62fd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L21">Original source, line 21</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.h.md#s-6d56a902d6e95d6a2e13be9d)

```cpp
double y1
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-b4e93ff84786ef59f59d97be"></a>

## y2

**parameter** · `s-b4e93ff84786ef59f59d97be`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L21">Original source, line 21</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.h.md#s-6d56a902d6e95d6a2e13be9d)

```cpp
double y2
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-65ea60e893b7185e0fd81868"></a>

## z0

**parameter** · `s-65ea60e893b7185e0fd81868`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L22">Original source, line 22</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.h.md#s-6d56a902d6e95d6a2e13be9d)

```cpp
double z0
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-291b95c9f493e7ca54173432"></a>

## z1

**parameter** · `s-291b95c9f493e7ca54173432`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L22">Original source, line 22</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.h.md#s-6d56a902d6e95d6a2e13be9d)

```cpp
double z1
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-f9943fa96b0a6352d10f8653"></a>

## z2

**parameter** · `s-f9943fa96b0a6352d10f8653`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L22">Original source, line 22</a>

Enclosing declaration: [OrientedBox::Initialize](OrientedBox.h.md#s-6d56a902d6e95d6a2e13be9d)

```cpp
double z2
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-53ec49046e3dd8f7caa8e0b4"></a>

## GetBoundingRadius

**method** · `s-53ec49046e3dd8f7caa8e0b4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L25">Original source, line 25</a>

Enclosing declaration: [OrientedBox](OrientedBox.h.md#s-f559c73277fb46ccfcac3dca)

```cpp
float GetBoundingRadius() override;
```

```json
{
  "access": "public",
  "callable_suffix": "override",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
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

<a id="s-aad52cc2f125144467c77325"></a>

## GetCenter

**method** · `s-aad52cc2f125144467c77325`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L26">Original source, line 26</a>

Enclosing declaration: [OrientedBox](OrientedBox.h.md#s-f559c73277fb46ccfcac3dca)

```cpp
Vector3d GetCenter() override;
```

```json
{
  "access": "public",
  "callable_suffix": "override",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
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

<a id="s-90497820ca29edccbe79e51b"></a>

## CollideWithBall

**method** · `s-90497820ca29edccbe79e51b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L27">Original source, line 27</a>

Enclosing declaration: [OrientedBox](OrientedBox.h.md#s-f559c73277fb46ccfcac3dca)

```cpp
void CollideWithBall(Ball* ball) override;
```

```json
{
  "access": "public",
  "callable_suffix": "override",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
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

<a id="s-573b3c2556a09e9c9cf0df32"></a>

## ball

**parameter** · `s-573b3c2556a09e9c9cf0df32`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L27">Original source, line 27</a>

Enclosing declaration: [OrientedBox::CollideWithBall](OrientedBox.h.md#s-90497820ca29edccbe79e51b)

```cpp
Ball* ball
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Ball"
}
```

<a id="s-3a843b94af006283984325af"></a>

## CheckCollision

**method** · `s-3a843b94af006283984325af`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L28">Original source, line 28</a>

Enclosing declaration: [OrientedBox](OrientedBox.h.md#s-f559c73277fb46ccfcac3dca)

```cpp
bool CheckCollision(const Vector3d& p0, const Vector3d& p1, float radius, Vector3d& normal, double& timeOfImpact) override;
```

```json
{
  "access": "public",
  "callable_suffix": "override",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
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

<a id="s-db3b1621aecf1e756e55ed03"></a>

## p0

**parameter** · `s-db3b1621aecf1e756e55ed03`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L28">Original source, line 28</a>

Enclosing declaration: [OrientedBox::CheckCollision](OrientedBox.h.md#s-3a843b94af006283984325af)

```cpp
const Vector3d& p0
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-17a0fe1c00f5f081c6a8f859"></a>

## p1

**parameter** · `s-17a0fe1c00f5f081c6a8f859`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L28">Original source, line 28</a>

Enclosing declaration: [OrientedBox::CheckCollision](OrientedBox.h.md#s-3a843b94af006283984325af)

```cpp
const Vector3d& p1
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-488e62d202eeb2dbc43fde98"></a>

## radius

**parameter** · `s-488e62d202eeb2dbc43fde98`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L28">Original source, line 28</a>

Enclosing declaration: [OrientedBox::CheckCollision](OrientedBox.h.md#s-3a843b94af006283984325af)

```cpp
float radius
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "float"
}
```

<a id="s-a48a570c1da0b7a3e3d32c44"></a>

## normal

**parameter** · `s-a48a570c1da0b7a3e3d32c44`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L28">Original source, line 28</a>

Enclosing declaration: [OrientedBox::CheckCollision](OrientedBox.h.md#s-3a843b94af006283984325af)

```cpp
Vector3d& normal
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-b4f0b33c6df724121db289c2"></a>

## timeOfImpact

**parameter** · `s-b4f0b33c6df724121db289c2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L28">Original source, line 28</a>

Enclosing declaration: [OrientedBox::CheckCollision](OrientedBox.h.md#s-3a843b94af006283984325af)

```cpp
double& timeOfImpact
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-37d3a8bc35fe4d5d9f06a985"></a>

## InsertInBoxes

**method** · `s-37d3a8bc35fe4d5d9f06a985`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L29">Original source, line 29</a>

Enclosing declaration: [OrientedBox](OrientedBox.h.md#s-f559c73277fb46ccfcac3dca)

```cpp
void InsertInBoxes(Box* box1, Box* top, long newBubbleId) override;
```

```json
{
  "access": "public",
  "callable_suffix": "override",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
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

<a id="s-1fc10fe0d942bdf1c6481765"></a>

## box1

**parameter** · `s-1fc10fe0d942bdf1c6481765`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L29">Original source, line 29</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.h.md#s-37d3a8bc35fe4d5d9f06a985)

```cpp
Box* box1
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-fecbf407cb03e3ca31990d6a"></a>

## top

**parameter** · `s-fecbf407cb03e3ca31990d6a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L29">Original source, line 29</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.h.md#s-37d3a8bc35fe4d5d9f06a985)

```cpp
Box* top
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Box"
}
```

<a id="s-297f0e74511325b2a547bb52"></a>

## newBubbleId

**parameter** · `s-297f0e74511325b2a547bb52`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L29">Original source, line 29</a>

Enclosing declaration: [OrientedBox::InsertInBoxes](OrientedBox.h.md#s-37d3a8bc35fe4d5d9f06a985)

```cpp
long newBubbleId
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "long"
}
```

<a id="s-7e4cbddd67663a09a16c9c8f"></a>

## ReactToCollision

**method** · `s-7e4cbddd67663a09a16c9c8f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L32">Original source, line 32</a>

Enclosing declaration: [OrientedBox](OrientedBox.h.md#s-f559c73277fb46ccfcac3dca)

```cpp
void ReactToCollision(Ball* ball, Vector3d& ballPosition, Vector3d& ballVelocity, double m1, Vector3d& normal, double timeOfImpact);
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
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

<a id="s-10a700db5ef354cba953259a"></a>

## ball

**parameter** · `s-10a700db5ef354cba953259a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L32">Original source, line 32</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.h.md#s-7e4cbddd67663a09a16c9c8f)

```cpp
Ball* ball
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Ball"
}
```

<a id="s-5ba39158f34b45265fdfcd7b"></a>

## ballPosition

**parameter** · `s-5ba39158f34b45265fdfcd7b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L32">Original source, line 32</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.h.md#s-7e4cbddd67663a09a16c9c8f)

```cpp
Vector3d& ballPosition
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-da357263b07800a42128e8d3"></a>

## ballVelocity

**parameter** · `s-da357263b07800a42128e8d3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L32">Original source, line 32</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.h.md#s-7e4cbddd67663a09a16c9c8f)

```cpp
Vector3d& ballVelocity
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-59c8ccdd1bb81d7e1b0ab114"></a>

## m1

**parameter** · `s-59c8ccdd1bb81d7e1b0ab114`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L32">Original source, line 32</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.h.md#s-7e4cbddd67663a09a16c9c8f)

```cpp
double m1
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-f9df7e0b83718ab6a82945ad"></a>

## normal

**parameter** · `s-f9df7e0b83718ab6a82945ad`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L32">Original source, line 32</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.h.md#s-7e4cbddd67663a09a16c9c8f)

```cpp
Vector3d& normal
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-75adb8e0bc24b9e893f69873"></a>

## timeOfImpact

**parameter** · `s-75adb8e0bc24b9e893f69873`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L32">Original source, line 32</a>

Enclosing declaration: [OrientedBox::ReactToCollision](OrientedBox.h.md#s-7e4cbddd67663a09a16c9c8f)

```cpp
double timeOfImpact
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-fbef65177119af87ede863a5"></a>

## m\_boxShape

**field** · `s-fbef65177119af87ede863a5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L33">Original source, line 33</a>

Enclosing declaration: [OrientedBox](OrientedBox.h.md#s-f559c73277fb46ccfcac3dca)

```cpp
BoxShape m_boxShape;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "BoxShape"
}
```

<a id="s-c80b15d3198d15f3abee0372"></a>

## mMod

**field** · `s-c80b15d3198d15f3abee0372`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L34">Original source, line 34</a>

Enclosing declaration: [OrientedBox](OrientedBox.h.md#s-f559c73277fb46ccfcac3dca)

```cpp
short mMod[3];
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "short"
}
```

<a id="s-c090e964c03eb232b05e6afa"></a>

## mBoundingRadius

**field** · `s-c090e964c03eb232b05e6afa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L35">Original source, line 35</a>

Enclosing declaration: [OrientedBox](OrientedBox.h.md#s-f559c73277fb46ccfcac3dca)

```cpp
float mBoundingRadius;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "float"
}
```

<a id="s-7cf9cb7aac9b6587c1398ad8"></a>

## mAABB

**field** · `s-7cf9cb7aac9b6587c1398ad8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L36">Original source, line 36</a>

Enclosing declaration: [OrientedBox](OrientedBox.h.md#s-f559c73277fb46ccfcac3dca)

```cpp
AABB mAABB;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "AABB"
}
```

<a id="s-06e69680c268854892e2bade"></a>

## TYPEDEF\_BLUECLASS

**macro\_use** · `s-06e69680c268854892e2bade`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/OrientedBox.h#L38">Original source, line 38</a>

```cpp
TYPEDEF_BLUECLASS( OrientedBox )
```

```json
{
  "arguments": [
    "OrientedBox"
  ],
  "conditions": [
    {
      "directive": "#ifndef _ORIENTED_BOX_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```
