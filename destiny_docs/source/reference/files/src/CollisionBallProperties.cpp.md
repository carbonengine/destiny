# src/CollisionBallProperties.cpp

Source SHA-256: `d34bbd39972304abfd5d7f205a281dca01ca5942c2601cc05c68f00a73935097`

[Catalog](../../index.md)

<a id="s-fef7eebff874445379fba132"></a>

## "CollisionBallProperties.h"

**include** · `s-fef7eebff874445379fba132`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L3">Original source, line 3</a>

```cpp
#include "CollisionBallProperties.h"
```

```text
// Copyright © 2023 CCP ehf.
```

<a id="s-7a9ce1ee6fa48c2e30737811"></a>

## "Ballpark.h"

**include** · `s-7a9ce1ee6fa48c2e30737811`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L4">Original source, line 4</a>

```cpp
#include "Ballpark.h"
```

<a id="s-3739ef89bb8ca19641d64e70"></a>

## "Settings.h"

**include** · `s-3739ef89bb8ca19641d64e70`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L5">Original source, line 5</a>

```cpp
#include "Settings.h"
```

<a id="s-1c29e52b0191199249f78907"></a>

## CollisionBallProperties::CollisionBallProperties

**constructor** · `s-1c29e52b0191199249f78907`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L7">Original source, line 7</a>

```cpp
CollisionBallProperties::CollisionBallProperties() :
	m_fuzzyDelta( 1e-4 ),
	m_ball( nullptr ),
	m_tau( -1.0 )
```

```json
{
  "role": "definition"
}
```

<a id="s-b08435bf4c6dd481785b0424"></a>

## CollisionBallProperties::Initialize

**method** · `s-b08435bf4c6dd481785b0424`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L15">Original source, line 15</a>

```cpp
void CollisionBallProperties::Initialize( Ball* _ball, double tEnd )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "_ball",
      "spelling": "Ball* _ball",
      "type": "Ball*"
    },
    {
      "default": "",
      "name": "tEnd",
      "spelling": "double tEnd",
      "type": "double"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-d4e203482853f289e4f397cf"></a>

## \_ball

**parameter** · `s-d4e203482853f289e4f397cf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L15">Original source, line 15</a>

Enclosing declaration: [CollisionBallProperties::Initialize](CollisionBallProperties.cpp.md#s-b08435bf4c6dd481785b0424)

```cpp
Ball* _ball
```

```json
{
  "type": "Ball"
}
```

<a id="s-7e164dc78a2bc80851e7a9d7"></a>

## tEnd

**parameter** · `s-7e164dc78a2bc80851e7a9d7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L15">Original source, line 15</a>

Enclosing declaration: [CollisionBallProperties::Initialize](CollisionBallProperties.cpp.md#s-b08435bf4c6dd481785b0424)

```cpp
double tEnd
```

```json
{
  "type": "double"
}
```

<a id="s-feaee5aacad1df2650657418"></a>

## CollisionBallProperties::AddImpact

**method** · `s-feaee5aacad1df2650657418`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L55">Original source, line 55</a>

```cpp
std::vector<std::pair<double, ID>> CollisionBallProperties::AddImpact( const CollisionImpact& impact )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "impact",
      "spelling": "const CollisionImpact& impact",
      "type": "const CollisionImpact&"
    }
  ],
  "role": "definition",
  "type": "std::vector<std::pair<double, ID>>"
}
```

<a id="s-f84b5374bfef54ed6cf90572"></a>

## impact

**parameter** · `s-f84b5374bfef54ed6cf90572`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L55">Original source, line 55</a>

Enclosing declaration: [CollisionBallProperties::AddImpact](CollisionBallProperties.cpp.md#s-feaee5aacad1df2650657418)

```cpp
const CollisionImpact& impact
```

```json
{
  "type": "CollisionImpact"
}
```

<a id="s-b2fb3198c2b324e1334c648f"></a>

## invalidated

**local** · `s-b2fb3198c2b324e1334c648f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L57">Original source, line 57</a>

