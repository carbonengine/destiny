# src/Ball\_Blue.cpp

Source SHA-256: `cff5977cfabb09dfc69de51b90470ea5329ea8bc22971dada402f06db9fd018b`

[Catalog](../../index.md)

<a id="s-5ed8c8d96424171ac025ddd5"></a>

## "StdAfx.h"

**include** · `s-5ed8c8d96424171ac025ddd5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2014 CCP ehf.
```

<a id="s-442dc5c825c48b5e728863fc"></a>

## "Ball.h"

**include** · `s-442dc5c825c48b5e728863fc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L5">Original source, line 5</a>

```cpp
#include "Ball.h"
```

<a id="s-9949be1c441eae495d1bf803"></a>

## "Ballpark.h"

**include** · `s-9949be1c441eae495d1bf803`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L6">Original source, line 6</a>

```cpp
#include "Ballpark.h"
```

<a id="s-56f0fb75b84adf34c498c1dc"></a>

## Ball::ExposeToBlue

**method** · `s-56f0fb75b84adf34c498c1dc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L8">Original source, line 8</a>

```cpp
const Be::ClassInfo* Ball::ExposeToBlue()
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

<a id="s-2a515a6bfe638e45cae283f7"></a>

## EXPOSURE\_BEGIN

**macro\_use** · `s-2a515a6bfe638e45cae283f7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L11">Original source, line 11</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
EXPOSURE_BEGIN(Ball, "")
```

```json
{
  "arguments": [
    "Ball",
    "\"\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-918aeb5ab906e113e8943258"></a>

## MAP\_INTERFACE

**macro\_use** · `s-918aeb5ab906e113e8943258`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L12">Original source, line 12</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_INTERFACE(INotify)
```

```json
{
  "arguments": [
    "INotify"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-08e58b4f1dc12ef0ea8aa00b"></a>

## MAP\_INTERFACE

**macro\_use** · `s-08e58b4f1dc12ef0ea8aa00b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L13">Original source, line 13</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_INTERFACE(IBall)
```

```json
{
  "arguments": [
    "IBall"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-46b5788f93dec98a10736658"></a>

## MAP\_INTERFACE

**macro\_use** · `s-46b5788f93dec98a10736658`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L14">Original source, line 14</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_INTERFACE(Ball)
```

```json
{
  "arguments": [
    "Ball"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7f1a16210e58753796d72b26"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-7f1a16210e58753796d72b26`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L19">Original source, line 19</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"id",
			mId,
			"id of ball",
			Be::READ| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"id\"",
    "mId",
    "\"id of ball\"",
    "Be::READ| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-ce021bdb6153129193539f41"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-ce021bdb6153129193539f41`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L29">Original source, line 29</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"mass",
			mMass,
			"Mass of ball (kg)",
			Be::READWRITE | Be::NOTIFY| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"mass\"",
    "mMass",
    "\"Mass of ball (kg)\"",
    "Be::READWRITE | Be::NOTIFY| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a5a7083b1928815d2e948221"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-a5a7083b1928815d2e948221`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L39">Original source, line 39</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"radius",
			mRadius,
			"Radius of ball (m)",
			Be::READWRITE | Be::NOTIFY| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"radius\"",
    "mRadius",
    "\"Radius of ball (m)\"",
    "Be::READWRITE | Be::NOTIFY| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-0166fccfe22ef7ae09757041"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-0166fccfe22ef7ae09757041`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L49">Original source, line 49</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"maxVelocity",
			mMaxVel,
			"Maximum velocity of ball (m/s)",
			Be::READWRITE | Be::NOTIFY| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"maxVelocity\"",
    "mMaxVel",
    "\"Maximum velocity of ball (m/s)\"",
    "Be::READWRITE | Be::NOTIFY| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-02022c3a53cb4c4167cbc93d"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-02022c3a53cb4c4167cbc93d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L59">Original source, line 59</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE(
			"maxAngularVelocity",
			mMaxAngVel,
			"Maximum angular velocity of ball (rad/s)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST )
```

```json
{
  "arguments": [
    "\"maxAngularVelocity\"",
    "mMaxAngVel",
    "\"Maximum angular velocity of ball (rad/s)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e7a20324bdb173ccb2a8dbee"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-e7a20324bdb173ccb2a8dbee`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L67">Original source, line 67</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"isFree",
			isFree,
			"True if ball is free to move",
			Be::READWRITE | Be::NOTIFY| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"isFree\"",
    "isFree",
    "\"True if ball is free to move\"",
    "Be::READWRITE | Be::NOTIFY| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a2819b05fee89de831a48e47"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-a2819b05fee89de831a48e47`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L77">Original source, line 77</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"isGlobal",
			isGlobal,
			"True if ball should be visible from all",
			Be::READWRITE | Be::NOTIFY| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"isGlobal\"",
    "isGlobal",
    "\"True if ball should be visible from all\"",
    "Be::READWRITE | Be::NOTIFY| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-9720e220b86cd644719ee0d7"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-9720e220b86cd644719ee0d7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L87">Original source, line 87</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"isMassive",
			isMassive,
			"True if ball is solid",
			Be::READWRITE | Be::NOTIFY| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"isMassive\"",
    "isMassive",
    "\"True if ball is solid\"",
    "Be::READWRITE | Be::NOTIFY| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6d35a858adbc9e306fe6a863"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-6d35a858adbc9e306fe6a863`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L97">Original source, line 97</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"isInteractive",
			isInteractive,
			"True if ball is interactive",
			Be::READWRITE | Be::NOTIFY| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"isInteractive\"",
    "isInteractive",
    "\"True if ball is interactive\"",
    "Be::READWRITE | Be::NOTIFY| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e7bf12c03f5d98bf0d69cedf"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-e7bf12c03f5d98bf0d69cedf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L107">Original source, line 107</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"isCloaked",
			isCloaked,
			"True if ball is cloaked",
			Be::READWRITE | Be::NOTIFY| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"isCloaked\"",
    "isCloaked",
    "\"True if ball is cloaked\"",
    "Be::READWRITE | Be::NOTIFY| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-1953c65fe8600c59165c5121"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-1953c65fe8600c59165c5121`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L117">Original source, line 117</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"isMoribund",
			isMoribund,
			"True if ball is moribund",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"isMoribund\"",
    "isMoribund",
    "\"True if ball is moribund\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-21b193fc0b7971f3b9db3b0e"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-21b193fc0b7971f3b9db3b0e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L127">Original source, line 127</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"harmonic",
			mHarmonic,
			"Shield harmonic value of ball",
			Be::READWRITE | Be::NOTIFY| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"harmonic\"",
    "mHarmonic",
    "\"Shield harmonic value of ball\"",
    "Be::READWRITE | Be::NOTIFY| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-0cce95af54847dcded6bfbeb"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-0cce95af54847dcded6bfbeb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L137">Original source, line 137</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"corporationID",
			mCorporationID,
			"corporation ID of ball",
			Be::READWRITE | Be::NOTIFY| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"corporationID\"",
    "mCorporationID",
    "\"corporation ID of ball\"",
    "Be::READWRITE | Be::NOTIFY| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bfcfeb2a7af4d7119c217da4"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-bfcfeb2a7af4d7119c217da4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L147">Original source, line 147</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"allianceID",
			mAllianceID,
			"alliance ID of ball",
			Be::READWRITE | Be::NOTIFY| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"allianceID\"",
    "mAllianceID",
    "\"alliance ID of ball\"",
    "Be::READWRITE | Be::NOTIFY| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b6a4ceaa4eb854c57fc98f6d"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-b6a4ceaa4eb854c57fc98f6d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L157">Original source, line 157</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"x",
			mNewPos.x,
			"x position of ball (m)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"x\"",
    "mNewPos.x",
    "\"x position of ball (m)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bf2eab9e61cd984877736e91"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-bf2eab9e61cd984877736e91`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L167">Original source, line 167</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"y",
			mNewPos.y,
			"y position of ball (m)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"y\"",
    "mNewPos.y",
    "\"y position of ball (m)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bfde8f43fb4162fe51112174"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-bfde8f43fb4162fe51112174`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L178">Original source, line 178</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"z",
			mNewPos.z,
			"z position of ball (m)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"z\"",
    "mNewPos.z",
    "\"z position of ball (m)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-ea095f4f64e6762647040dca"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-ea095f4f64e6762647040dca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L189">Original source, line 189</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"vx",
			mNewVel.x,
			"x velocity of ball (m/s)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"vx\"",
    "mNewVel.x",
    "\"x velocity of ball (m/s)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-79f6416e3fbf8b3fa568a019"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-79f6416e3fbf8b3fa568a019`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L200">Original source, line 200</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"vy",
			mNewVel.y,
			"y velocity of ball (m/s)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"vy\"",
    "mNewVel.y",
    "\"y velocity of ball (m/s)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4332a3b3397e3b5436582dd0"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-4332a3b3397e3b5436582dd0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L211">Original source, line 211</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"vz",
			mNewVel.z,
			"z velocity of ball (m/s)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"vz\"",
    "mNewVel.z",
    "\"z velocity of ball (m/s)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5ecf1afe724cab19302e6bb4"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-5ecf1afe724cab19302e6bb4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L221">Original source, line 221</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE(
			"wx",
			mNewAngVel.x,
			"x angular velocity of ball (rad/s)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST )
```

```json
{
  "arguments": [
    "\"wx\"",
    "mNewAngVel.x",
    "\"x angular velocity of ball (rad/s)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6fca8340883f1cf497e3ed97"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-6fca8340883f1cf497e3ed97`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L229">Original source, line 229</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE(
			"wy",
			mNewAngVel.y,
			"y angular velocity of ball (rad/s)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST )
```

```json
{
  "arguments": [
    "\"wy\"",
    "mNewAngVel.y",
    "\"y angular velocity of ball (rad/s)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-65e176001a97fec969ca9233"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-65e176001a97fec969ca9233`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L237">Original source, line 237</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE(
			"wz",
			mNewAngVel.z,
			"z angular velocity of ball (rad/s)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST )
```

```json
{
  "arguments": [
    "\"wz\"",
    "mNewAngVel.z",
    "\"z angular velocity of ball (rad/s)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-d9cf7de2e606a1cfff68f670"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-d9cf7de2e606a1cfff68f670`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L245">Original source, line 245</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE(
			"rx",
			mNewRot.x,
			"x component of rotation quaternion",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST )
```

```json
{
  "arguments": [
    "\"rx\"",
    "mNewRot.x",
    "\"x component of rotation quaternion\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8a4464d0b05914f11d6895d4"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-8a4464d0b05914f11d6895d4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L253">Original source, line 253</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE(
			"ry",
			mNewRot.y,
			"y component of rotation quaternion",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST )
```

```json
{
  "arguments": [
    "\"ry\"",
    "mNewRot.y",
    "\"y component of rotation quaternion\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-69a465294ca1bbf162877ab4"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-69a465294ca1bbf162877ab4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L261">Original source, line 261</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE(
			"rz",
			mNewRot.z,
			"z component of rotation quaternion",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST )
```

```json
{
  "arguments": [
    "\"rz\"",
    "mNewRot.z",
    "\"z component of rotation quaternion\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-c1254a36acc60b8f09a285f5"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-c1254a36acc60b8f09a285f5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L269">Original source, line 269</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE(
			"rw",
			mNewRot.w,
			"w component of rotation quaternion",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST )
```

```json
{
  "arguments": [
    "\"rw\"",
    "mNewRot.w",
    "\"w component of rotation quaternion\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-da0752477a3e357d228dbe23"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-da0752477a3e357d228dbe23`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L277">Original source, line 277</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"yaw",
			mNewYaw,
			"Yaw of ball",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"yaw\"",
    "mNewYaw",
    "\"Yaw of ball\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-08592a3f19daf45eb7ab48bd"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-08592a3f19daf45eb7ab48bd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L287">Original source, line 287</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"pitch",
			mNewPitch,
			"Pitch of ball",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"pitch\"",
    "mNewPitch",
    "\"Pitch of ball\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-c4dcae92e07ec2b41917c2af"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-c4dcae92e07ec2b41917c2af`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L297">Original source, line 297</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"roll",
			mNewRoll,
			"Roll of ball",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"roll\"",
    "mNewRoll",
    "\"Roll of ball\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-0f895b832fdf84f4b8ae49c9"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-0f895b832fdf84f4b8ae49c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L308">Original source, line 308</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"Agility",
			mAgility,
			"Agility modifier of ship",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"Agility\"",
    "mAgility",
    "\"Agility modifier of ship\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-23a8c1adaa17af7efb96ade6"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-23a8c1adaa17af7efb96ade6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L319">Original source, line 319</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE(
			"RotationalAgility",
			mRotAgility,
			"Rotational agility modifier of ship",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST )
```

```json
{
  "arguments": [
    "\"RotationalAgility\"",
    "mRotAgility",
    "\"Rotational agility modifier of ship\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-80a80e1ba7ae979d1e398302"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-80a80e1ba7ae979d1e398302`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L327">Original source, line 327</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"speedFraction",
			mSpeedFraction,
			"Cruise velocity as a fraction of maximum velocity",
			Be::READWRITE | Be::NOTIFY| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"speedFraction\"",
    "mSpeedFraction",
    "\"Cruise velocity as a fraction of maximum velocity\"",
    "Be::READWRITE | Be::NOTIFY| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-d31b32425d3a64a19011b63f"></a>

## MAP\_ATTRIBUTE\_WITH\_CHOOSER

**macro\_use** · `s-d31b32425d3a64a19011b63f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L336">Original source, line 336</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE_WITH_CHOOSER
		(
			"mode",
			mMode,
			"Dynamic mode of ball",
			Be::READ| Be::ENUM| Be::PERSIST,
			DstBallMode
		)
```

```json
{
  "arguments": [
    "\"mode\"",
    "mMode",
    "\"Dynamic mode of ball\"",
    "Be::READ| Be::ENUM| Be::PERSIST",
    "DstBallMode"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-1b4c8b4106393aa6fbde93cf"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-1b4c8b4106393aa6fbde93cf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L347">Original source, line 347</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"gotoX",
			mGoto.x,
			"x destination of ball (m)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"gotoX\"",
    "mGoto.x",
    "\"x destination of ball (m)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-cb628a43f1280e34cb1d1caa"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-cb628a43f1280e34cb1d1caa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L357">Original source, line 357</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"gotoY",
			mGoto.y,
			"y destination of ball (m)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"gotoY\"",
    "mGoto.y",
    "\"y destination of ball (m)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-225479a007edb3bd31910edf"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-225479a007edb3bd31910edf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L367">Original source, line 367</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"gotoZ",
			mGoto.z,
			"z destination of ball (m)",
			Be::READWRITE | Be::NOTIFY | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"gotoZ\"",
    "mGoto.z",
    "\"z destination of ball (m)\"",
    "Be::READWRITE | Be::NOTIFY | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e16c88c64de41f9bb661e1a9"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-e16c88c64de41f9bb661e1a9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L376">Original source, line 376</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"followId",
			mFollowId,
			"id of ball",
			Be::READ| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"followId\"",
    "mFollowId",
    "\"id of ball\"",
    "Be::READ| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7a3bbc3cb888b248953c2bec"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-7a3bbc3cb888b248953c2bec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L386">Original source, line 386</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"followRange",
			mFollowRange,
			"range of follow",
			Be::READ| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"followRange\"",
    "mFollowRange",
    "\"range of follow\"",
    "Be::READ| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-91a0c6dfb8aee31325556776"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-91a0c6dfb8aee31325556776`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L398">Original source, line 398</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"ownerId",
			mOwnerId,
			"id of ball",
			Be::READWRITE| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"ownerId\"",
    "mOwnerId",
    "\"id of ball\"",
    "Be::READWRITE| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-0e8e0016cddce4b90f97d155"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-0e8e0016cddce4b90f97d155`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L408">Original source, line 408</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"effectStamp",
			mEffectStamp,
			"time stamp of effect",
			Be::READ| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"effectStamp\"",
    "mEffectStamp",
    "\"time stamp of effect\"",
    "Be::READ| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b8e33cdc02ca5231bf5c5b7c"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-b8e33cdc02ca5231bf5c5b7c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L418">Original source, line 418</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"newBubbleId",
			mNewBubble,
			"id of bubble ball currently belongs to",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"newBubbleId\"",
    "mNewBubble",
    "\"id of bubble ball currently belongs to\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-1578ef91c2bbbf067531799d"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-1578ef91c2bbbf067531799d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L427">Original source, line 427</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"oldBubbleId",
			mOldBubble,
			"id of bubble ball used to belong to",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"oldBubbleId\"",
    "mOldBubble",
    "\"id of bubble ball used to belong to\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-da6d305fb3c2677a73f698da"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-da6d305fb3c2677a73f698da`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L436">Original source, line 436</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"formationID",
			mFormationID,
			"id of current formation",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"formationID\"",
    "mFormationID",
    "\"id of current formation\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-2d868ac2a2ba20107cad35e0"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-2d868ac2a2ba20107cad35e0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L445">Original source, line 445</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"miniBalls",
			mMiniBalls,
			"na",
			Be::READ | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"miniBalls\"",
    "mMiniBalls",
    "\"na\"",
    "Be::READ | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5024e33b674f6dc7b85fb5dd"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-5024e33b674f6dc7b85fb5dd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L453">Original source, line 453</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"miniCapsules",
			mMiniCapsules,
			"na",
			Be::READ | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"miniCapsules\"",
    "mMiniCapsules",
    "\"na\"",
    "Be::READ | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8e12e6e8d9199308ebfb8e8b"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-8e12e6e8d9199308ebfb8e8b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L461">Original source, line 461</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"miniBoxes",
			mMiniBoxes,
			"na",
			Be::READ | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"miniBoxes\"",
    "mMiniBoxes",
    "\"na\"",
    "Be::READ | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-65fcd61644baa53dac2a2248"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-65fcd61644baa53dac2a2248`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L472">Original source, line 472</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_ATTRIBUTE
		(
			"ballpark",
			mPark,
			"The ballpark",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"ballpark\"",
    "mPark",
    "\"The ballpark\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-ddecd0795ecf0c1577a27cf2"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-ddecd0795ecf0c1577a27cf2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L482">Original source, line 482</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_METHOD_AS_METHOD
		(
			"__init__",
			Py__init__,
			"Constructor arguments"
		)
```

```json
{
  "arguments": [
    "\"__init__\"",
    "Py__init__",
    "\"Constructor arguments\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-cc1f746f4ad8a97711a13423"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-cc1f746f4ad8a97711a13423`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L489">Original source, line 489</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_METHOD_AS_METHOD
		(
			"AddMiniBall",
			PyAddMiniBall,
			"Adds a miniball to the miniballs list"
		)
```

```json
{
  "arguments": [
    "\"AddMiniBall\"",
    "PyAddMiniBall",
    "\"Adds a miniball to the miniballs list\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-50cb4106c5560b300249fb0b"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-50cb4106c5560b300249fb0b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L496">Original source, line 496</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_METHOD_AS_METHOD
		(
			"AddMiniCapsule",
			PyAddMiniCapsule,
			"Adds a minicapsule to the minicapsule list"
		)
```

```json
{
  "arguments": [
    "\"AddMiniCapsule\"",
    "PyAddMiniCapsule",
    "\"Adds a minicapsule to the minicapsule list\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-95f92881e0646a61eab31652"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-95f92881e0646a61eab31652`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L503">Original source, line 503</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_METHOD_AS_METHOD
		(
			"AddMiniBox",
			PyAddMiniBox,
			"Adds a minibox to the minibox list"
		)
```

```json
{
  "arguments": [
    "\"AddMiniBox\"",
    "PyAddMiniBox",
    "\"Adds a minibox to the minibox list\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-17bf6317936e0bdf62db9b7b"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-17bf6317936e0bdf62db9b7b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L510">Original source, line 510</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_METHOD_AS_METHOD
		(
			"GetRotatedVector",
			PyGetRotatedVector,
			"Returns the given vector rotated with the balls current rotation"
		)
```

```json
{
  "arguments": [
    "\"GetRotatedVector\"",
    "PyGetRotatedVector",
    "\"Returns the given vector rotated with the balls current rotation\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-147b205090725f0e9451737b"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-147b205090725f0e9451737b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L516">Original source, line 516</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_METHOD_AS_METHOD
		(
			"AddProximitySensor",
			PyAddProximitySensor,
			"Adds a proximity sensor to the given ball"
		)
```

```json
{
  "arguments": [
    "\"AddProximitySensor\"",
    "PyAddProximitySensor",
    "\"Adds a proximity sensor to the given ball\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7252932c8dab74e62dd34dd3"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-7252932c8dab74e62dd34dd3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L522">Original source, line 522</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_METHOD_AS_METHOD
		(
			"ReserveFormationSlot",
			PyReserveFormationSlot,
			"Reserves a formation slot"
		)
```

```json
{
  "arguments": [
    "\"ReserveFormationSlot\"",
    "PyReserveFormationSlot",
    "\"Reserves a formation slot\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3339f2ac3d6ec3ee1a81bd1f"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-3339f2ac3d6ec3ee1a81bd1f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L528">Original source, line 528</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

```cpp
MAP_METHOD_AS_METHOD
		(
			"FreeFormationSlot",
			PyFreeFormationSlot,
			"Frees a formation slot"
		)
```

```json
{
  "arguments": [
    "\"FreeFormationSlot\"",
    "PyFreeFormationSlot",
    "\"Frees a formation slot\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3c1d854c31054e61e7f7ee54"></a>

## EXPOSURE\_END

**macro\_use** · `s-3c1d854c31054e61e7f7ee54`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L534">Original source, line 534</a>

Enclosing declaration: [Ball::ExposeToBlue](Ball_Blue.cpp.md#s-56f0fb75b84adf34c498c1dc)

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

<a id="s-8f4665c10d4a51c75514102c"></a>

## ClientBall::ExposeToBlue

**method** · `s-8f4665c10d4a51c75514102c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L538">Original source, line 538</a>

```cpp
const Be::ClassInfo* ClientBall::ExposeToBlue()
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

<a id="s-af7c7aaaf08e9fcc4afd9f19"></a>

## EXPOSURE\_BEGIN

**macro\_use** · `s-af7c7aaaf08e9fcc4afd9f19`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L541">Original source, line 541</a>

Enclosing declaration: [ClientBall::ExposeToBlue](Ball_Blue.cpp.md#s-8f4665c10d4a51c75514102c)

```cpp
EXPOSURE_BEGIN(ClientBall, "")
```

```json
{
  "arguments": [
    "ClientBall",
    "\"\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6e2ab9fa0b0839f043d94335"></a>

## MAP\_INTERFACE

**macro\_use** · `s-6e2ab9fa0b0839f043d94335`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L542">Original source, line 542</a>

Enclosing declaration: [ClientBall::ExposeToBlue](Ball_Blue.cpp.md#s-8f4665c10d4a51c75514102c)

```cpp
MAP_INTERFACE(ITriQuaternionFunction)
```

```json
{
  "arguments": [
    "ITriQuaternionFunction"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-ffafbc8884eb721dc1e0ca1b"></a>

## MAP\_INTERFACE

**macro\_use** · `s-ffafbc8884eb721dc1e0ca1b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L543">Original source, line 543</a>

Enclosing declaration: [ClientBall::ExposeToBlue](Ball_Blue.cpp.md#s-8f4665c10d4a51c75514102c)

```cpp
MAP_INTERFACE(ITriVectorFunction)
```

```json
{
  "arguments": [
    "ITriVectorFunction"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-011e071a5ef510d4f9493a0c"></a>

## MAP\_INTERFACE

**macro\_use** · `s-011e071a5ef510d4f9493a0c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L544">Original source, line 544</a>

Enclosing declaration: [ClientBall::ExposeToBlue](Ball_Blue.cpp.md#s-8f4665c10d4a51c75514102c)

```cpp
MAP_INTERFACE(IEveReferencePoint)
```

```json
{
  "arguments": [
    "IEveReferencePoint"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-55e73c6d54d37d62f2409e14"></a>

## MAP\_INTERFACE

**macro\_use** · `s-55e73c6d54d37d62f2409e14`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L545">Original source, line 545</a>

Enclosing declaration: [ClientBall::ExposeToBlue](Ball_Blue.cpp.md#s-8f4665c10d4a51c75514102c)

```cpp
MAP_INTERFACE(ClientBall)
```

```json
{
  "arguments": [
    "ClientBall"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-2a48a291d52a2f39b639d5d3"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-2a48a291d52a2f39b639d5d3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L548">Original source, line 548</a>

Enclosing declaration: [ClientBall::ExposeToBlue](Ball_Blue.cpp.md#s-8f4665c10d4a51c75514102c)

```cpp
MAP_ATTRIBUTE
		(
			"showBoxes",
			mShowBoxes,
			"True to display partition boxes around ball",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"showBoxes\"",
    "mShowBoxes",
    "\"True to display partition boxes around ball\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-c3836eeabeb484e233683f9c"></a>

## MAP\_PROPERTY\_READONLY

**macro\_use** · `s-c3836eeabeb484e233683f9c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L556">Original source, line 556</a>

Enclosing declaration: [ClientBall::ExposeToBlue](Ball_Blue.cpp.md#s-8f4665c10d4a51c75514102c)

```cpp
MAP_PROPERTY_READONLY
		(
			"centerDist",
			GetCenterDistance,
			"center-center distance from ego"
		)
```

```json
{
  "arguments": [
    "\"centerDist\"",
    "GetCenterDistance",
    "\"center-center distance from ego\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4664847378cfca596d172866"></a>

## MAP\_PROPERTY\_READONLY

**macro\_use** · `s-4664847378cfca596d172866`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L563">Original source, line 563</a>

Enclosing declaration: [ClientBall::ExposeToBlue](Ball_Blue.cpp.md#s-8f4665c10d4a51c75514102c)

```cpp
MAP_PROPERTY_READONLY
		(
			"surfaceDist",
			GetSurfaceDistance,
			"surface-surface distance from ego"
		)
```

```json
{
  "arguments": [
    "\"surfaceDist\"",
    "GetSurfaceDistance",
    "\"surface-surface distance from ego\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-f3feba98a977430d1d8d86be"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-f3feba98a977430d1d8d86be`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L570">Original source, line 570</a>

Enclosing declaration: [ClientBall::ExposeToBlue](Ball_Blue.cpp.md#s-8f4665c10d4a51c75514102c)

```cpp
MAP_ATTRIBUTE
		(
		    "maxAngle",
		    mMaxAngle,
		    "max impact angle",
		    Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"maxAngle\"",
    "mMaxAngle",
    "\"max impact angle\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4831cd60aad6c4dd0cdd1576"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-4831cd60aad6c4dd0cdd1576`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L578">Original source, line 578</a>

Enclosing declaration: [ClientBall::ExposeToBlue](Ball_Blue.cpp.md#s-8f4665c10d4a51c75514102c)

```cpp
MAP_ATTRIBUTE
		(
		    "maxAngularVelocity",
		    mMaxAngularVelocity,
		    "max angular velocity",
		    Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"maxAngularVelocity\"",
    "mMaxAngularVelocity",
    "\"max angular velocity\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a3918f655aab35af69f21b81"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-a3918f655aab35af69f21b81`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L586">Original source, line 586</a>

Enclosing declaration: [ClientBall::ExposeToBlue](Ball_Blue.cpp.md#s-8f4665c10d4a51c75514102c)

```cpp
MAP_ATTRIBUTE
		(
		    "speedModifier",
		    mSpeedModifier,
		    "How much faster does the ship move when it is hit versus when it is recovering",
		    Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"speedModifier\"",
    "mSpeedModifier",
    "\"How much faster does the ship move when it is hit versus when it is recovering\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-c6143b8f2882ec9e169a0a1e"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-c6143b8f2882ec9e169a0a1e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L594">Original source, line 594</a>

Enclosing declaration: [ClientBall::ExposeToBlue](Ball_Blue.cpp.md#s-8f4665c10d4a51c75514102c)

```cpp
MAP_ATTRIBUTE
		(
		    "minimumAngularVelocity",
		    mMinimumAngularVelocity,
		    "Minimum angular velocity, impacts producing angular velocity less than this will not be processed",
		    Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"minimumAngularVelocity\"",
    "mMinimumAngularVelocity",
    "\"Minimum angular velocity, impacts producing angular velocity less than this will not be processed\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-532b1947d373168504026f0f"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-532b1947d373168504026f0f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L602">Original source, line 602</a>

Enclosing declaration: [ClientBall::ExposeToBlue](Ball_Blue.cpp.md#s-8f4665c10d4a51c75514102c)

```cpp
MAP_METHOD_AS_METHOD
		(
			"GetPartitionBoxes",
			PyGetPartitionBoxes,
			"Testing python method call."
		)
```

```json
{
  "arguments": [
    "\"GetPartitionBoxes\"",
    "PyGetPartitionBoxes",
    "\"Testing python method call.\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-332c1e3ae3b805d1bbc48f77"></a>

## MAP\_METHOD\_AND\_WRAP

**macro\_use** · `s-332c1e3ae3b805d1bbc48f77`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L609">Original source, line 609</a>

Enclosing declaration: [ClientBall::ExposeToBlue](Ball_Blue.cpp.md#s-8f4665c10d4a51c75514102c)

```cpp
MAP_METHOD_AND_WRAP
		(
			"ApplyImpulsiveForceAtPosition",
			ApplyImpulsiveForceAtPosition,
			"Apply impulsive force at a position"
		)
```

```json
{
  "arguments": [
    "\"ApplyImpulsiveForceAtPosition\"",
    "ApplyImpulsiveForceAtPosition",
    "\"Apply impulsive force at a position\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e3661d497c62b04d8237727b"></a>

## EXPOSURE\_CHAINTO

**macro\_use** · `s-e3661d497c62b04d8237727b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball_Blue.cpp#L616">Original source, line 616</a>

Enclosing declaration: [ClientBall::ExposeToBlue](Ball_Blue.cpp.md#s-8f4665c10d4a51c75514102c)

```cpp
EXPOSURE_CHAINTO(Ball)
```

```json
{
  "arguments": [
    "Ball"
  ],
  "resolution": "recognized_source_form"
}
```
