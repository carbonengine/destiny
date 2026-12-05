# src/Settings.h

Source SHA-256: `8d6fc829a2620c5f7e3efc073485645a48bd9ca9bc183210eca60b2ea5ecfdf8`

[Catalog](../../index.md)

<a id="s-3e714dada8466c9b5087b2c1"></a>

## once

**directive** · `s-3e714dada8466c9b5087b2c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L3">Original source, line 3</a>

```cpp
#pragma once
```

```text
// Copyright © 2023 CCP ehf.
```

<a id="s-4d8b3bb7a67e66371558775c"></a>

## DESTINY\_SETTINGS\_H

**macro\_definition** · `s-4d8b3bb7a67e66371558775c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L5">Original source, line 5</a>

```cpp
#define DESTINY_SETTINGS_H
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ]
}
```

<a id="s-38ddd019b7da9ee75f7ab4ef"></a>

## "StdAfx.h"

**include** · `s-38ddd019b7da9ee75f7ab4ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L6">Original source, line 6</a>

```cpp
#include "StdAfx.h"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ]
}
```

<a id="s-7bc35d7c1ba7bf7cff6d7261"></a>

## g\_collisionMaxIterationsDefault

**variable** · `s-7bc35d7c1ba7bf7cff6d7261`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L9">Original source, line 9</a>

```cpp
constexpr size_t g_collisionMaxIterationsDefault = 20;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "initializer": "20",
  "qualifiers": [
    "constexpr"
  ],
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-96155a53104c7f20517a65bb"></a>

## g\_useIterativeCollisionDefault