Enclosing declaration: [CollisionBallProperties::AddImpact](CollisionBallProperties.cpp.md#s-feaee5aacad1df2650657418)

```cpp
std::vector<std::pair<double, ID>> invalidated;
```

```json
{
  "role": "declaration",
  "type": "std::vector<std::pair<double, ID>>"
}
```

<a id="s-044a3a262f4164e0af64cd25"></a>

## index

**local** · `s-044a3a262f4164e0af64cd25`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L65">Original source, line 65</a>

Enclosing declaration: [CollisionBallProperties::AddImpact](CollisionBallProperties.cpp.md#s-feaee5aacad1df2650657418)

```cpp
size_t index = m_locations.size();
```

```json
{
  "initializer": "m_locations.size()",
  "role": "declaration",
  "type": "size_t"
}
```

```text
// Start by finding the right place to put this impact and add any invalidated to the output
```

<a id="s-47a8fbf5d8408b95a9da10f0"></a>

## prevLoc

**local** · `s-47a8fbf5d8408b95a9da10f0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L96">Original source, line 96</a>

Enclosing declaration: [CollisionBallProperties::AddImpact](CollisionBallProperties.cpp.md#s-feaee5aacad1df2650657418)

```cpp
const auto& prevLoc = m_locations[index - 1];
```

```json
{
  "initializer": "m_locations[index - 1]",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// Use the previous location as a starting point
```

<a id="s-f098e65647ab0b321da79e8b"></a>

## currLoc

**local** · `s-f098e65647ab0b321da79e8b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L97">Original source, line 97</a>

Enclosing declaration: [CollisionBallProperties::AddImpact](CollisionBallProperties.cpp.md#s-feaee5aacad1df2650657418)

```cpp
auto& currLoc = m_locations[index];
```

```json
{
  "initializer": "m_locations[index]",
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-49152ad2a1291befd6e3b9ac"></a>

## CollisionBallProperties::RemoveImpact

**method** · `s-49152ad2a1291befd6e3b9ac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L120">Original source, line 120</a>

```cpp
std::vector<std::pair<double, ID>> CollisionBallProperties::RemoveImpact( double time, ID collider )
```

```json
{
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
  "role": "definition",
  "type": "std::vector<std::pair<double, ID>>"
}
```

<a id="s-f2d5ce1b537b023226d857e9"></a>

## time

**parameter** · `s-f2d5ce1b537b023226d857e9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L120">Original source, line 120</a>

Enclosing declaration: [CollisionBallProperties::RemoveImpact](CollisionBallProperties.cpp.md#s-49152ad2a1291befd6e3b9ac)

```cpp
double time
```

```json
{
  "type": "double"
}
```

<a id="s-73baf8179de67eb4a8fe024c"></a>

## collider

**parameter** · `s-73baf8179de67eb4a8fe024c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L120">Original source, line 120</a>

Enclosing declaration: [CollisionBallProperties::RemoveImpact](CollisionBallProperties.cpp.md#s-49152ad2a1291befd6e3b9ac)

```cpp
ID collider
```

```json
{
  "type": "ID"
}
```

<a id="s-44a05df429ad0f0ce5366096"></a>

## invalidated

**local** · `s-44a05df429ad0f0ce5366096`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L122">Original source, line 122</a>

Enclosing declaration: [CollisionBallProperties::RemoveImpact](CollisionBallProperties.cpp.md#s-49152ad2a1291befd6e3b9ac)

```cpp
std::vector<std::pair<double, ID>> invalidated;
```

```json
{
  "role": "declaration",
  "type": "std::vector<std::pair<double, ID>>"
}
```

<a id="s-c086c1fdc87b82454885f0f0"></a>

## index

**local** · `s-c086c1fdc87b82454885f0f0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L125">Original source, line 125</a>

Enclosing declaration: [CollisionBallProperties::RemoveImpact](CollisionBallProperties.cpp.md#s-49152ad2a1291befd6e3b9ac)

```cpp
size_t index = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "size_t"
}
```

```text
// Make sure this impact exists in our history
```

<a id="s-d73122e067a8aefccedb958c"></a>

## found

**local** · `s-d73122e067a8aefccedb958c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L126">Original source, line 126</a>

Enclosing declaration: [CollisionBallProperties::RemoveImpact](CollisionBallProperties.cpp.md#s-49152ad2a1291befd6e3b9ac)

```cpp
bool found = true;
```

```json
{
  "initializer": "true",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-8c51506561bf096d8866aed9"></a>

## i

**local** · `s-8c51506561bf096d8866aed9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L128">Original source, line 128</a>

Enclosing declaration: [CollisionBallProperties::RemoveImpact](CollisionBallProperties.cpp.md#s-49152ad2a1291befd6e3b9ac)

```cpp
size_t i = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-80f6adbabe0c7462198e584f"></a>

## i

**local** · `s-80f6adbabe0c7462198e584f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L155">Original source, line 155</a>

Enclosing declaration: [CollisionBallProperties::RemoveImpact](CollisionBallProperties.cpp.md#s-49152ad2a1291befd6e3b9ac)

```cpp
size_t i = index + 1;
```

```json
{
  "initializer": "index + 1",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-1a1f9d9d10a7d0e6dd230c53"></a>

## CollisionBallProperties::CalculateEnd

**method** · `s-1a1f9d9d10a7d0e6dd230c53`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L168">Original source, line 168</a>

```cpp
void CollisionBallProperties::CalculateEnd()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

<a id="s-cb910843d699f21a739cf4e5"></a>

## prevLoc

**local** · `s-cb910843d699f21a739cf4e5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L173">Original source, line 173</a>

Enclosing declaration: [CollisionBallProperties::CalculateEnd](CollisionBallProperties.cpp.md#s-1a1f9d9d10a7d0e6dd230c53)

```cpp
const auto& prevLoc = m_locations.back();
```

```json
{
  "initializer": "m_locations.back()",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-e8269091441644388757bb3d"></a>

## currLoc

**local** · `s-e8269091441644388757bb3d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L176">Original source, line 176</a>

Enclosing declaration: [CollisionBallProperties::CalculateEnd](CollisionBallProperties.cpp.md#s-1a1f9d9d10a7d0e6dd230c53)

```cpp
auto& currLoc = m_locations.back();
```

```json
{
  "initializer": "m_locations.back()",
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-b676abb3e7c5cfb6e860682f"></a>

## CollisionBallProperties::IgnoreCollision

**method** · `s-b676abb3e7c5cfb6e860682f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L198">Original source, line 198</a>

```cpp
bool CollisionBallProperties::IgnoreCollision( ID colliderID, double timeOfImpact )
```

```json
{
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
  "role": "definition",
  "type": "bool"
}
```

<a id="s-1f6a890fbeb592370edd512c"></a>

## colliderID

**parameter** · `s-1f6a890fbeb592370edd512c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L198">Original source, line 198</a>

Enclosing declaration: [CollisionBallProperties::IgnoreCollision](CollisionBallProperties.cpp.md#s-b676abb3e7c5cfb6e860682f)

```cpp
ID colliderID
```

```json
{
  "type": "ID"
}
```

<a id="s-66b3a7d519d7d692e9a4fbe5"></a>

## timeOfImpact

**parameter** · `s-66b3a7d519d7d692e9a4fbe5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L198">Original source, line 198</a>

Enclosing declaration: [CollisionBallProperties::IgnoreCollision](CollisionBallProperties.cpp.md#s-b676abb3e7c5cfb6e860682f)

```cpp
double timeOfImpact
```

```json
{
  "type": "double"
}
```

<a id="s-eec804c7857deda22b1641d3"></a>

## rit

**local** · `s-eec804c7857deda22b1641d3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L204">Original source, line 204</a>

Enclosing declaration: [CollisionBallProperties::IgnoreCollision](CollisionBallProperties.cpp.md#s-b676abb3e7c5cfb6e860682f)

```cpp
auto rit = m_locations.rbegin() + 1;
```

```json
{
  "initializer": "m_locations.rbegin() + 1",
  "role": "declaration",
  "type": "auto"
}
```

```text
// See if we already have an impact with the collider at this point.
```

<a id="s-e4d486c6b3643ec1ddef53b0"></a>

## timeLowerBound

**local** · `s-e4d486c6b3643ec1ddef53b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L205">Original source, line 205</a>

Enclosing declaration: [CollisionBallProperties::IgnoreCollision](CollisionBallProperties.cpp.md#s-b676abb3e7c5cfb6e860682f)

```cpp
const double timeLowerBound = rit->time - m_fuzzyDelta;
```

```json
{
  "initializer": "rit->time - m_fuzzyDelta",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-fdcfcd6ba3bd2921ad01caeb"></a>

## CollisionBallProperties::FindLocationsIndex

**method** · `s-fdcfcd6ba3bd2921ad01caeb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L216">Original source, line 216</a>

```cpp
size_t CollisionBallProperties::FindLocationsIndex( double time )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "time",
      "spelling": "double time",
      "type": "double"
    }
  ],
  "role": "definition",
  "type": "size_t"
}
```

<a id="s-477b891f362cbe87a96b6407"></a>

## time

**parameter** · `s-477b891f362cbe87a96b6407`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L216">Original source, line 216</a>

Enclosing declaration: [CollisionBallProperties::FindLocationsIndex](CollisionBallProperties.cpp.md#s-fdcfcd6ba3bd2921ad01caeb)

```cpp
double time
```

```json
{
  "type": "double"
}
```

<a id="s-3694fc66c9f30b73a5d55200"></a>

## index

**local** · `s-3694fc66c9f30b73a5d55200`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L219">Original source, line 219</a>

Enclosing declaration: [CollisionBallProperties::FindLocationsIndex](CollisionBallProperties.cpp.md#s-fdcfcd6ba3bd2921ad01caeb)

```cpp
size_t index = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "size_t"
}
```

```text
// No need to do anything fancy because the maximum size is small.
```

<a id="s-56e2dcb3d06a818400fc05b8"></a>

## CollisionBallProperties::CalculatePosition

**method** · `s-56e2dcb3d06a818400fc05b8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L230">Original source, line 230</a>

```cpp
void CollisionBallProperties::CalculatePosition( Vector3d& position, Vector3d& velocity, double time )
```

```json
{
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
  "role": "definition",
  "type": "void"
}
```

<a id="s-0415990e5661fc38c4acb68d"></a>

## position

**parameter** · `s-0415990e5661fc38c4acb68d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L230">Original source, line 230</a>

Enclosing declaration: [CollisionBallProperties::CalculatePosition](CollisionBallProperties.cpp.md#s-56e2dcb3d06a818400fc05b8)

```cpp
Vector3d& position
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-4491a87327a9d3fd59ce6e4c"></a>

## velocity

**parameter** · `s-4491a87327a9d3fd59ce6e4c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L230">Original source, line 230</a>

Enclosing declaration: [CollisionBallProperties::CalculatePosition](CollisionBallProperties.cpp.md#s-56e2dcb3d06a818400fc05b8)

```cpp
Vector3d& velocity
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-e4e581b0a78829dcd38fa7a7"></a>

## time

**parameter** · `s-e4e581b0a78829dcd38fa7a7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L230">Original source, line 230</a>

Enclosing declaration: [CollisionBallProperties::CalculatePosition](CollisionBallProperties.cpp.md#s-56e2dcb3d06a818400fc05b8)

```cpp
double time
```

```json
{
  "type": "double"
}
```

<a id="s-c01a5cab0987cf626233eba4"></a>

## i

**local** · `s-c01a5cab0987cf626233eba4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L233">Original source, line 233</a>

Enclosing declaration: [CollisionBallProperties::CalculatePosition](CollisionBallProperties.cpp.md#s-56e2dcb3d06a818400fc05b8)

```cpp
size_t i = FindLocationsIndex( time );
```

```json
{
  "initializer": "FindLocationsIndex( time )",
  "role": "declaration",
  "type": "size_t"
}
```

```text
// Find the index
```

<a id="s-cc49be17abafb82cb0b68bfd"></a>

## CollisionBallProperties::CalculateRotation

**method** · `s-cc49be17abafb82cb0b68bfd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L246">Original source, line 246</a>

```cpp
void CollisionBallProperties::CalculateRotation( Quaternion& rotation, Vector3& omega, double time )
```

```json
{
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
  "role": "definition",
  "type": "void"
}
```

<a id="s-5954c70f9d5b33aa8af0f73a"></a>

## rotation

**parameter** · `s-5954c70f9d5b33aa8af0f73a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L246">Original source, line 246</a>

Enclosing declaration: [CollisionBallProperties::CalculateRotation](CollisionBallProperties.cpp.md#s-cc49be17abafb82cb0b68bfd)

```cpp
Quaternion& rotation
```

```json
{
  "type": "Quaternion"
}
```

<a id="s-e1af8c235716606070ff44ed"></a>

## omega

**parameter** · `s-e1af8c235716606070ff44ed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L246">Original source, line 246</a>

Enclosing declaration: [CollisionBallProperties::CalculateRotation](CollisionBallProperties.cpp.md#s-cc49be17abafb82cb0b68bfd)

```cpp
Vector3& omega
```

```json
{
  "type": "Vector3"
}
```

<a id="s-227b292245c1abe6bbe016d4"></a>

## time

**parameter** · `s-227b292245c1abe6bbe016d4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L246">Original source, line 246</a>

Enclosing declaration: [CollisionBallProperties::CalculateRotation](CollisionBallProperties.cpp.md#s-cc49be17abafb82cb0b68bfd)

```cpp
double time
```

```json
{
  "type": "double"
}
```

<a id="s-241a94ee4a4c3149141077da"></a>

## i

**local** · `s-241a94ee4a4c3149141077da`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionBallProperties.cpp#L249">Original source, line 249</a>

Enclosing declaration: [CollisionBallProperties::CalculateRotation](CollisionBallProperties.cpp.md#s-cc49be17abafb82cb0b68bfd)

```cpp
size_t i = FindLocationsIndex( time );
```

```json
{
  "initializer": "FindLocationsIndex( time )",
  "role": "declaration",
  "type": "size_t"
}
```

```text
// Find the index
```
