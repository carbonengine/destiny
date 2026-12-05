# src/Ballpark\_Blue.cpp

Source SHA-256: `5436575b6391c480894ace92aa4305a12d136d0ed91f569f96642ebd4bc4c338`

[Catalog](../../index.md)

<a id="s-439d2dc822853794be20f785"></a>

## "StdAfx.h"

**include** · `s-439d2dc822853794be20f785`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2012 CCP ehf.
```

<a id="s-a3dda48ea0550d011b5adcdd"></a>

## "Ballpark.h"

**include** · `s-a3dda48ea0550d011b5adcdd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L4">Original source, line 4</a>

```cpp
#include "Ballpark.h"
```

<a id="s-e3bc6db6c1efecf669287eec"></a>

## Ballpark::ExposeToBlue

**method** · `s-e3bc6db6c1efecf669287eec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L6">Original source, line 6</a>

```cpp
const Be::ClassInfo* Ballpark::ExposeToBlue()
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

<a id="s-c1410c88535b1119b2ac8f6d"></a>

## EXPOSURE\_BEGIN

**macro\_use** · `s-c1410c88535b1119b2ac8f6d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L9">Original source, line 9</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
EXPOSURE_BEGIN(Ballpark, "")
```

```json
{
  "arguments": [
    "Ballpark",
    "\"\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-f89d74477985f9e0b1eb6e46"></a>

## MAP\_INTERFACE

**macro\_use** · `s-f89d74477985f9e0b1eb6e46`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L10">Original source, line 10</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_INTERFACE(IEveBallpark)
```

```json
{
  "arguments": [
    "IEveBallpark"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bdfd5d2cfc27cf0ff6a315db"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-bdfd5d2cfc27cf0ff6a315db`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L15">Original source, line 15</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"ego",
			mEgo,
			"id of ball",
			Be::READWRITE| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"ego\"",
    "mEgo",
    "\"id of ball\"",
    "Be::READWRITE| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-01faf017d79f99a5a671a6d5"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-01faf017d79f99a5a671a6d5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L26">Original source, line 26</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"probe",
			mProbe,
			"id of probe ball",
			Be::READWRITE| Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"probe\"",
    "mProbe",
    "\"id of probe ball\"",
    "Be::READWRITE| Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e83af95e21645752caf1778a"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-e83af95e21645752caf1778a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L36">Original source, line 36</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"solarsystemID",
			mSolarsystemID,
			"ID of solarsystem",
			Be::READWRITE | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"solarsystemID\"",
    "mSolarsystemID",
    "\"ID of solarsystem\"",
    "Be::READWRITE | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-2fd0eb2495df67048af9682e"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-2fd0eb2495df67048af9682e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L47">Original source, line 47</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"isMaster",
			isMaster,
			"True if this is a server",
			Be::READWRITE | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"isMaster\"",
    "isMaster",
    "\"True if this is a server\"",
    "Be::READWRITE | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bac3c776418083efc27af90a"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-bac3c776418083efc27af90a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L56">Original source, line 56</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"time",
			mTime,
			"na",
			Be::READWRITE | Be::PERSIST
		)
