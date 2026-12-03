# src/DstConstants.h

Source SHA-256: `4994095815eb73505e465c0dd1c9f87ac46a7977dfe7453c0c30ac48df085d00`

[Catalog](../../index.md)

<a id="s-c48137dc38c46d93ce33a704"></a>

## \_DSTCONSTANTS\_H\_

**macro\_definition** · `s-c48137dc38c46d93ce33a704`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L4">Original source, line 4</a>

```cpp
#define _DSTCONSTANTS_H_
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-950d164364fb58ab6d00a010"></a>

## "IDstConstants.h"

**include** · `s-950d164364fb58ab6d00a010`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L6">Original source, line 6</a>

```cpp
#include "IDstConstants.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-f1b72d156f6267eead1fba22"></a>

## AddDstConstants

**function** · `s-f1b72d156f6267eead1fba22`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L8">Original source, line 8</a>

```cpp
void AddDstConstants(PyObject *d);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "d",
      "spelling": "PyObject *d",
      "type": "PyObject *"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-5d44f8e613c99ac544b6b29c"></a>

## d

**parameter** · `s-5d44f8e613c99ac544b6b29c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L8">Original source, line 8</a>

Enclosing declaration: [AddDstConstants](DstConstants.h.md#s-f1b72d156f6267eead1fba22)

```cpp
PyObject *d
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "PyObject"
}
```

<a id="s-7d183d662a5f5dbc09d88704"></a>

## VAL

**macro\_definition** · `s-7d183d662a5f5dbc09d88704`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L10">Original source, line 10</a>

```cpp
#define VAL(v) BeCast(v)
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": "(v)",
  "replacement": "BeCast(v)"
}
```

<a id="s-898ba9559b9ad95e19dd9e93"></a>

## KV

**macro\_definition** · `s-898ba9559b9ad95e19dd9e93`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L12">Original source, line 12</a>

```cpp
#define KV(_k, _d)\
	{#_k, VAL(_k), _d}
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": "(_k, _d)",
  "replacement": "{#_k, VAL(_k), _d}"
}
```

<a id="s-8a7749244cb039a9e55cccb9"></a>

## DstConstants

**variable** · `s-8a7749244cb039a9e55cccb9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L16">Original source, line 16</a>

```cpp
static Be::VarChooser DstConstants[] =
{
	{
		"DSTLOCALBALLS",
		VAL(DSTLOCALBALLS),
		"Starting ID for local ball range"
	},
	{
		"DSTNORMALCLOAK",
		VAL(DSTNORMALCLOAK),
		"isCloaked value for normal cloak"
	},
	{
		"DSTRESTORECLOAK",
		VAL(DSTRESTORECLOAK),
		"isCloaked value for restoreing cloak"
	},
	{
		"DSTGMCLOAK",
		VAL(DSTGMCLOAK),
		"isCloaked value for GM cloak"
	},
	{0}
};
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "{\n\t{\n\t\t\"DSTLOCALBALLS\",\n\t\tVAL(DSTLOCALBALLS),\n\t\t\"Starting ID for local ball range\"\n\t},\n\t{\n\t\t\"DSTNORMALCLOAK\",\n\t\tVAL(DSTNORMALCLOAK),\n\t\t\"isCloaked value for normal cloak\"\n\t},\n\t{\n\t\t\"DSTRESTORECLOAK\",\n\t\tVAL(DSTRESTORECLOAK),\n\t\t\"isCloaked value for restoreing cloak\"\n\t},\n\t{\n\t\t\"DSTGMCLOAK\",\n\t\tVAL(DSTGMCLOAK),\n\t\t\"isCloaked value for GM cloak\"\n\t},\n\t{0}\n}",
  "qualifiers": [
    "static"
  ],
  "role": "declaration",
  "type": "Be::VarChooser"
}
```

<a id="s-b5ddbb889c0ec433d7c22bfe"></a>

## VAL

**macro\_use** · `s-b5ddbb889c0ec433d7c22bfe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L20">Original source, line 20</a>

