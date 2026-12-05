# src/Settings\_Blue.cpp

Source SHA-256: `7d0bceba8440594504a9d972a1b0e8c6b4255602fe4525ff790e68bb87a1d553`

[Catalog](../../index.md)

<a id="s-dfbd70695b285bdf331a230a"></a>

## "StdAfx.h"

**include** · `s-dfbd70695b285bdf331a230a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2023 CCP ehf.
```

<a id="s-0e9a4bee3c719987b2d9c79f"></a>

## "Settings.h"

**include** · `s-0e9a4bee3c719987b2d9c79f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L4">Original source, line 4</a>

```cpp
#include "Settings.h"
```

<a id="s-a4068b7b3a17755dc28c335e"></a>

## BLUE\_DEFINE

**macro\_use** · `s-a4068b7b3a17755dc28c335e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L6">Original source, line 6</a>

```cpp
BLUE_DEFINE( GlobalSettings )
```

```json
{
  "arguments": [
    "GlobalSettings"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-91a1fe4e32b1280b68e1aacf"></a>

## GlobalSettings::ExposeToBlue

**method** · `s-91a1fe4e32b1280b68e1aacf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L8">Original source, line 8</a>

```cpp
const Be::ClassInfo* GlobalSettings::ExposeToBlue()
```

```json
{
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "Be::ClassInfo"
}
```

<a id="s-edec6aab3c75f7d1e8375c5c"></a>

## EXPOSURE\_BEGIN