```

```json
{
  "arguments": [
    "\"time\"",
    "mTime",
    "\"na\"",
    "Be::READWRITE | Be::PERSIST"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-d0090d50c33222a915d6aad5"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-d0090d50c33222a915d6aad5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L66">Original source, line 66</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"currentTime",
			mCurrentTime,
			"Time stamp for current state",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"currentTime\"",
    "mCurrentTime",
    "\"Time stamp for current state\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-c6a0b1bb4c46548cb2d481e3"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-c6a0b1bb4c46548cb2d481e3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L76">Original source, line 76</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"lagDamping",
			mLagDamping,
			"Dampening factor for camera lag",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"lagDamping\"",
    "mLagDamping",
    "\"Dampening factor for camera lag\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-eaf86d9ab2a5d1ae77e8f503"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-eaf86d9ab2a5d1ae77e8f503`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L86">Original source, line 86</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"friction",
			mFriction,
			"Friction coefficient of space",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"friction\"",
    "mFriction",
    "\"Friction coefficient of space\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-f6bdc0bf33ac3349d2cbe9c8"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-f6bdc0bf33ac3349d2cbe9c8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L96">Original source, line 96</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"warpSpeed",
			mWarpSpeed,
			"Warp speed in AU/s",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"warpSpeed\"",
    "mWarpSpeed",
    "\"Warp speed in AU/s\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-cf8fe06d4d64e76f27b3f8fe"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-cf8fe06d4d64e76f27b3f8fe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L106">Original source, line 106</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"tickInterval",
			mTickInterval,
			"Time step of simulation (milliseconds)",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"tickInterval\"",
    "mTickInterval",
    "\"Time step of simulation (milliseconds)\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-c8ec8f8de54c793a58563915"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-c8ec8f8de54c793a58563915`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L114">Original source, line 114</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"isRunning",
			mHaveTicks,
			"True if simulation is being ticked",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"isRunning\"",
    "mHaveTicks",
    "\"True if simulation is being ticked\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bced09fa3e56410a43d837ba"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-bced09fa3e56410a43d837ba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L123">Original source, line 123</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"para1",
			mPara1,
			"custom 1",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"para1\"",
    "mPara1",
    "\"custom 1\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-617e764c72e7b6c05d227a80"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-617e764c72e7b6c05d227a80`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L133">Original source, line 133</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"para2",
			mPara2,
			"custom 2",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"para2\"",
    "mPara2",
    "\"custom 2\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-28d32c5e378c1fd1d6fcb7eb"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-28d32c5e378c1fd1d6fcb7eb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L142">Original source, line 142</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"int1",
			mInt1,
			"Custom int 1",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"int1\"",
    "mInt1",
    "\"Custom int 1\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e295e4365f3cb7de5adf4c55"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-e295e4365f3cb7de5adf4c55`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L152">Original source, line 152</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"int2",
			mInt2,
			"Custom int 2",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"int2\"",
    "mInt2",
    "\"Custom int 2\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e96947836fbd2dc2e3519a2b"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-e96947836fbd2dc2e3519a2b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L162">Original source, line 162</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"moribundBallRemovalCount",
			mMoribundBallRemovalCount,
			"Controls how many moribund balls can be prematurely removed during one frame",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"moribundBallRemovalCount\"",
    "mMoribundBallRemovalCount",
    "\"Controls how many moribund balls can be prematurely removed during one frame\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-30ee1aa6ca88de597821b386"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-30ee1aa6ca88de597821b386`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L172">Original source, line 172</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"moribundBallRemovalBuffer",
			mMoribundBallRemovalBuffer,
			"Controls the number of ticks, during which Destiny is allowed to prematurely remove moribund balls.",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"moribundBallRemovalBuffer\"",
    "mMoribundBallRemovalBuffer",
    "\"Controls the number of ticks, during which Destiny is allowed to prematurely remove moribund balls.\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-370201fb1507f2d27acc2af8"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-370201fb1507f2d27acc2af8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L182">Original source, line 182</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"balls",
			mBalls.mDict,
			"Dict of balls",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"balls\"",
    "mBalls.mDict",
    "\"Dict of balls\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-dae113d9a0d27400125cc574"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-dae113d9a0d27400125cc574`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L192">Original source, line 192</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"globals",
			mGlobals.mDict,
			"Dict of global balls",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"globals\"",
    "mGlobals.mDict",
    "\"Dict of global balls\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-84d9a5bcc87158de56fa5e53"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-84d9a5bcc87158de56fa5e53`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L202">Original source, line 202</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"bubbles",
			bubbles,
			"Dict of balls",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"bubbles\"",
    "bubbles",
    "\"Dict of balls\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-1c6cecf6461e83bd173a947c"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-1c6cecf6461e83bd173a947c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L212">Original source, line 212</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"bubbleInteractives",
			bubbleInteractives,
			"dict of interactives in bubble",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"bubbleInteractives\"",
    "bubbleInteractives",
    "\"dict of interactives in bubble\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-357a54298c831066735a57c4"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-357a54298c831066735a57c4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L222">Original source, line 222</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"bubbleKeepAlives",
			bubbleKeepAlives,
			"set of keep-alive ballIDs in bubble",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"bubbleKeepAlives\"",
    "bubbleKeepAlives",
    "\"set of keep-alive ballIDs in bubble\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-caebfc244032895d196ac387"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-caebfc244032895d196ac387`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L232">Original source, line 232</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"bubbleKeepAliveBalls",
			bubbleKeepAliveBalls,
			"Set of ballIDs that automatically keep bubbles alive",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"bubbleKeepAliveBalls\"",
    "bubbleKeepAliveBalls",
    "\"Set of ballIDs that automatically keep bubbles alive\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3d8080c73af9cf2a31c52bc3"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-3d8080c73af9cf2a31c52bc3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L242">Original source, line 242</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"bubbleSubs",
			mBubbleSubscriptions,
			"Bubble that park subscribes to",
			Be::READ
		)
```

```json
{
  "arguments": [
    "\"bubbleSubs\"",
    "mBubbleSubscriptions",
    "\"Bubble that park subscribes to\"",
    "Be::READ"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8c09858549525a5d863d97d2"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-8c09858549525a5d863d97d2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L252">Original source, line 252</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"rollSpeedAcceleration",
			mRollSpeedAcceleration,
			"",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"rollSpeedAcceleration\"",
    "mRollSpeedAcceleration",
    "\"\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-da54df604850f550b344c75a"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-da54df604850f550b344c75a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L262">Original source, line 262</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"rollSpeedDecay",
			mRollSpeedDecay,
			"",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"rollSpeedDecay\"",
    "mRollSpeedDecay",
    "\"\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-d649e0770eae9c68ed2b70bb"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-d649e0770eae9c68ed2b70bb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L272">Original source, line 272</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"rollAcceleration",
			mRollAcceleration,
			"",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"rollAcceleration\"",
    "mRollAcceleration",
    "\"\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-2863ddb5c8293c89e128bbbd"></a>

## MAP\_ATTRIBUTE

**macro\_use** · `s-2863ddb5c8293c89e128bbbd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L282">Original source, line 282</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_ATTRIBUTE
		(
			"rollDecay",
			mRollDecay,
			"",
			Be::READWRITE
		)
```

```json
{
  "arguments": [
    "\"rollDecay\"",
    "mRollDecay",
    "\"\"",
    "Be::READWRITE"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8898c836d5d842c2ab22fc87"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-8898c836d5d842c2ab22fc87`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L292">Original source, line 292</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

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

<a id="s-5d6c2205e0d5754632410bf9"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-5d6c2205e0d5754632410bf9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L298">Original source, line 298</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"AddBall",
			PyAddBall,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"AddBall\"",
    "PyAddBall",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-cdcf3be26afd6e5bd0e523d5"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-cdcf3be26afd6e5bd0e523d5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L304">Original source, line 304</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"FollowBall",
			PyFollowBall,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"FollowBall\"",
    "PyFollowBall",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-875456a46d1ba43a34c02d7f"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-875456a46d1ba43a34c02d7f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L310">Original source, line 310</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"MissileFollow",
			PyMissileFollow,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"MissileFollow\"",
    "PyMissileFollow",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-60599f3d9a3600a120d90ef3"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-60599f3d9a3600a120d90ef3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L316">Original source, line 316</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"WarpTo",
			PyWarpTo,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"WarpTo\"",
    "PyWarpTo",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-453354a44dcfd21c41814dc8"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-453354a44dcfd21c41814dc8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L322">Original source, line 322</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"GotoPoint",
			PyGotoPoint,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"GotoPoint\"",
    "PyGotoPoint",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-fd91e5132f2217315714878f"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-fd91e5132f2217315714878f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L328">Original source, line 328</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"GotoDirection",
			PyGotoDirection,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"GotoDirection\"",
    "PyGotoDirection",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-83b380e4c71d193f3f9412d8"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-83b380e4c71d193f3f9412d8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L334">Original source, line 334</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"Orbit",
			PyOrbit,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"Orbit\"",
    "PyOrbit",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b0716a4561c43f5246796087"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-b0716a4561c43f5246796087`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L340">Original source, line 340</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"Stop",
			PyStop,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"Stop\"",
    "PyStop",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7e81e3afefbd07bcb564de22"></a>

## MAP\_METHOD\_AND\_WRAP\_OPTIONAL\_ARGS

**macro\_use** · `s-7e81e3afefbd07bcb564de22`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L346">Original source, line 346</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AND_WRAP_OPTIONAL_ARGS
		(
			"RemoveBall",
			RemoveBall,
			1,
			"Schedules the Ball for removal during the next evolution."
		)
```

```json
{
  "arguments": [
    "\"RemoveBall\"",
    "RemoveBall",
    "1",
    "\"Schedules the Ball for removal during the next evolution.\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-fd645f909cbf717ec2b0da0c"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-fd645f909cbf717ec2b0da0c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L353">Original source, line 353</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "GetBallIdsInRangeOfTriangle",
			GetBallIdsInRangeOfTriangle,
			"Gets the balls that are within the given range of the triangle specified by the balls position and two vectors that point from the center of the ball to the other two points in the triangle."
		)
```

```json
{
  "arguments": [
    "\"GetBallIdsInRangeOfTriangle\"",
    "GetBallIdsInRangeOfTriangle",
    "\"Gets the balls that are within the given range of the triangle specified by the balls position and two vectors that point from the center of the ball to the other two points in the triangle.\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e287647b86c5be68062feeca"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-e287647b86c5be68062feeca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L359">Original source, line 359</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "GetBallIdsInCapsule",
			GetBallIdsInCapsule,
			"Gets the balls that are within the capsule specified by the balls position, a vector that points from the center of the ball to the other end of the capsule, and a radius."
		)
```

```json
{
  "arguments": [
    "\"GetBallIdsInCapsule\"",
    "GetBallIdsInCapsule",
    "\"Gets the balls that are within the capsule specified by the balls position, a vector that points from the center of the ball to the other end of the capsule, and a radius.\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e01d9566a4957408f0683b76"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-e01d9566a4957408f0683b76`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L365">Original source, line 365</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "GetBallIdsInCone",
			GetBallIdsInCone,
			"Gets the balls that are within the spherical cone specified by the balls position, a vector that points from the center of the ball to the far end of the cone, and the angle from that vector that the cone should cover, in radians."
		)
```

```json
{
  "arguments": [
    "\"GetBallIdsInCone\"",
    "GetBallIdsInCone",
    "\"Gets the balls that are within the spherical cone specified by the balls position, a vector that points from the center of the ball to the far end of the cone, and the angle from that vector that the cone should cover, in radians.\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3f2c2e8889972896d7529108"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-3f2c2e8889972896d7529108`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L371">Original source, line 371</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"ClearAll",
			PyClearAll,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"ClearAll\"",
    "PyClearAll",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-f85912982d31bf22f6ab2094"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-f85912982d31bf22f6ab2094`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L377">Original source, line 377</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetBallMass",
			PySetBallMass,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"SetBallMass\"",
    "PySetBallMass",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-1b92c7a9d8c41d36a05434c3"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-1b92c7a9d8c41d36a05434c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L383">Original source, line 383</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetBallAgility",
			PySetBallAgility,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"SetBallAgility\"",
    "PySetBallAgility",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-53246b49b776da2f8adcb601"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-53246b49b776da2f8adcb601`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L389">Original source, line 389</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetBallRadius",
			PySetBallRadius,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"SetBallRadius\"",
    "PySetBallRadius",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-ec887951515488ac875e3b9f"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-ec887951515488ac875e3b9f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L395">Original source, line 395</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetMaxSpeed",
			PySetMaxSpeed,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"SetMaxSpeed\"",
    "PySetMaxSpeed",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-177785340a84d0f766d219df"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-177785340a84d0f766d219df`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L401">Original source, line 401</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetBallGlobal",
			PySetBallGlobal,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"SetBallGlobal\"",
    "PySetBallGlobal",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-50b6addaabe038fbcaf0c17d"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-50b6addaabe038fbcaf0c17d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L407">Original source, line 407</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetBallMassive",
			PySetBallMassive,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"SetBallMassive\"",
    "PySetBallMassive",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4e3183eabaac1539e9486557"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-4e3183eabaac1539e9486557`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L413">Original source, line 413</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetBallInteractive",
			PySetBallInteractive,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"SetBallInteractive\"",
    "PySetBallInteractive",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6dd23f3a306bc4a19b4bb7b8"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-6dd23f3a306bc4a19b4bb7b8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L419">Original source, line 419</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetBallFree",
			PySetBallFree,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"SetBallFree\"",
    "PySetBallFree",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-286fe14a1b37436d95ef6917"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-286fe14a1b37436d95ef6917`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L425">Original source, line 425</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetBallVelocity",
			PySetBallVelocity,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"SetBallVelocity\"",
    "PySetBallVelocity",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-fed733e93812a66261b789fc"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-fed733e93812a66261b789fc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L431">Original source, line 431</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetMaxAngularSpeed",
			PySetMaxAngularSpeed,
			"Set the maxAngularVelocity attribute of a ball"
		)
```

```json
{
  "arguments": [
    "\"SetMaxAngularSpeed\"",
    "PySetMaxAngularSpeed",
    "\"Set the maxAngularVelocity attribute of a ball\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8e9503de8ce5679ecdcb7fe6"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-8e9503de8ce5679ecdcb7fe6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L437">Original source, line 437</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetBallAngularVelocity",
			PySetBallAngularVelocity,
			"Set the wx, wy, wz attributes of a ball"
		)
```

```json
{
  "arguments": [
    "\"SetBallAngularVelocity\"",
    "PySetBallAngularVelocity",
    "\"Set the wx, wy, wz attributes of a ball\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-07382cc8a5ab3756213fef3f"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-07382cc8a5ab3756213fef3f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L443">Original source, line 443</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetBallRotation",
			PySetBallRotation,
			"The quaternion will be normalized to 1 to enforce rotation only"
		)
```

```json
{
  "arguments": [
    "\"SetBallRotation\"",
    "PySetBallRotation",
    "\"The quaternion will be normalized to 1 to enforce rotation only\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-fd79a72be2a21c8ec0009fb8"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-fd79a72be2a21c8ec0009fb8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L449">Original source, line 449</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetBallAngularAgility",
			PySetBallAngularAgility,
			"Set the RotationalAgility attribute of a ball"
		)
```

```json
{
  "arguments": [
    "\"SetBallAngularAgility\"",
    "PySetBallAngularAgility",
    "\"Set the RotationalAgility attribute of a ball\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5daf2b2f7dc49f7b9b25531b"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-5daf2b2f7dc49f7b9b25531b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L455">Original source, line 455</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetSpeedFraction",
			PySetSpeedFraction,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"SetSpeedFraction\"",
    "PySetSpeedFraction",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5e4a9a3dfe7b2491770b8fa9"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-5e4a9a3dfe7b2491770b8fa9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L461">Original source, line 461</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetNotificationRange",
			PySetNotificationRange,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"SetNotificationRange\"",
    "PySetNotificationRange",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7af6512888430bff13bae3fc"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-7af6512888430bff13bae3fc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L467">Original source, line 467</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
        (
			"SetTargetTracking",
				PySetTargetTracking,
			"(srcID, targetID, trackingRange) => Void This sets the target tracking notification that will cause a callback to DoTargetTracking when the range is crossed."
        )
```

```json
{
  "arguments": [
    "\"SetTargetTracking\"",
    "PySetTargetTracking",
    "\"(srcID, targetID, trackingRange) => Void This sets the target tracking notification that will cause a callback to DoTargetTracking when the range is crossed.\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-04f26cd18190d23870a9769e"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-04f26cd18190d23870a9769e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L473">Original source, line 473</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetBallPosition",
			PySetBallPosition,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"SetBallPosition\"",
    "PySetBallPosition",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5e5f4cae79bbc8e3d91dbf14"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-5e5f4cae79bbc8e3d91dbf14`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L479">Original source, line 479</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"SetBallHarmonic",
			PySetBallHarmonic,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"SetBallHarmonic\"",
    "PySetBallHarmonic",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-53e68460fd90509ca6b858e5"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-53e68460fd90509ca6b858e5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L486">Original source, line 486</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"InitializeBubbles",
			PyInitializeBubbles,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"InitializeBubbles\"",
    "PyInitializeBubbles",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-51f536b57e4fc96d100dbc78"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-51f536b57e4fc96d100dbc78`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L493">Original source, line 493</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"WriteFullStateToStream",
			PyWriteFullStateToStream,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"WriteFullStateToStream\"",
    "PyWriteFullStateToStream",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-fa6fe466056222bd6a7d0037"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-fa6fe466056222bd6a7d0037`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L500">Original source, line 500</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"WriteBallsToStream",
			PyWriteBallsToStream,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"WriteBallsToStream\"",
    "PyWriteBallsToStream",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6c4d7eeb674a82c560742d42"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-6c4d7eeb674a82c560742d42`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L507">Original source, line 507</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"ReadFullStateFromStream",
			PyReadFullStateFromStream,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"ReadFullStateFromStream\"",
    "PyReadFullStateFromStream",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-871dc5c80025baff09287bac"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-871dc5c80025baff09287bac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L514">Original source, line 514</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"AddProximitySensor",
			PyAddProximitySensor,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"AddProximitySensor\"",
    "PyAddProximitySensor",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-173ad703d4abc2204cef1c62"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-173ad703d4abc2204cef1c62`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L520">Original source, line 520</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"AddMushroom",
			PyAddMushroom,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"AddMushroom\"",
    "PyAddMushroom",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e5bd55ffafce50f9ab447b18"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-e5bd55ffafce50f9ab447b18`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L526">Original source, line 526</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"RemoveProximitySensor",
			PyRemoveProximitySensor,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"RemoveProximitySensor\"",
    "PyRemoveProximitySensor",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-53963a9d2d27e20b08150dfe"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-53963a9d2d27e20b08150dfe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L532">Original source, line 532</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"CheckVisibility",
			PyCheckVisibility,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"CheckVisibility\"",
    "PyCheckVisibility",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-2a21359d807f3c9d97350ad1"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-2a21359d807f3c9d97350ad1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L538">Original source, line 538</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"CloakBall",
			PyCloakBall,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"CloakBall\"",
    "PyCloakBall",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-b8167a1775f95f5b7b6b7706"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-b8167a1775f95f5b7b6b7706`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L544">Original source, line 544</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"UncloakBall",
			PyUncloakBall,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"UncloakBall\"",
    "PyUncloakBall",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-5b07e46190ecba86b818a0a9"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-5b07e46190ecba86b818a0a9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L550">Original source, line 550</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"GetAccuracy",
			PyGetAccuracy,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"GetAccuracy\"",
    "PyGetAccuracy",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e955277e1ec5f5c14f76f433"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-e955277e1ec5f5c14f76f433`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L556">Original source, line 556</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"Start",
			PyStart,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"Start\"",
    "PyStart",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-562e681c9c11c0fb25fc620f"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-562e681c9c11c0fb25fc620f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L562">Original source, line 562</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"Pause",
			PyPause,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"Pause\"",
    "PyPause",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-0166f0d91af2c700304d02e8"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-0166f0d91af2c700304d02e8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L568">Original source, line 568</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"Evolve",
			PyEvolve,
			"no comment"
		)
```

```json
{
  "arguments": [
    "\"Evolve\"",
    "PyEvolve",
    "\"no comment\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-d2eb37e48db769017e141e00"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-d2eb37e48db769017e141e00`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L574">Original source, line 574</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "GetBallIdsInRange",
			PyGetBallIdsInRange,
			"Get all ball ids within range of given ball"
	    )
```

```json
{
  "arguments": [
    "\"GetBallIdsInRange\"",
    "PyGetBallIdsInRange",
    "\"Get all ball ids within range of given ball\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3569cbc17207b24bab815cf5"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-3569cbc17207b24bab815cf5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L581">Original source, line 581</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "GetBallIdsAndDistInRange",
			PyGetBallIdsAndDistInRange,
			"Get all ball ids and distance squared within range of given ball"
	    )
```

```json
{
  "arguments": [
    "\"GetBallIdsAndDistInRange\"",
    "PyGetBallIdsAndDistInRange",
    "\"Get all ball ids and distance squared within range of given ball\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6f41bec393087ffb60d28aa8"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-6f41bec393087ffb60d28aa8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L587">Original source, line 587</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "CopyBubbles",
			PyCopyBubbles,
			"Copy bubbles"
	    )
```

```json
{
  "arguments": [
    "\"CopyBubbles\"",
    "PyCopyBubbles",
    "\"Copy bubbles\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-0bdf1b935c92d2a4cb49e6d0"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-0bdf1b935c92d2a4cb49e6d0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L593">Original source, line 593</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "AdditionsAndDeletions",
			PyAdditionsAndDeletions,
			"Diffs of bubbles mapped on interactives"
	    )
```

```json
{
  "arguments": [
    "\"AdditionsAndDeletions\"",
    "PyAdditionsAndDeletions",
    "\"Diffs of bubbles mapped on interactives\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-98e4aeb7c44c852a27ecba28"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-98e4aeb7c44c852a27ecba28`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L599">Original source, line 599</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "SetBoid",
			PySetBoid,
			"Turns boid mode on off"
	    )
```

```json
{
  "arguments": [
    "\"SetBoid\"",
    "PySetBoid",
    "\"Turns boid mode on off\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-fedd7d5a1cb0ee191d95b918"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-fedd7d5a1cb0ee191d95b918`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L605">Original source, line 605</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "GetSurfaceDist",
			PyGetSurfaceDist,
			"Returns distance between ball surfaces (can be negative)"
	    )
```

```json
{
  "arguments": [
    "\"GetSurfaceDist\"",
    "PyGetSurfaceDist",
    "\"Returns distance between ball surfaces (can be negative)\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7f7e880be0df8cb7cbaf182d"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-7f7e880be0df8cb7cbaf182d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L611">Original source, line 611</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "GetCenterDist",
			PyGetCenterDist,
			"Returns distance between ball centers"
	    )
```

```json
{
  "arguments": [
    "\"GetCenterDist\"",
    "PyGetCenterDist",
    "\"Returns distance between ball centers\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-ce2bb64860a2fda487e38015"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-ce2bb64860a2fda487e38015`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L617">Original source, line 617</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "ScanCone",
			PyScanCone,
			"Returns list of balls within a cone"
	    )
```

```json
{
  "arguments": [
    "\"ScanCone\"",
    "PyScanCone",
    "\"Returns list of balls within a cone\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-77eaceca383cc0e518da068d"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-77eaceca383cc0e518da068d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L623">Original source, line 623</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "GetBallBox",
			PyGetBallBox,
			"Returns the (width, (x,y,z)) of the box of the given ball"
	    )
```

```json
{
  "arguments": [
    "\"GetBallBox\"",
    "PyGetBallBox",
    "\"Returns the (width, (x,y,z)) of the box of the given ball\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a99b7d55d73fc2124d3eb210"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-a99b7d55d73fc2124d3eb210`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L629">Original source, line 629</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"GetStaticCollidableBox",
			PyGetStaticCollidableBox,
			"Returns the (width, (x,y,z)) of the box of the given static collision object"
		)
```

```json
{
  "arguments": [
    "\"GetStaticCollidableBox\"",
    "PyGetStaticCollidableBox",
    "\"Returns the (width, (x,y,z)) of the box of the given static collision object\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-1d2762834fbff83790992344"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-1d2762834fbff83790992344`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L635">Original source, line 635</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "GetRemoteFollowers",
			PyGetRemoteFollowers,
			"Returns a list of all balls following a ball in another bubble"
	    )
```

```json
{
  "arguments": [
    "\"GetRemoteFollowers\"",
    "PyGetRemoteFollowers",
    "\"Returns a list of all balls following a ball in another bubble\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-204131e236785c301b99460e"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-204131e236785c301b99460e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L641">Original source, line 641</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "GetFollowers",
			PyGetFollowers,
			"Returns a list of all balls following a given ball"
	    )
```

```json
{
  "arguments": [
    "\"GetFollowers\"",
    "PyGetFollowers",
    "\"Returns a list of all balls following a given ball\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-34975afa407a84d076b65d9c"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-34975afa407a84d076b65d9c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L647">Original source, line 647</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "GetActiveBoxes",
			PyGetActiveBoxes,
			"Returns a list of active partition boxes for a given level"
	    )
```

```json
{
  "arguments": [
    "\"GetActiveBoxes\"",
    "PyGetActiveBoxes",
    "\"Returns a list of active partition boxes for a given level\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-91d19c05ad355bcaea222e18"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-91d19c05ad355bcaea222e18`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L653">Original source, line 653</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "SetBoxObject",
			PySetBoxObject,
			"Stores a Python object in a partition box"
	    )
```

```json
{
  "arguments": [
    "\"SetBoxObject\"",
    "PySetBoxObject",
    "\"Stores a Python object in a partition box\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-03354368f22035562f09430f"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-03354368f22035562f09430f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L659">Original source, line 659</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "GetBoxObject",
			PyGetBoxObject,
			"Retrieves a Python object stored in a partition box"
	    )
```

```json
{
  "arguments": [
    "\"GetBoxObject\"",
    "PyGetBoxObject",
    "\"Retrieves a Python object stored in a partition box\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-fa438ed3669de6c3458695df"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-fa438ed3669de6c3458695df`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L665">Original source, line 665</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "GetBubbleAtCoordinates",
			PyGetBubbleAtCoordinates,
			"Gets the bubbleID of a bubble at the given coordinates, if any. Returns Py_None if there isn't one."
	    )
```

```json
{
  "arguments": [
    "\"GetBubbleAtCoordinates\"",
    "PyGetBubbleAtCoordinates",
    "\"Gets the bubbleID of a bubble at the given coordinates, if any. Returns Py_None if there isn't one.\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-d5bc680e2002b9030cb3f709"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-d5bc680e2002b9030cb3f709`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L671">Original source, line 671</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "GetBoxCenter",
			PyGetBoxCenter,
			"Returns center of partition box for given coordinate and level"
	    )
```

```json
{
  "arguments": [
    "\"GetBoxCenter\"",
    "PyGetBoxCenter",
    "\"Returns center of partition box for given coordinate and level\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-541f620ada2dbedbd896e8e9"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-541f620ada2dbedbd896e8e9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L677">Original source, line 677</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "SetBallTroll",
			PySetBallTroll,
			"Sets a ball in troll mode"
	    )
```

```json
{
  "arguments": [
    "\"SetBallTroll\"",
    "PySetBallTroll",
    "\"Sets a ball in troll mode\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7ec258cf3af3f523b6d861fd"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-7ec258cf3af3f523b6d861fd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L683">Original source, line 683</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "SetBallRigid",
			PySetBallRigid,
			"Sets a ball in rigid mode"
	    )
```

```json
{
  "arguments": [
    "\"SetBallRigid\"",
    "PySetBallRigid",
    "\"Sets a ball in rigid mode\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a6456cc74cdab718399e7931"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-a6456cc74cdab718399e7931`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L689">Original source, line 689</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "GetCurrentEgoPos",
			PyGetCurrentEgoPos,
			"Returns the absolute interpolated position of the current ego ball"
	    )
```

```json
{
  "arguments": [
    "\"GetCurrentEgoPos\"",
    "PyGetCurrentEgoPos",
    "\"Returns the absolute interpolated position of the current ego ball\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-afb994c04e88306d1fdf4591"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-afb994c04e88306d1fdf4591`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L695">Original source, line 695</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "LaunchMissile",
			PyLaunchMissile,
			"Launches a missile"
	    )
```

```json
{
  "arguments": [
    "\"LaunchMissile\"",
    "PyLaunchMissile",
    "\"Launches a missile\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-7d6e30b1ef337ad3506bddb7"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-7d6e30b1ef337ad3506bddb7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L701">Original source, line 701</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "SetBallFormation",
			PySetBallFormation,
			"Sets the formation of a ball"
	    )
```

```json
{
  "arguments": [
    "\"SetBallFormation\"",
    "PySetBallFormation",
    "\"Sets the formation of a ball\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-16e268c26d24fdbfd78c7883"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-16e268c26d24fdbfd78c7883`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L707">Original source, line 707</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "FormationFollow",
			PyFormationFollow,
			"Joins an existing formation"
	    )
```

```json
{
  "arguments": [
    "\"FormationFollow\"",
    "PyFormationFollow",
    "\"Joins an existing formation\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-17cc132142ecdb359d320708"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-17cc132142ecdb359d320708`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L713">Original source, line 713</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "LoadFormations",
			PyLoadFormations,
			"Load formation static data"
	    )
```

```json
{
  "arguments": [
    "\"LoadFormations\"",
    "PyLoadFormations",
    "\"Load formation static data\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-0d385436a73be4f0e6f68efa"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-0d385436a73be4f0e6f68efa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L719">Original source, line 719</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
		    "SetBallNotInParkCallback",
			PySetBallNotInParkCallback,
			"Set a python callback to use when you get a ball not in park error"
		)
```

```json
{
  "arguments": [
    "\"SetBallNotInParkCallback\"",
    "PySetBallNotInParkCallback",
    "\"Set a python callback to use when you get a ball not in park error\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-2ab4cc60630bd6d172e608a2"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-2ab4cc60630bd6d172e608a2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L725">Original source, line 725</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"EntityWarpIn",
			PyEntityWarpIn,
			"Warps an entity into a position without having to enter warp first"
		)
```

```json
{
  "arguments": [
    "\"EntityWarpIn\"",
    "PyEntityWarpIn",
    "\"Warps an entity into a position without having to enter warp first\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-8b5f4f30b114b398b736f1c1"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-8b5f4f30b114b398b736f1c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L731">Original source, line 731</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"AdjustTimes",
			PyAdjustTimes,
			"When you need to move all the time tracking for the park and its balls, this is your man.  If you're not doing this from an OnSimClockRebase, you're probably doing it wrong."
		)
```

```json
{
  "arguments": [
    "\"AdjustTimes\"",
    "PyAdjustTimes",
    "\"When you need to move all the time tracking for the park and its balls, this is your man.  If you're not doing this from an OnSimClockRebase, you're probably doing it wrong.\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-26d87a974780dbd8450e978e"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-26d87a974780dbd8450e978e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L737">Original source, line 737</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"GetBallBoxKeys",
			PyGetBallBoxKeys,
			"Get a list of box keys [(level, ix, iy, iz)...] that a ball is in"
		)
```

```json
{
  "arguments": [
    "\"GetBallBoxKeys\"",
    "PyGetBallBoxKeys",
    "\"Get a list of box keys [(level, ix, iy, iz)...] that a ball is in\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-522a1fff9472cd2f71de1f59"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-522a1fff9472cd2f71de1f59`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L743">Original source, line 743</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"GetBoxChildren",
			PyGetBoxChildren,
			"Describes the contents of a box: ([child box_keys...], [ballIDs...], [staticCollidableIDs]). Intended mostly as debugging aid"
		)
```

```json
{
  "arguments": [
    "\"GetBoxChildren\"",
    "PyGetBoxChildren",
    "\"Describes the contents of a box: ([child box_keys...], [ballIDs...], [staticCollidableIDs]). Intended mostly as debugging aid\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-63e9a795e7a78602b4720723"></a>

## MAP\_METHOD\_AS\_METHOD

**macro\_use** · `s-63e9a795e7a78602b4720723`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L749">Original source, line 749</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

```cpp
MAP_METHOD_AS_METHOD
		(
			"GetBoxKey",
            PyGetBoxKey,
            "Describes the box key (ix, iy, iz) that contains a point at a given level. Intended mostly as debugging aid"
		)
```

```json
{
  "arguments": [
    "\"GetBoxKey\"",
    "PyGetBoxKey",
    "\"Describes the box key (ix, iy, iz) that contains a point at a given level. Intended mostly as debugging aid\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-786dee44c0cb9c00da96f71f"></a>

## EXPOSURE\_END

**macro\_use** · `s-786dee44c0cb9c00da96f71f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ballpark_Blue.cpp#L755">Original source, line 755</a>

Enclosing declaration: [Ballpark::ExposeToBlue](Ballpark_Blue.cpp.md#s-e3bc6db6c1efecf669287eec)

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
