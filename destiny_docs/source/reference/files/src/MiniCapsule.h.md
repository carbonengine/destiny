# src/MiniCapsule.h

Source SHA-256: `cd8c4d73aa7e99eb816893fb0a6783d046d7b2148d2fbba754715eaf7d3e6b3d`

[Catalog](../../index.md)

<a id="s-ab6e4c36cdb3b6339565123e"></a>

## \_MINICAPSULE\_H\_

**macro\_definition** · `s-ab6e4c36cdb3b6339565123e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L4">Original source, line 4</a>

```cpp
#define _MINICAPSULE_H_
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-fd77be167abca127c0a945ac"></a>

## \<Blue.h\>

**include** · `s-fd77be167abca127c0a945ac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L6">Original source, line 6</a>

```cpp
#include <Blue.h>
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-1635359db55321bf5ad51471"></a>

## "IBall.h"

**include** · `s-1635359db55321bf5ad51471`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L7">Original source, line 7</a>

```cpp
#include "IBall.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-3f1334040d1a45d3533d422e"></a>

## "IDstConstants.h"

**include** · `s-3f1334040d1a45d3533d422e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L8">Original source, line 8</a>

```cpp
#include "IDstConstants.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-9351cc2d0006b1941cce0d38"></a>

## "Vector3d.h"

**include** · `s-9351cc2d0006b1941cce0d38`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L9">Original source, line 9</a>

```cpp
#include "Vector3d.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-77fad5d33c06a0e39da70179"></a>

## "DstConstants.h"

**include** · `s-77fad5d33c06a0e39da70179`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L10">Original source, line 10</a>

```cpp
#include "DstConstants.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-435fa1c102843aa31ec20cd4"></a>

## ID

**typedef** · `s-435fa1c102843aa31ec20cd4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L12">Original source, line 12</a>

```cpp
typedef int64_t ID;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-4681f6ce2795d20199f55bbd"></a>

## MiniCapsule

**class** · `s-4681f6ce2795d20199f55bbd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L14">Original source, line 14</a>

```cpp
class MiniCapsule :
	public IRoot
```

```json
{
  "bases": [
    ":\n\tpublic IRoot"
  ],
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-2cf77ecd08f6e55ee986fa17"></a>

## EXPOSE\_TO\_BLUE

**macro\_use** · `s-2cf77ecd08f6e55ee986fa17`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L19">Original source, line 19</a>

Enclosing declaration: [MiniCapsule](MiniCapsule.h.md#s-4681f6ce2795d20199f55bbd)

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
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a8118ad0d2a5db6f0fdfec55"></a>

## MiniCapsule

**constructor** · `s-a8118ad0d2a5db6f0fdfec55`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L21">Original source, line 21</a>

Enclosing declaration: [MiniCapsule](MiniCapsule.h.md#s-4681f6ce2795d20199f55bbd)

```cpp
MiniCapsule(IRoot* lockobj = NULL);
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "NULL",
      "name": "lockobj",
      "spelling": "IRoot* lockobj = NULL",
      "type": "IRoot*"
    }
  ],
  "role": "declaration"
}
```

<a id="s-9dc9e5d695cf43d353e90879"></a>

## lockobj

**parameter** · `s-9dc9e5d695cf43d353e90879`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L21">Original source, line 21</a>

Enclosing declaration: [MiniCapsule::MiniCapsule](MiniCapsule.h.md#s-a8118ad0d2a5db6f0fdfec55)

```cpp
IRoot* lockobj = NULL
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "default": "NULL",
  "type": "IRoot"
}
```

<a id="s-033eb2d612beb212eee44a0a"></a>

## ~MiniCapsule

**destructor** · `s-033eb2d612beb212eee44a0a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L22">Original source, line 22</a>

Enclosing declaration: [MiniCapsule](MiniCapsule.h.md#s-4681f6ce2795d20199f55bbd)

```cpp
~MiniCapsule();
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration"
}
```

<a id="s-dffb130e2646bbec7a779424"></a>

## mId

**field** · `s-dffb130e2646bbec7a779424`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L24">Original source, line 24</a>

Enclosing declaration: [MiniCapsule](MiniCapsule.h.md#s-4681f6ce2795d20199f55bbd)

```cpp
ID mId;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-690b3214d1697c6dd53087e2"></a>

## mParentBallID

**field** · `s-690b3214d1697c6dd53087e2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L25">Original source, line 25</a>

Enclosing declaration: [MiniCapsule](MiniCapsule.h.md#s-4681f6ce2795d20199f55bbd)

```cpp
ID mParentBallID;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-4d8d52282ab19e8858bc820d"></a>

## mHemisphereA

**field** · `s-4d8d52282ab19e8858bc820d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L26">Original source, line 26</a>

Enclosing declaration: [MiniCapsule](MiniCapsule.h.md#s-4681f6ce2795d20199f55bbd)

```cpp
Vector3d mHemisphereA;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-9f439b2af956180a270b5166"></a>

## mHemisphereB

**field** · `s-9f439b2af956180a270b5166`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L27">Original source, line 27</a>

Enclosing declaration: [MiniCapsule](MiniCapsule.h.md#s-4681f6ce2795d20199f55bbd)

```cpp
Vector3d mHemisphereB;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-8f32f8940e28eedda0deaf27"></a>

## mRadius

**field** · `s-8f32f8940e28eedda0deaf27`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L28">Original source, line 28</a>

Enclosing declaration: [MiniCapsule](MiniCapsule.h.md#s-4681f6ce2795d20199f55bbd)

```cpp
float mRadius;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "float"
}
```

<a id="s-057f51425efb6eeeb14c7969"></a>

## Py\_\_init\_\_

**method** · `s-057f51425efb6eeeb14c7969`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L31">Original source, line 31</a>

Enclosing declaration: [MiniCapsule](MiniCapsule.h.md#s-4681f6ce2795d20199f55bbd)

```cpp
PyObject* Py__init__ ( PyObject* args );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject* args",
      "type": "PyObject*"
    }
  ],
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-3859a7bf115bf028118481db"></a>

## args

**parameter** · `s-3859a7bf115bf028118481db`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L31">Original source, line 31</a>

Enclosing declaration: [MiniCapsule::Py\_\_init\_\_](MiniCapsule.h.md#s-057f51425efb6eeeb14c7969)

```cpp
PyObject* args
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "PyObject"
}
```

<a id="s-51f874e4d80e82b4a83bf4f5"></a>

## TYPEDEF\_BLUECLASS

**macro\_use** · `s-51f874e4d80e82b4a83bf4f5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MiniCapsule.h#L35">Original source, line 35</a>

```cpp
TYPEDEF_BLUECLASS(MiniCapsule)
```

```json
{
  "arguments": [
    "MiniCapsule"
  ],
  "conditions": [
    {
      "directive": "#ifndef _MINICAPSULE_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```