**variable** · `s-96155a53104c7f20517a65bb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L10">Original source, line 10</a>

```cpp
constexpr bool g_useIterativeCollisionDefault = false;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "initializer": "false",
  "qualifiers": [
    "constexpr"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-e99c5ca915914e268373bd34"></a>

## g\_useDynamicalOrientationDefault

**variable** · `s-e99c5ca915914e268373bd34`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L11">Original source, line 11</a>

```cpp
constexpr bool g_useDynamicalOrientationDefault = false;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "initializer": "false",
  "qualifiers": [
    "constexpr"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-0086a63b55219e02c61d6c94"></a>

## g\_disableDynamicalOrientationForMissilesDefault

**variable** · `s-0086a63b55219e02c61d6c94`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L12">Original source, line 12</a>

```cpp
constexpr bool g_disableDynamicalOrientationForMissilesDefault = false;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "initializer": "false",
  "qualifiers": [
    "constexpr"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-8bb201d0656c31781c5de242"></a>

## g\_useNewOrbitDefault

**variable** · `s-8bb201d0656c31781c5de242`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L13">Original source, line 13</a>

```cpp
constexpr bool g_useNewOrbitDefault = false;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "initializer": "false",
  "qualifiers": [
    "constexpr"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-39b28c25fb5885ea82b4440c"></a>

## g\_collisionMaxIterations

**variable** · `s-39b28c25fb5885ea82b4440c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L16">Original source, line 16</a>

```cpp
extern size_t g_collisionMaxIterations;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "size_t"
}
```

```text
// Only do this many iterations in the search for collision before stopping.
```

<a id="s-0770911f70cfa9942c043cef"></a>

## g\_useIterativeCollision

**variable** · `s-0770911f70cfa9942c043cef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L17">Original source, line 17</a>

```cpp
extern bool g_useIterativeCollision;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-81965ccd97b496414074996e"></a>

## g\_useDynamicalOrientation

**variable** · `s-81965ccd97b496414074996e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L18">Original source, line 18</a>

```cpp
extern bool g_useDynamicalOrientation;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-bbbf701bb34c9f0630d8947c"></a>

## g\_disableDynamicalOrientationForMissiles

**variable** · `s-bbbf701bb34c9f0630d8947c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L19">Original source, line 19</a>

```cpp
extern bool g_disableDynamicalOrientationForMissiles;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-1cb1ab3de4302aececccda00"></a>

## g\_useNewOrbit

**variable** · `s-1cb1ab3de4302aececccda00`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L20">Original source, line 20</a>

```cpp
extern bool g_useNewOrbit;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-164d30399b3ca22a93b7691b"></a>

## SettingsConfiguration

**class** · `s-164d30399b3ca22a93b7691b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L23">Original source, line 23</a>

```cpp
BLUE_CLASS( SettingsConfiguration ) : public IRoot
```

```json
{
  "bases": [
    ": public IRoot"
  ],
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "BLUE_CLASS"
}
```

<a id="s-8b0538a923ba578c680d0f4d"></a>

## BLUE\_CLASS

**macro\_use** · `s-8b0538a923ba578c680d0f4d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L23">Original source, line 23</a>

Enclosing declaration: [SettingsConfiguration](Settings.h.md#s-164d30399b3ca22a93b7691b)

```cpp
BLUE_CLASS( SettingsConfiguration )
```

```json
{
  "arguments": [
    "SettingsConfiguration"
  ],
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-973813de2677bb1f56a50ec1"></a>

## EXPOSE\_TO\_BLUE

**macro\_use** · `s-973813de2677bb1f56a50ec1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L26">Original source, line 26</a>

Enclosing declaration: [SettingsConfiguration](Settings.h.md#s-164d30399b3ca22a93b7691b)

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
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-12ba46cc6e6c790e7befd1b0"></a>

## m\_collisionMaxIterations

**field** · `s-12ba46cc6e6c790e7befd1b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L27">Original source, line 27</a>

Enclosing declaration: [SettingsConfiguration](Settings.h.md#s-164d30399b3ca22a93b7691b)

```cpp
size_t m_collisionMaxIterations = g_collisionMaxIterationsDefault;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "initializer": "g_collisionMaxIterationsDefault",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-e975c0f41f3ae178167d710a"></a>

## m\_useIterativeCollision

**field** · `s-e975c0f41f3ae178167d710a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L28">Original source, line 28</a>

Enclosing declaration: [SettingsConfiguration](Settings.h.md#s-164d30399b3ca22a93b7691b)

```cpp
bool m_useIterativeCollision = g_useIterativeCollisionDefault;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "initializer": "g_useIterativeCollisionDefault",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-693b41159987bfa4c851f581"></a>

## m\_useDynamicalOrientation

**field** · `s-693b41159987bfa4c851f581`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L29">Original source, line 29</a>

Enclosing declaration: [SettingsConfiguration](Settings.h.md#s-164d30399b3ca22a93b7691b)

```cpp
bool m_useDynamicalOrientation = g_useDynamicalOrientationDefault;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "initializer": "g_useDynamicalOrientationDefault",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-6151e761512e9fc64ab0dea9"></a>

## m\_disableDynamicalOrientationForMissiles

**field** · `s-6151e761512e9fc64ab0dea9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L30">Original source, line 30</a>

Enclosing declaration: [SettingsConfiguration](Settings.h.md#s-164d30399b3ca22a93b7691b)

```cpp
bool m_disableDynamicalOrientationForMissiles = g_disableDynamicalOrientationForMissilesDefault;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "initializer": "g_disableDynamicalOrientationForMissilesDefault",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-4083f67bfcc1c2877d66ee44"></a>

## m\_useNewOrbit

**field** · `s-4083f67bfcc1c2877d66ee44`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L31">Original source, line 31</a>

Enclosing declaration: [SettingsConfiguration](Settings.h.md#s-164d30399b3ca22a93b7691b)

```cpp
bool m_useNewOrbit = g_useNewOrbitDefault;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "initializer": "g_useNewOrbitDefault",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-7542314232e2c42e85aa0fff"></a>

## TYPEDEF\_BLUECLASS

**macro\_use** · `s-7542314232e2c42e85aa0fff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L33">Original source, line 33</a>

```cpp
TYPEDEF_BLUECLASS( SettingsConfiguration )
```

```json
{
  "arguments": [
    "SettingsConfiguration"
  ],
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-2fdb04a79395c0085eac72d8"></a>

## GlobalSettings

**class** · `s-2fdb04a79395c0085eac72d8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L35">Original source, line 35</a>

```cpp
BLUE_CLASS( GlobalSettings ) : public IRoot
```

```json
{
  "bases": [
    ": public IRoot"
  ],
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "BLUE_CLASS"
}
```

<a id="s-472bafb529479f63a66b6336"></a>

## BLUE\_CLASS

**macro\_use** · `s-472bafb529479f63a66b6336`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L35">Original source, line 35</a>

Enclosing declaration: [GlobalSettings](Settings.h.md#s-2fdb04a79395c0085eac72d8)

```cpp
BLUE_CLASS( GlobalSettings )
```

```json
{
  "arguments": [
    "GlobalSettings"
  ],
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b35c38d5e5b7410f8de0e2e8"></a>

## EXPOSE\_TO\_BLUE

**macro\_use** · `s-b35c38d5e5b7410f8de0e2e8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L38">Original source, line 38</a>

Enclosing declaration: [GlobalSettings](Settings.h.md#s-2fdb04a79395c0085eac72d8)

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
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b96a786e24b6af109d014735"></a>

## ApplyConfiguration

**method** · `s-b96a786e24b6af109d014735`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L39">Original source, line 39</a>

Enclosing declaration: [GlobalSettings](Settings.h.md#s-2fdb04a79395c0085eac72d8)

```cpp
PyObject* ApplyConfiguration( PyObject * args );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject * args",
      "type": "PyObject *"
    }
  ],
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-7b523136b00bb05b79a5021e"></a>

## args

**parameter** · `s-7b523136b00bb05b79a5021e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L39">Original source, line 39</a>

Enclosing declaration: [GlobalSettings::ApplyConfiguration](Settings.h.md#s-b96a786e24b6af109d014735)

```cpp
PyObject * args
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "PyObject"
}
```

<a id="s-bcd46caee7b2a9217bbf360d"></a>

## GetConfiguration

**method** · `s-bcd46caee7b2a9217bbf360d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L40">Original source, line 40</a>

Enclosing declaration: [GlobalSettings](Settings.h.md#s-2fdb04a79395c0085eac72d8)

```cpp
PyObject* GetConfiguration( PyObject * args );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject * args",
      "type": "PyObject *"
    }
  ],
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-3f5c80acb338887e38a56694"></a>

## args

**parameter** · `s-3f5c80acb338887e38a56694`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L40">Original source, line 40</a>

Enclosing declaration: [GlobalSettings::GetConfiguration](Settings.h.md#s-bcd46caee7b2a9217bbf360d)

```cpp
PyObject * args
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "PyObject"
}
```

<a id="s-b54e5819ee6cb430f401cea5"></a>

## GetDefaultConfiguration

**method** · `s-b54e5819ee6cb430f401cea5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L41">Original source, line 41</a>

Enclosing declaration: [GlobalSettings](Settings.h.md#s-2fdb04a79395c0085eac72d8)

```cpp
PyObject* GetDefaultConfiguration( PyObject* args );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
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

<a id="s-90e0150a2fbcefb7fbd8e6a9"></a>

## args

**parameter** · `s-90e0150a2fbcefb7fbd8e6a9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L41">Original source, line 41</a>

Enclosing declaration: [GlobalSettings::GetDefaultConfiguration](Settings.h.md#s-b54e5819ee6cb430f401cea5)

```cpp
PyObject* args
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "PyObject"
}
```

<a id="s-90c3bea59620d132f47d431e"></a>

## ResetConfiguration

**method** · `s-90c3bea59620d132f47d431e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L42">Original source, line 42</a>

Enclosing declaration: [GlobalSettings](Settings.h.md#s-2fdb04a79395c0085eac72d8)

```cpp
PyObject* ResetConfiguration( PyObject * args );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "args",
      "spelling": "PyObject * args",
      "type": "PyObject *"
    }
  ],
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-2d72d309cfb3f46e0b9ece5a"></a>

## args

**parameter** · `s-2d72d309cfb3f46e0b9ece5a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L42">Original source, line 42</a>

Enclosing declaration: [GlobalSettings::ResetConfiguration](Settings.h.md#s-90c3bea59620d132f47d431e)

```cpp
PyObject * args
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "PyObject"
}
```

<a id="s-7336d3bfc7a497a880dfa409"></a>

## TYPEDEF\_BLUECLASS

**macro\_use** · `s-7336d3bfc7a497a880dfa409`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L45">Original source, line 45</a>

```cpp
TYPEDEF_BLUECLASS( GlobalSettings )
```

```json
{
  "arguments": [
    "GlobalSettings"
  ],
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-483053ad2bf8ded1120d3b97"></a>

## s\_globalSettings

**variable** · `s-483053ad2bf8ded1120d3b97`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.h#L47">Original source, line 47</a>

```cpp
extern GlobalSettings* s_globalSettings;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_SETTINGS_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "GlobalSettings"
}
```
