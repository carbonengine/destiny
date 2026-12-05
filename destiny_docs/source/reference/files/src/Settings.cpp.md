# src/Settings.cpp

Source SHA-256: `88db66374e0623b10626fee2c2e5e1acfc97d3b990ae51bd3a17cd99ff5bc9cc`

[Catalog](../../index.md)

<a id="s-f879e37f87f423937b1eb936"></a>

## "Settings.h"

**include** · `s-f879e37f87f423937b1eb936`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L3">Original source, line 3</a>

```cpp
#include "Settings.h"
```

```text
// Copyright © 2023 CCP ehf.
```

<a id="s-c574af9c8488f5a896c546bd"></a>

## g\_collisionMaxIterations

**variable** · `s-c574af9c8488f5a896c546bd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L6">Original source, line 6</a>

```cpp
extern size_t g_collisionMaxIterations = g_collisionMaxIterationsDefault;
```

```json
{
  "initializer": "g_collisionMaxIterationsDefault",
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-9e146886ec13ab171d8853ad"></a>

## g\_useIterativeCollision

**variable** · `s-9e146886ec13ab171d8853ad`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L7">Original source, line 7</a>

```cpp
extern bool g_useIterativeCollision = g_useIterativeCollisionDefault;
```

```json
{
  "initializer": "g_useIterativeCollisionDefault",
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-4e73abcc78ccef55434c24d8"></a>

## g\_useDynamicalOrientation

**variable** · `s-4e73abcc78ccef55434c24d8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L8">Original source, line 8</a>

```cpp
extern bool g_useDynamicalOrientation = g_useDynamicalOrientationDefault;
```

```json
{
  "initializer": "g_useDynamicalOrientationDefault",
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-6f4a753d4d8d7cb42e1eafe0"></a>

## g\_disableDynamicalOrientationForMissiles

**variable** · `s-6f4a753d4d8d7cb42e1eafe0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L9">Original source, line 9</a>

```cpp
extern bool g_disableDynamicalOrientationForMissiles = g_disableDynamicalOrientationForMissilesDefault;
```

```json
{
  "initializer": "g_disableDynamicalOrientationForMissilesDefault",
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-d661da6bed13b4f3d584b7c5"></a>

## g\_useNewOrbit

**variable** · `s-d661da6bed13b4f3d584b7c5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L10">Original source, line 10</a>

```cpp
extern bool g_useNewOrbit = g_useNewOrbitDefault;
```

```json
{
  "initializer": "g_useNewOrbitDefault",
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-c2a5583273a57ee32bc3dcae"></a>

## s\_globalSettings

**variable** · `s-c2a5583273a57ee32bc3dcae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L11">Original source, line 11</a>

```cpp
extern GlobalSettings* s_globalSettings = new OGlobalSettings();
```

```json
{
  "initializer": "new OGlobalSettings()",
  "qualifiers": [
    "extern"
  ],
  "role": "declaration",
  "type": "GlobalSettings"
}
```

<a id="s-1146e700fb308d1b98b779c4"></a>

## GlobalSettings::ApplyConfiguration

**method** · `s-1146e700fb308d1b98b779c4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L13">Original source, line 13</a>

```cpp
PyObject* GlobalSettings::ApplyConfiguration( PyObject* args )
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

<a id="s-138b9bc8f3c95d7f6e109e65"></a>

## args

**parameter** · `s-138b9bc8f3c95d7f6e109e65`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L13">Original source, line 13</a>

Enclosing declaration: [GlobalSettings::ApplyConfiguration](Settings.cpp.md#s-1146e700fb308d1b98b779c4)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-3ec58ac180e4341df6a04520"></a>

## pyConfig

**local** · `s-3ec58ac180e4341df6a04520`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L15">Original source, line 15</a>

Enclosing declaration: [GlobalSettings::ApplyConfiguration](Settings.cpp.md#s-1146e700fb308d1b98b779c4)

```cpp
PyObject* pyConfig;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-b96170434fc3f31420e5569d"></a>

## config

**local** · `s-b96170434fc3f31420e5569d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L20">Original source, line 20</a>

Enclosing declaration: [GlobalSettings::ApplyConfiguration](Settings.cpp.md#s-1146e700fb308d1b98b779c4)

```cpp
SettingsConfigurationPtr config(pyConfig);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(pyConfig)",
  "parenthesized_spelling": "(pyConfig)",
  "role": "declaration",
  "type": "SettingsConfigurationPtr",
  "value_declaration_evidence": [
    "s-3ec58ac180e4341df6a04520"
  ]
}
```

<a id="s-946826e37b1a114d695f523f"></a>

## Py\_RETURN\_NONE

**macro\_use** · `s-946826e37b1a114d695f523f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L32">Original source, line 32</a>

Enclosing declaration: [GlobalSettings::ApplyConfiguration](Settings.cpp.md#s-1146e700fb308d1b98b779c4)

```cpp
Py_RETURN_NONE
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-09c3aad2a15322615583409e"></a>

## GlobalSettings::GetConfiguration

**method** · `s-09c3aad2a15322615583409e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L35">Original source, line 35</a>

```cpp
PyObject* GlobalSettings::GetConfiguration( PyObject* args )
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

<a id="s-966184c6843734f0f7c804d5"></a>

## args

**parameter** · `s-966184c6843734f0f7c804d5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L35">Original source, line 35</a>

Enclosing declaration: [GlobalSettings::GetConfiguration](Settings.cpp.md#s-09c3aad2a15322615583409e)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-a29f37c75d9a1b0ec38a057d"></a>

## config

**local** · `s-a29f37c75d9a1b0ec38a057d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L37">Original source, line 37</a>

Enclosing declaration: [GlobalSettings::GetConfiguration](Settings.cpp.md#s-09c3aad2a15322615583409e)

```cpp
SettingsConfigurationPtr config = new OSettingsConfiguration();
```

```json
{
  "initializer": "new OSettingsConfiguration()",
  "role": "declaration",
  "type": "SettingsConfigurationPtr"
}
```

<a id="s-42275dd4a5eaeac2407fbdff"></a>

## GlobalSettings::GetDefaultConfiguration

**method** · `s-42275dd4a5eaeac2407fbdff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L46">Original source, line 46</a>

```cpp
PyObject* GlobalSettings::GetDefaultConfiguration( PyObject* args )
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

<a id="s-f089ff2c49b40e02abbcbab9"></a>

## args

**parameter** · `s-f089ff2c49b40e02abbcbab9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L46">Original source, line 46</a>

Enclosing declaration: [GlobalSettings::GetDefaultConfiguration](Settings.cpp.md#s-42275dd4a5eaeac2407fbdff)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-0c8a762a317ad7c993f9606b"></a>

## config

**local** · `s-0c8a762a317ad7c993f9606b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L48">Original source, line 48</a>

Enclosing declaration: [GlobalSettings::GetDefaultConfiguration](Settings.cpp.md#s-42275dd4a5eaeac2407fbdff)

```cpp
SettingsConfigurationPtr config = new OSettingsConfiguration();
```

```json
{
  "initializer": "new OSettingsConfiguration()",
  "role": "declaration",
  "type": "SettingsConfigurationPtr"
}
```

<a id="s-69fc5205b8caeb353d4affb1"></a>

## GlobalSettings::ResetConfiguration

**method** · `s-69fc5205b8caeb353d4affb1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L57">Original source, line 57</a>

```cpp
PyObject* GlobalSettings::ResetConfiguration( PyObject* args )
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

<a id="s-90f36637a14623581af9fa52"></a>

## args

**parameter** · `s-90f36637a14623581af9fa52`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L57">Original source, line 57</a>

Enclosing declaration: [GlobalSettings::ResetConfiguration](Settings.cpp.md#s-69fc5205b8caeb353d4affb1)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-113f1cbe62e2f302ea36e5f9"></a>

## Py\_RETURN\_NONE

**macro\_use** · `s-113f1cbe62e2f302ea36e5f9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings.cpp#L64">Original source, line 64</a>

Enclosing declaration: [GlobalSettings::ResetConfiguration](Settings.cpp.md#s-69fc5205b8caeb353d4affb1)

```cpp
Py_RETURN_NONE
```

```json
{
  "resolution": "external_candidate"
}
```