Enclosing declaration: [DstConstants](DstConstants.h.md#s-8a7749244cb039a9e55cccb9)

```cpp
VAL(DSTLOCALBALLS)
```

```json
{
  "arguments": [
    "DSTLOCALBALLS"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-0cda0c4b93811e98d37a12b8"></a>

## VAL

**macro\_use** · `s-0cda0c4b93811e98d37a12b8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L25">Original source, line 25</a>

Enclosing declaration: [DstConstants](DstConstants.h.md#s-8a7749244cb039a9e55cccb9)

```cpp
VAL(DSTNORMALCLOAK)
```

```json
{
  "arguments": [
    "DSTNORMALCLOAK"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-59f263bc1e0e563102f5ee16"></a>

## VAL

**macro\_use** · `s-59f263bc1e0e563102f5ee16`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L30">Original source, line 30</a>

Enclosing declaration: [DstConstants](DstConstants.h.md#s-8a7749244cb039a9e55cccb9)

```cpp
VAL(DSTRESTORECLOAK)
```

```json
{
  "arguments": [
    "DSTRESTORECLOAK"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-bd74b74cf2654325e7f3f33d"></a>

## VAL

**macro\_use** · `s-bd74b74cf2654325e7f3f33d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L35">Original source, line 35</a>

Enclosing declaration: [DstConstants](DstConstants.h.md#s-8a7749244cb039a9e55cccb9)

```cpp
VAL(DSTGMCLOAK)
```

```json
{
  "arguments": [
    "DSTGMCLOAK"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-7eedf3ce2bac97ba14986ca9"></a>

## BLUE\_REGISTER\_ENUM

**macro\_use** · `s-7eedf3ce2bac97ba14986ca9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L40">Original source, line 40</a>

```cpp
BLUE_REGISTER_ENUM( "DstConstants", DSTCONSTANTS, DstConstants )
```

```json
{
  "arguments": [
    "\"DstConstants\"",
    "DSTCONSTANTS",
    "DstConstants"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a347b22383ba9de6c93c5c4c"></a>

## DstBallMode

**variable** · `s-a347b22383ba9de6c93c5c4c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L42">Original source, line 42</a>

```cpp
static Be::VarChooser DstBallMode[] =
{
	{
		"DSTBALL_GOTO",
		VAL(DSTBALL_GOTO),
		"Makes ball attempt to reach the goto point"
	},
	{
		"DSTBALL_FOLLOW",
		VAL(DSTBALL_FOLLOW),
		"Makes ball follow another ball"
	},
	{
		"DSTBALL_STOP",
		VAL(DSTBALL_STOP),
		"Brings ball to a stop"
	},
	{
		"DSTBALL_WARP",
		VAL(DSTBALL_WARP),
		"Moves ball very fast to another location"
	},
	{
		"DSTBALL_ORBIT",
		VAL(DSTBALL_ORBIT),
		"Orbits another ball at some given range"
	},
	{
		"DSTBALL_MISSILE",
		VAL(DSTBALL_MISSILE),
		"Missile tracking a target"
	},
	{
		"DSTBALL_MUSHROOM",
		VAL(DSTBALL_MUSHROOM),
		"Expanding gravity wall"
	},
	{
		"DSTBALL_BOID",
		VAL(DSTBALL_BOID),
		"Swarm like behavior"
	},
	{
		"DSTBALL_TROLL",
		VAL(DSTBALL_TROLL),
		"Free ball that will become fixed after awhile"
	},
	{
		"DSTBALL_FIELD",
		VAL(DSTBALL_FIELD),
		"Force field ball"
	},
	{
		"DSTBALL_MINIBALL",
		VAL(DSTBALL_MINIBALL),
		"Ball flagged as a miniball"
	},
	{
		"DSTBALL_RIGID",
		VAL(DSTBALL_RIGID),
		"A ball that will never move"
	},
	{
		"DSTBALL_FORMATION",
		VAL(DSTBALL_FORMATION),
		"A ball part of a formation"
	},
	{0}
};
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "{\n\t{\n\t\t\"DSTBALL_GOTO\",\n\t\tVAL(DSTBALL_GOTO),\n\t\t\"Makes ball attempt to reach the goto point\"\n\t},\n\t{\n\t\t\"DSTBALL_FOLLOW\",\n\t\tVAL(DSTBALL_FOLLOW),\n\t\t\"Makes ball follow another ball\"\n\t},\n\t{\n\t\t\"DSTBALL_STOP\",\n\t\tVAL(DSTBALL_STOP),\n\t\t\"Brings ball to a stop\"\n\t},\n\t{\n\t\t\"DSTBALL_WARP\",\n\t\tVAL(DSTBALL_WARP),\n\t\t\"Moves ball very fast to another location\"\n\t},\n\t{\n\t\t\"DSTBALL_ORBIT\",\n\t\tVAL(DSTBALL_ORBIT),\n\t\t\"Orbits another ball at some given range\"\n\t},\n\t{\n\t\t\"DSTBALL_MISSILE\",\n\t\tVAL(DSTBALL_MISSILE),\n\t\t\"Missile tracking a target\"\n\t},\n\t{\n\t\t\"DSTBALL_MUSHROOM\",\n\t\tVAL(DSTBALL_MUSHROOM),\n\t\t\"Expanding gravity wall\"\n\t},\n\t{\n\t\t\"DSTBALL_BOID\",\n\t\tVAL(DSTBALL_BOID),\n\t\t\"Swarm like behavior\"\n\t},\n\t{\n\t\t\"DSTBALL_TROLL\",\n\t\tVAL(DSTBALL_TROLL),\n\t\t\"Free ball that will become fixed after awhile\"\n\t},\n\t{\n\t\t\"DSTBALL_FIELD\",\n\t\tVAL(DSTBALL_FIELD),\n\t\t\"Force field ball\"\n\t},\n\t{\n\t\t\"DSTBALL_MINIBALL\",\n\t\tVAL(DSTBALL_MINIBALL),\n\t\t\"Ball flagged as a miniball\"\n\t},\n\t{\n\t\t\"DSTBALL_RIGID\",\n\t\tVAL(DSTBALL_RIGID),\n\t\t\"A ball that will never move\"\n\t},\n\t{\n\t\t\"DSTBALL_FORMATION\",\n\t\tVAL(DSTBALL_FORMATION),\n\t\t\"A ball part of a formation\"\n\t},\n\t{0}\n}",
  "qualifiers": [
    "static"
  ],
  "role": "declaration",
  "type": "Be::VarChooser"
}
```

<a id="s-bf1c5318c3cfd28310ea1f8d"></a>

## VAL

**macro\_use** · `s-bf1c5318c3cfd28310ea1f8d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L46">Original source, line 46</a>

Enclosing declaration: [DstBallMode](DstConstants.h.md#s-a347b22383ba9de6c93c5c4c)

```cpp
VAL(DSTBALL_GOTO)
```

```json
{
  "arguments": [
    "DSTBALL_GOTO"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-adc7242550eb40da4224aa1a"></a>

## VAL

**macro\_use** · `s-adc7242550eb40da4224aa1a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L51">Original source, line 51</a>

Enclosing declaration: [DstBallMode](DstConstants.h.md#s-a347b22383ba9de6c93c5c4c)

```cpp
VAL(DSTBALL_FOLLOW)
```

```json
{
  "arguments": [
    "DSTBALL_FOLLOW"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-bbdbeeed416101c27b076caa"></a>

## VAL

**macro\_use** · `s-bbdbeeed416101c27b076caa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L56">Original source, line 56</a>

Enclosing declaration: [DstBallMode](DstConstants.h.md#s-a347b22383ba9de6c93c5c4c)

```cpp
VAL(DSTBALL_STOP)
```

```json
{
  "arguments": [
    "DSTBALL_STOP"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-fd5316f5c00943a54a4a371d"></a>

## VAL

**macro\_use** · `s-fd5316f5c00943a54a4a371d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L61">Original source, line 61</a>

Enclosing declaration: [DstBallMode](DstConstants.h.md#s-a347b22383ba9de6c93c5c4c)

```cpp
VAL(DSTBALL_WARP)
```

```json
{
  "arguments": [
    "DSTBALL_WARP"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-867afb70a04852a883bc44a7"></a>

## VAL

**macro\_use** · `s-867afb70a04852a883bc44a7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L66">Original source, line 66</a>

Enclosing declaration: [DstBallMode](DstConstants.h.md#s-a347b22383ba9de6c93c5c4c)

```cpp
VAL(DSTBALL_ORBIT)
```

```json
{
  "arguments": [
    "DSTBALL_ORBIT"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-88e1b58919dadbcea7c80433"></a>

## VAL

**macro\_use** · `s-88e1b58919dadbcea7c80433`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L71">Original source, line 71</a>

Enclosing declaration: [DstBallMode](DstConstants.h.md#s-a347b22383ba9de6c93c5c4c)

```cpp
VAL(DSTBALL_MISSILE)
```

```json
{
  "arguments": [
    "DSTBALL_MISSILE"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-08622a1918039579285b57e4"></a>

## VAL

**macro\_use** · `s-08622a1918039579285b57e4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L76">Original source, line 76</a>

Enclosing declaration: [DstBallMode](DstConstants.h.md#s-a347b22383ba9de6c93c5c4c)

```cpp
VAL(DSTBALL_MUSHROOM)
```

```json
{
  "arguments": [
    "DSTBALL_MUSHROOM"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-31d745823579998ffe00b279"></a>

## VAL

**macro\_use** · `s-31d745823579998ffe00b279`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L81">Original source, line 81</a>

Enclosing declaration: [DstBallMode](DstConstants.h.md#s-a347b22383ba9de6c93c5c4c)

```cpp
VAL(DSTBALL_BOID)
```

```json
{
  "arguments": [
    "DSTBALL_BOID"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-4853b1dfb557cf4c3b0661f3"></a>

## VAL

**macro\_use** · `s-4853b1dfb557cf4c3b0661f3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L86">Original source, line 86</a>

Enclosing declaration: [DstBallMode](DstConstants.h.md#s-a347b22383ba9de6c93c5c4c)

```cpp
VAL(DSTBALL_TROLL)
```

```json
{
  "arguments": [
    "DSTBALL_TROLL"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-3de2c8e18bc7950b49bd11ea"></a>

## VAL

**macro\_use** · `s-3de2c8e18bc7950b49bd11ea`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L91">Original source, line 91</a>

Enclosing declaration: [DstBallMode](DstConstants.h.md#s-a347b22383ba9de6c93c5c4c)

```cpp
VAL(DSTBALL_FIELD)
```

```json
{
  "arguments": [
    "DSTBALL_FIELD"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-941914c75477d585fafa0fb7"></a>

## VAL

**macro\_use** · `s-941914c75477d585fafa0fb7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L96">Original source, line 96</a>

Enclosing declaration: [DstBallMode](DstConstants.h.md#s-a347b22383ba9de6c93c5c4c)

```cpp
VAL(DSTBALL_MINIBALL)
```

```json
{
  "arguments": [
    "DSTBALL_MINIBALL"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-a473d4b84dbcc156de3ff4ea"></a>

## VAL

**macro\_use** · `s-a473d4b84dbcc156de3ff4ea`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L101">Original source, line 101</a>

Enclosing declaration: [DstBallMode](DstConstants.h.md#s-a347b22383ba9de6c93c5c4c)

```cpp
VAL(DSTBALL_RIGID)
```

```json
{
  "arguments": [
    "DSTBALL_RIGID"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-efcac27d674159850f5fe4f6"></a>

## VAL

**macro\_use** · `s-efcac27d674159850f5fe4f6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L106">Original source, line 106</a>

Enclosing declaration: [DstBallMode](DstConstants.h.md#s-a347b22383ba9de6c93c5c4c)

```cpp
VAL(DSTBALL_FORMATION)
```

```json
{
  "arguments": [
    "DSTBALL_FORMATION"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-67297e2b22aad218a010796f"></a>

## BLUE\_REGISTER\_ENUM

**macro\_use** · `s-67297e2b22aad218a010796f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L111">Original source, line 111</a>

```cpp
BLUE_REGISTER_ENUM( "DstBallMode", DSTBALLMODE, DstBallMode )
```

```json
{
  "arguments": [
    "\"DstBallMode\"",
    "DSTBALLMODE",
    "DstBallMode"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-f91e2ed9ab33468dc18833a4"></a>

## DstEventTypeChooser

**variable** · `s-f91e2ed9ab33468dc18833a4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L113">Original source, line 113</a>

```cpp
static Be::VarChooser DstEventTypeChooser[] =
{
	KV(DST_CREATE,"DoCreate"),
	KV(DST_DESTROY,"DoDestroy"),
	KV(DST_PROXIMITY,"DoProximity"),
	KV(DST_PRETICK,"DoPreTick"),
	KV(DST_POSTTICK,"DoPostTick"),
	KV(DST_COLLISION,"DoCollision"),
	KV(DST_RANGE,"DoRange"),
	KV(DST_MODECHANGE,"DoModeChange"),
	KV(DST_PARTITION,"DoPartition"),
	KV(DST_WARPACTIVATION,"OnActivatingWarp"),
	KV(DST_WARPEXIT,"OnExitWarp"),
	{0}
};
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "{\n\tKV(DST_CREATE,\"DoCreate\"),\n\tKV(DST_DESTROY,\"DoDestroy\"),\n\tKV(DST_PROXIMITY,\"DoProximity\"),\n\tKV(DST_PRETICK,\"DoPreTick\"),\n\tKV(DST_POSTTICK,\"DoPostTick\"),\n\tKV(DST_COLLISION,\"DoCollision\"),\n\tKV(DST_RANGE,\"DoRange\"),\n\tKV(DST_MODECHANGE,\"DoModeChange\"),\n\tKV(DST_PARTITION,\"DoPartition\"),\n\tKV(DST_WARPACTIVATION,\"OnActivatingWarp\"),\n\tKV(DST_WARPEXIT,\"OnExitWarp\"),\n\t{0}\n}",
  "qualifiers": [
    "static"
  ],
  "role": "declaration",
  "type": "Be::VarChooser"
}
```

<a id="s-2e690a11e8e2e74ab644d10b"></a>

## KV

**macro\_use** · `s-2e690a11e8e2e74ab644d10b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L115">Original source, line 115</a>

Enclosing declaration: [DstEventTypeChooser](DstConstants.h.md#s-f91e2ed9ab33468dc18833a4)

```cpp
KV(DST_CREATE,"DoCreate")
```

```json
{
  "arguments": [
    "DST_CREATE",
    "\"DoCreate\""
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-e6bb1e568a0878e06b1a9038"></a>

## KV

**macro\_use** · `s-e6bb1e568a0878e06b1a9038`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L116">Original source, line 116</a>

Enclosing declaration: [DstEventTypeChooser](DstConstants.h.md#s-f91e2ed9ab33468dc18833a4)

```cpp
KV(DST_DESTROY,"DoDestroy")
```

```json
{
  "arguments": [
    "DST_DESTROY",
    "\"DoDestroy\""
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-0f2023e126caa122401ea0b7"></a>

## KV

**macro\_use** · `s-0f2023e126caa122401ea0b7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L117">Original source, line 117</a>

Enclosing declaration: [DstEventTypeChooser](DstConstants.h.md#s-f91e2ed9ab33468dc18833a4)

```cpp
KV(DST_PROXIMITY,"DoProximity")
```

```json
{
  "arguments": [
    "DST_PROXIMITY",
    "\"DoProximity\""
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-fb9670820c5d733feaf5bd09"></a>

## KV

**macro\_use** · `s-fb9670820c5d733feaf5bd09`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L118">Original source, line 118</a>

Enclosing declaration: [DstEventTypeChooser](DstConstants.h.md#s-f91e2ed9ab33468dc18833a4)

```cpp
KV(DST_PRETICK,"DoPreTick")
```

```json
{
  "arguments": [
    "DST_PRETICK",
    "\"DoPreTick\""
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-7e5e65234a82989a4719d791"></a>

## KV

**macro\_use** · `s-7e5e65234a82989a4719d791`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L119">Original source, line 119</a>

Enclosing declaration: [DstEventTypeChooser](DstConstants.h.md#s-f91e2ed9ab33468dc18833a4)

```cpp
KV(DST_POSTTICK,"DoPostTick")
```

```json
{
  "arguments": [
    "DST_POSTTICK",
    "\"DoPostTick\""
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-cc92ee56ef60d05335e61a50"></a>

## KV

**macro\_use** · `s-cc92ee56ef60d05335e61a50`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L120">Original source, line 120</a>

Enclosing declaration: [DstEventTypeChooser](DstConstants.h.md#s-f91e2ed9ab33468dc18833a4)

```cpp
KV(DST_COLLISION,"DoCollision")
```

```json
{
  "arguments": [
    "DST_COLLISION",
    "\"DoCollision\""
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-ac9b51179cc47e79eec6c366"></a>

## KV

**macro\_use** · `s-ac9b51179cc47e79eec6c366`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L121">Original source, line 121</a>

Enclosing declaration: [DstEventTypeChooser](DstConstants.h.md#s-f91e2ed9ab33468dc18833a4)

```cpp
KV(DST_RANGE,"DoRange")
```

```json
{
  "arguments": [
    "DST_RANGE",
    "\"DoRange\""
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-0afd946ff924dcb03c8d1779"></a>

## KV

**macro\_use** · `s-0afd946ff924dcb03c8d1779`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L122">Original source, line 122</a>

Enclosing declaration: [DstEventTypeChooser](DstConstants.h.md#s-f91e2ed9ab33468dc18833a4)

```cpp
KV(DST_MODECHANGE,"DoModeChange")
```

```json
{
  "arguments": [
    "DST_MODECHANGE",
    "\"DoModeChange\""
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-5462ffd2c0bc43a307282fc0"></a>

## KV

**macro\_use** · `s-5462ffd2c0bc43a307282fc0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L123">Original source, line 123</a>

Enclosing declaration: [DstEventTypeChooser](DstConstants.h.md#s-f91e2ed9ab33468dc18833a4)

```cpp
KV(DST_PARTITION,"DoPartition")
```

```json
{
  "arguments": [
    "DST_PARTITION",
    "\"DoPartition\""
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-4516199a31b96371e32037cc"></a>

## KV

**macro\_use** · `s-4516199a31b96371e32037cc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L124">Original source, line 124</a>

Enclosing declaration: [DstEventTypeChooser](DstConstants.h.md#s-f91e2ed9ab33468dc18833a4)

```cpp
KV(DST_WARPACTIVATION,"OnActivatingWarp")
```

```json
{
  "arguments": [
    "DST_WARPACTIVATION",
    "\"OnActivatingWarp\""
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-fdd4bdb26ab9f7186eae7ec8"></a>

## KV

**macro\_use** · `s-fdd4bdb26ab9f7186eae7ec8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L125">Original source, line 125</a>

Enclosing declaration: [DstEventTypeChooser](DstConstants.h.md#s-f91e2ed9ab33468dc18833a4)

```cpp
KV(DST_WARPEXIT,"OnExitWarp")
```

```json
{
  "arguments": [
    "DST_WARPEXIT",
    "\"OnExitWarp\""
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "source_definition"
}
```

<a id="s-998a507283a70b175da597a7"></a>

## BLUE\_REGISTER\_ENUM

**macro\_use** · `s-998a507283a70b175da597a7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/DstConstants.h#L128">Original source, line 128</a>

```cpp
BLUE_REGISTER_ENUM( "DstEventType", DSTMESSAGE, DstEventTypeChooser )
```

```json
{
  "arguments": [
    "\"DstEventType\"",
    "DSTMESSAGE",
    "DstEventTypeChooser"
  ],
  "conditions": [
    {
      "directive": "#ifndef _DSTCONSTANTS_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```