**macro\_use** · `s-edec6aab3c75f7d1e8375c5c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L10">Original source, line 10</a>

Enclosing declaration: [GlobalSettings::ExposeToBlue](Settings_Blue.cpp.md#s-91a1fe4e32b1280b68e1aacf)

```cpp
EXPOSURE_BEGIN( GlobalSettings, "Use this to configure the destiny module" )
```

```json
{
  "arguments": [
    "GlobalSettings",
    "\"Use this to configure the destiny module\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-15698d996c7163980f59c357"></a>

## MAP\_INTERFACE

**macro\_use** · `s-15698d996c7163980f59c357`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L11">Original source, line 11</a>

Enclosing declaration: [GlobalSettings::ExposeToBlue](Settings_Blue.cpp.md#s-91a1fe4e32b1280b68e1aacf)

```cpp
MAP_INTERFACE( IRoot )
```

```json
{
  "arguments": [
    "IRoot"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-2a7d4b8d77fce72d023b849d"></a>

## MAP\_INTERFACE

**macro\_use** · `s-2a7d4b8d77fce72d023b849d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L12">Original source, line 12</a>

Enclosing declaration: [GlobalSettings::ExposeToBlue](Settings_Blue.cpp.md#s-91a1fe4e32b1280b68e1aacf)

```cpp
MAP_INTERFACE( GlobalSettings )
```

```json
{
  "arguments": [
    "GlobalSettings"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-cce8c33bb3d954bdede1e742"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-cce8c33bb3d954bdede1e742`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L13">Original source, line 13</a>

Enclosing declaration: [GlobalSettings::ExposeToBlue](Settings_Blue.cpp.md#s-91a1fe4e32b1280b68e1aacf)

```cpp
MAP_METHOD_AS_METHOD( "Apply", ApplyConfiguration, "Pass in an instance of destiny.SettingsConfiguration to configure global settings." )
```

```json
{
  "arguments": [
    "\"Apply\"",
    "ApplyConfiguration",
    "\"Pass in an instance of destiny.SettingsConfiguration to configure global settings.\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-d95d22d2ed8ee2929f4e8adb"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-d95d22d2ed8ee2929f4e8adb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L14">Original source, line 14</a>

Enclosing declaration: [GlobalSettings::ExposeToBlue](Settings_Blue.cpp.md#s-91a1fe4e32b1280b68e1aacf)

```cpp
MAP_METHOD_AS_METHOD( "Get", GetConfiguration, "Get the current global settings configuration." )
```

```json
{
  "arguments": [
    "\"Get\"",
    "GetConfiguration",
    "\"Get the current global settings configuration.\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-02251eb513f9096e47112eb2"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-02251eb513f9096e47112eb2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L15">Original source, line 15</a>

Enclosing declaration: [GlobalSettings::ExposeToBlue](Settings_Blue.cpp.md#s-91a1fe4e32b1280b68e1aacf)

```cpp
MAP_METHOD_AS_METHOD( "GetDefault", GetDefaultConfiguration, "Get the default global settings configuration." )
```

```json
{
  "arguments": [
    "\"GetDefault\"",
    "GetDefaultConfiguration",
    "\"Get the default global settings configuration.\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-9289396e4235d55561332d84"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-9289396e4235d55561332d84`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L16">Original source, line 16</a>

Enclosing declaration: [GlobalSettings::ExposeToBlue](Settings_Blue.cpp.md#s-91a1fe4e32b1280b68e1aacf)

```cpp
MAP_METHOD_AS_METHOD( "Reset", ResetConfiguration, "Reset the current global settings configuration to the default values." )
```

```json
{
  "arguments": [
    "\"Reset\"",
    "ResetConfiguration",
    "\"Reset the current global settings configuration to the default values.\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-82e019287de119fd8d45d2f9"></a>

## EXPOSURE\_END

**macro\_use** · `s-82e019287de119fd8d45d2f9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L17">Original source, line 17</a>

Enclosing declaration: [GlobalSettings::ExposeToBlue](Settings_Blue.cpp.md#s-91a1fe4e32b1280b68e1aacf)

```cpp
EXPOSURE_END()
```

```json
{
  "arguments": [
    ""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b5f135ee32c1d84e2e45dab0"></a>

## BLUE\_DEFINE

**macro\_use** · `s-b5f135ee32c1d84e2e45dab0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L20">Original source, line 20</a>

```cpp
BLUE_DEFINE( SettingsConfiguration )
```

```json
{
  "arguments": [
    "SettingsConfiguration"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-0f049c9b883854cb65327ef1"></a>

## SettingsConfiguration::ExposeToBlue

**method** · `s-0f049c9b883854cb65327ef1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L22">Original source, line 22</a>

```cpp
const Be::ClassInfo* SettingsConfiguration::ExposeToBlue()
```

```json
{
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "Be::ClassInfo"
}
```

<a id="s-88959f06570507b0dd4f399b"></a>

## EXPOSURE\_BEGIN

**macro\_use** · `s-88959f06570507b0dd4f399b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L24">Original source, line 24</a>

Enclosing declaration: [SettingsConfiguration::ExposeToBlue](Settings_Blue.cpp.md#s-0f049c9b883854cb65327ef1)

```cpp
EXPOSURE_BEGIN( SettingsConfiguration, "Pass an instance of this to destiny.settings.Configure() to apply a settings configuration" )
```

```json
{
  "arguments": [
    "SettingsConfiguration",
    "\"Pass an instance of this to destiny.settings.Configure() to apply a settings configuration\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-fb6d4fd14551b640342bbbd0"></a>

## MAP\_INTERFACE

**macro\_use** · `s-fb6d4fd14551b640342bbbd0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L25">Original source, line 25</a>

Enclosing declaration: [SettingsConfiguration::ExposeToBlue](Settings_Blue.cpp.md#s-0f049c9b883854cb65327ef1)

```cpp
MAP_INTERFACE( IRoot )
```

```json
{
  "arguments": [
    "IRoot"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3368651f2d87658c7f182133"></a>

## MAP\_INTERFACE

**macro\_use** · `s-3368651f2d87658c7f182133`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L26">Original source, line 26</a>

Enclosing declaration: [SettingsConfiguration::ExposeToBlue](Settings_Blue.cpp.md#s-0f049c9b883854cb65327ef1)

```cpp
MAP_INTERFACE( SettingsConfiguration )
```

```json
{
  "arguments": [
    "SettingsConfiguration"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-384222d34d750a3f00f77f71"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-384222d34d750a3f00f77f71`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L27">Original source, line 27</a>

Enclosing declaration: [SettingsConfiguration::ExposeToBlue](Settings_Blue.cpp.md#s-0f049c9b883854cb65327ef1)

```cpp
MAP_ATTRIBUTE
		(
			"collisionMaxIterations",
			m_collisionMaxIterations,
			"The maximum number of collision iterations (assuming iterative collision is enabled). "
			"Recommended value >= 10, at 5 agile ships are known to fly through thin boxes.",
			 Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"collisionMaxIterations\"",
    "m_collisionMaxIterations",
    "\"The maximum number of collision iterations (assuming iterative collision is enabled). \"\n\t\t\t\"Recommended value >= 10, at 5 agile ships are known to fly through thin boxes.\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-590f92168001a5d848d5b7d9"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-590f92168001a5d848d5b7d9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L35">Original source, line 35</a>

Enclosing declaration: [SettingsConfiguration::ExposeToBlue](Settings_Blue.cpp.md#s-0f049c9b883854cb65327ef1)

```cpp
MAP_ATTRIBUTE
		(
			"useIterativeCollision",
			m_useIterativeCollision,
			"Boolean flag to enable/disable iterative collision",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"useIterativeCollision\"",
    "m_useIterativeCollision",
    "\"Boolean flag to enable/disable iterative collision\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bfcebcf07b1350c59d89f160"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-bfcebcf07b1350c59d89f160`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L42">Original source, line 42</a>

Enclosing declaration: [SettingsConfiguration::ExposeToBlue](Settings_Blue.cpp.md#s-0f049c9b883854cb65327ef1)

```cpp
MAP_ATTRIBUTE
		(
			"useDynamicalOrientation",
			m_useDynamicalOrientation,
			"Boolean flag to enable/disable dynamical orientation",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"useDynamicalOrientation\"",
    "m_useDynamicalOrientation",
    "\"Boolean flag to enable/disable dynamical orientation\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bdac9b5278a49a597150e8a8"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-bdac9b5278a49a597150e8a8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L49">Original source, line 49</a>

Enclosing declaration: [SettingsConfiguration::ExposeToBlue](Settings_Blue.cpp.md#s-0f049c9b883854cb65327ef1)

```cpp
MAP_ATTRIBUTE
		(
			"disableDynamicalOrientationForMissiles",
			m_disableDynamicalOrientationForMissiles,
			"Boolean flag to disable dynamical orientation for missiles (if dynamical orientation is enabled).",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"disableDynamicalOrientationForMissiles\"",
    "m_disableDynamicalOrientationForMissiles",
    "\"Boolean flag to disable dynamical orientation for missiles (if dynamical orientation is enabled).\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8805192a8a654e164db7268a"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-8805192a8a654e164db7268a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L56">Original source, line 56</a>

Enclosing declaration: [SettingsConfiguration::ExposeToBlue](Settings_Blue.cpp.md#s-0f049c9b883854cb65327ef1)

```cpp
MAP_ATTRIBUTE
		(
			"useNewOrbit",
			m_useNewOrbit,
			"Use the new orbit behavior",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"useNewOrbit\"",
    "m_useNewOrbit",
    "\"Use the new orbit behavior\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-04bc3f19c5382cbdaa85d703"></a>

## EXPOSURE\_END

**macro\_use** · `s-04bc3f19c5382cbdaa85d703`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L63">Original source, line 63</a>

Enclosing declaration: [SettingsConfiguration::ExposeToBlue](Settings_Blue.cpp.md#s-0f049c9b883854cb65327ef1)

```cpp
EXPOSURE_END()
```

```json
{
  "arguments": [
    ""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-9612ab4bfe0c2a73e18efaf1"></a>

## BLUE\_REGISTER\_GLOBAL\_AS\_MODULE\_OBJECT

**macro\_use** · `s-9612ab4bfe0c2a73e18efaf1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Settings_Blue.cpp#L66">Original source, line 66</a>

```cpp
BLUE_REGISTER_GLOBAL_AS_MODULE_OBJECT( "settings", s_globalSettings )
```

```json
{
  "arguments": [
    "\"settings\"",
    "s_globalSettings"
  ],
  "resolution": "recognized_source_form"
}
```
