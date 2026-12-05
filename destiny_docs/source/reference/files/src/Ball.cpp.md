# src/Ball.cpp

Source SHA-256: `cac570282018a3703fc5f08b857140fe6f55de2c30b1267a65a1273fbe12aae4`

[Catalog](../../index.md)

<a id="s-e515d640a0fe5c7787300b0b"></a>

## "StdAfx.h"

**include** · `s-e515d640a0fe5c7787300b0b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2014 CCP ehf.
```

<a id="s-d4a8d5636a0e7f94c8386973"></a>

## "Ball.h"

**include** · `s-d4a8d5636a0e7f94c8386973`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L4">Original source, line 4</a>

```cpp
#include "Ball.h"
```

<a id="s-43cee67263a6fdef5f2a03fe"></a>

## "Ballpark.h"

**include** · `s-43cee67263a6fdef5f2a03fe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L5">Original source, line 5</a>

```cpp
#include "Ballpark.h"
```

<a id="s-75047de981dcc0ec1921c0f7"></a>

## "Partition.h"

**include** · `s-75047de981dcc0ec1921c0f7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L6">Original source, line 6</a>

```cpp
#include "Partition.h"
```

<a id="s-ae8c8c3bc4b4e16b0b44be6e"></a>

## "Settings.h"

**include** · `s-ae8c8c3bc4b4e16b0b44be6e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L7">Original source, line 7</a>

```cpp
#include "Settings.h"
```

<a id="s-2aac2fda7f418c3cdfc3ac35"></a>

## "Box.h"

**include** · `s-2aac2fda7f418c3cdfc3ac35`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L8">Original source, line 8</a>

```cpp
#include "Box.h"
```

<a id="s-36202d9a52d194eff455ee45"></a>

## ABS

**macro\_definition** · `s-36202d9a52d194eff455ee45`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L10">Original source, line 10</a>

```cpp
#define ABS(X) ((X)<0.0?-(X):(X))
```

```json
{
  "parameters": "(X)",
  "replacement": "((X)<0.0?-(X):(X))"
}
```

<a id="s-9033f596fa966f7d68c319c5"></a>

## MIN

**macro\_definition** · `s-9033f596fa966f7d68c319c5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L11">Original source, line 11</a>

```cpp
#define MIN(X,Y) ((X)<(Y)?(X):(Y))
```

```json
{
  "parameters": "(X,Y)",
  "replacement": "((X)<(Y)?(X):(Y))"
}
```

<a id="s-4dd26e0508764ac6f3a7b4cf"></a>

## SIGNUM

**macro\_definition** · `s-4dd26e0508764ac6f3a7b4cf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L12">Original source, line 12</a>

```cpp
#define SIGNUM(X) ((X)>=0.0?1.0:-1.0)
```

```json
{
  "parameters": "(X)",
  "replacement": "((X)>=0.0?1.0:-1.0)"
}
```

<a id="s-132ee6bb0f1928d916e06299"></a>

## \_HALFPI\_

**macro\_definition** · `s-132ee6bb0f1928d916e06299`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L14">Original source, line 14</a>

```cpp
#define _HALFPI_  1.57079632679489655
```

```json
{
  "replacement": "1.57079632679489655"
}
```

<a id="s-03d7f842902617e2b969284a"></a>

## \_PI\_

**macro\_definition** · `s-03d7f842902617e2b969284a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L15">Original source, line 15</a>

```cpp
#define _PI_  3.1415926535897931
```

```json
{
  "replacement": "3.1415926535897931"
}
```

<a id="s-fd42f8d3e0662f1fb7b4e65f"></a>

## \_2PI\_

**macro\_definition** · `s-fd42f8d3e0662f1fb7b4e65f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L16">Original source, line 16</a>

```cpp
#define _2PI_ 6.2831853071795862
```

```json
{
  "replacement": "6.2831853071795862"
}
```

<a id="s-ce2428f8202cce3a59a5860d"></a>

## Modulo2pi

**function** · `s-ce2428f8202cce3a59a5860d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L18">Original source, line 18</a>

```cpp
void Modulo2pi(double& a,double& b);
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "a",
      "spelling": "double& a",
      "type": "double&"
    },
    {
      "default": "",
      "name": "b",
      "spelling": "double& b",
      "type": "double&"
    }
  ],
  "role": "declaration",
  "type": "void"
}
```

<a id="s-386937241bd85b30a033df4d"></a>

## a

**parameter** · `s-386937241bd85b30a033df4d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L18">Original source, line 18</a>

Enclosing declaration: [Modulo2pi](Ball.cpp.md#s-ce2428f8202cce3a59a5860d)

```cpp
double& a
```

```json
{
  "type": "double"
}
```

<a id="s-b801511678c3df4eb896ed53"></a>

## b

**parameter** · `s-b801511678c3df4eb896ed53`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L18">Original source, line 18</a>

Enclosing declaration: [Modulo2pi](Ball.cpp.md#s-ce2428f8202cce3a59a5860d)

```cpp
double& b
```

```json
{
  "type": "double"
}
```

<a id="s-549d414db790df57febc5210"></a>

## floatrand

**function** · `s-549d414db790df57febc5210`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L19">Original source, line 19</a>

```cpp
double floatrand(double a,double b)
```

```json
{
  "parameters": [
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
    }
  ],
  "role": "definition",
  "type": "double"
}
```

<a id="s-197c7fec398c7b1a54c7a6ba"></a>

## a

**parameter** · `s-197c7fec398c7b1a54c7a6ba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L19">Original source, line 19</a>

Enclosing declaration: [floatrand](Ball.cpp.md#s-549d414db790df57febc5210)

```cpp
double a
```

```json
{
  "type": "double"
}
```

<a id="s-0c34381cee47b6c954183aff"></a>

## b

**parameter** · `s-0c34381cee47b6c954183aff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L19">Original source, line 19</a>

Enclosing declaration: [floatrand](Ball.cpp.md#s-549d414db790df57febc5210)

```cpp
double b
```

```json
{
  "type": "double"
}
```

<a id="s-374f656091f06ca71824108c"></a>

## BLUE\_DEFINE\_INTERFACE

**macro\_use** · `s-374f656091f06ca71824108c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L24">Original source, line 24</a>

```cpp
BLUE_DEFINE_INTERFACE( IEveReferencePoint )
```

```json
{
  "arguments": [
    "IEveReferencePoint"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-d30c0bf630636a721e8ea149"></a>

## s\_ch

**variable** · `s-d30c0bf630636a721e8ea149`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L26">Original source, line 26</a>

```cpp
static CcpLogChannel_t s_ch = CCP_LOG_DEFINE_CHANNEL( "Ball" );
```

```json
{
  "initializer": "CCP_LOG_DEFINE_CHANNEL( \"Ball\" )",
  "qualifiers": [
    "static"
  ],
  "role": "declaration",
  "type": "CcpLogChannel_t"
}
```

<a id="s-6771205f9cf2c2499f9836bf"></a>

## CCP\_LOG\_DEFINE\_CHANNEL

**macro\_use** · `s-6771205f9cf2c2499f9836bf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L26">Original source, line 26</a>

Enclosing declaration: [s\_ch](Ball.cpp.md#s-d30c0bf630636a721e8ea149)

```cpp
CCP_LOG_DEFINE_CHANNEL( "Ball" )
```

```json
{
  "arguments": [
    "\"Ball\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-98152c2dd3a0b6d8c4d21568"></a>

## count

**variable** · `s-98152c2dd3a0b6d8c4d21568`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L28">Original source, line 28</a>

```cpp
static int count = 0;
```

```json
{
  "initializer": "0",
  "qualifiers": [
    "static"
  ],
  "role": "declaration",
  "type": "int"
}
```

<a id="s-fe8b2d14557f44458dd7a191"></a>

## ballCount

**variable** · `s-fe8b2d14557f44458dd7a191`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L29">Original source, line 29</a>

```cpp
static int ballCount = 0;
```

```json
{
  "initializer": "0",
  "qualifiers": [
    "static"
  ],
  "role": "declaration",
  "type": "int"
}
```

<a id="s-fb8ffd45c530c3bba5629d2d"></a>

## DSTCSTACKTRACE

**macro\_definition** · `s-fb8ffd45c530c3bba5629d2d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L31">Original source, line 31</a>

```cpp
#define DSTCSTACKTRACE()
```

```json
{
  "parameters": "()"
}
```

```text
//__try{RaiseException(0, 0, 0, NULL);}__except (StackTrace(GetExceptionInformation())){}
```

<a id="s-ef8c4ff4d1eefafa248ee22d"></a>

## ClientBall::ClientBall

**constructor** · `s-ef8c4ff4d1eefafa248ee22d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L33">Original source, line 33</a>

```cpp
ClientBall::ClientBall(IRoot *lockobj) :
    mLastYaw(0.0),
    mLastPitch(0.0),
    mLastRoll(0.0),
    mYawSpeed(0.0),
    mPitchSpeed(0.0),
    mPosUpdateTime(0),
    mRotUpdateTime(0),
    mElapsed(0.0),
    mCenterDist(-1.0),
	mMaxAngle(0.25f),
	mMaxAngularVelocity(0.5f * float( _PI_ )),
	mInvInertiaTensor(-1.0),
	mCurrentVelocityInfluence(1.0f),
    mLastTick(-1),
	mShowBoxes(false),
	mProcessingImpact(false),
	mMinimumAngularVelocity(0.01f),
	mSpeedModifier(10.0f)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "lockobj",
      "spelling": "IRoot *lockobj",
      "type": "IRoot *"
    }
  ],
  "role": "definition"
}
```

```text
//__try{RaiseException(0, 0, 0, NULL);}__except (StackTrace(GetExceptionInformation())){}
```

<a id="s-f9fdf4603ebf9f7452eeb7ad"></a>

## lockobj

**parameter** · `s-f9fdf4603ebf9f7452eeb7ad`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L33">Original source, line 33</a>

Enclosing declaration: [ClientBall::ClientBall](Ball.cpp.md#s-ef8c4ff4d1eefafa248ee22d)

```cpp
IRoot *lockobj
```

```json
{
  "type": "IRoot"
}
```

<a id="s-d5bd54136c3c0aadc31d1c1c"></a>

## \_PI\_

**macro\_use** · `s-d5bd54136c3c0aadc31d1c1c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L44">Original source, line 44</a>

Enclosing declaration: [ClientBall::ClientBall](Ball.cpp.md#s-ef8c4ff4d1eefafa248ee22d)

```cpp
_PI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-462c9a23519d3abdc844ca0b"></a>

## Ball::Ball

**constructor** · `s-462c9a23519d3abdc844ca0b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L61">Original source, line 61</a>

```cpp
Ball::Ball(IRoot* lockobj) :
    mPark(0),
    mRadius(0.0),
    mMass(0.0),
    isFree(false),
    isMassive(false),
    isGlobal(false),
    isSpaceJunk(false),
    isCloaked(0),
    mHarmonic(-1),
    mAllianceID(-1),
    mCorporationID(-1),
    mFormationID(-1),
    mMaxVel(0.0),
    mSpeedFraction(1.0),
    mAgility(1.0),
	mMaxAngVel( 1.0f ),
	mRoll( 0.0f ),
	mRotAgility( 0.9f ),
	mNewRot( 0.f, 0.f, 0.f, 1.f ),
	mOldRot( 0.f, 0.f, 0.f, 1.f ),
	mNewAngVel( 0.f, 0.f, 0.f ),
	mOldAngVel( 0.f, 0.f, 0.f ),
    mNewYaw(0.0),
    mOldYaw(0.0),
    mNewPitch(0.0),
    mOldPitch(0.0),
    mNewRoll(0.0),
    mOldRoll(0.0),
    mNewRollSpeed(0.0),
    mOldRollSpeed(0.0),
    mYawDelta(0.0),
    mNewTime(0),
    mOldTime(0),
    mMode(DSTBALL_STOP),
    mFollowRange(10.0),
    mFollowId(0),
    mOwnerId(0),
    mFollowPtr(0),
    mTimeFactor(1.0),
    mLastCollision(-1.0),
    mWithinRange(false),
    mHandled(false),
    mInDeadBubble(false),
    mHasProximity(false),
    mNotificationRange(0.0),
    mTrackingPtr(0),
    mTrackingRange(0.0),
    mWithinTrackingRange(false),
    PARENTLOCK(mMiniBalls),
	PARENTLOCK(mMiniBoxes),
	PARENTLOCK(mMiniCapsules)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "lockobj",
      "spelling": "IRoot* lockobj",
      "type": "IRoot*"
    }
  ],
  "role": "definition"
}
```

<a id="s-4a85bd87c81d464fec53983a"></a>

## lockobj

**parameter** · `s-4a85bd87c81d464fec53983a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L61">Original source, line 61</a>

Enclosing declaration: [Ball::Ball](Ball.cpp.md#s-462c9a23519d3abdc844ca0b)

```cpp
IRoot* lockobj
```

```json
{
  "type": "IRoot"
}
```

<a id="s-61f79159ffac24f40138450b"></a>

## PARENTLOCK

**macro\_use** · `s-61f79159ffac24f40138450b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L110">Original source, line 110</a>

Enclosing declaration: [Ball::Ball](Ball.cpp.md#s-462c9a23519d3abdc844ca0b)

```cpp
PARENTLOCK(mMiniBalls)
```

```json
{
  "arguments": [
    "mMiniBalls"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-de46dd1273adf2d45503e616"></a>

## PARENTLOCK

**macro\_use** · `s-de46dd1273adf2d45503e616`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L111">Original source, line 111</a>

Enclosing declaration: [Ball::Ball](Ball.cpp.md#s-462c9a23519d3abdc844ca0b)

```cpp
PARENTLOCK(mMiniBoxes)
```

```json
{
  "arguments": [
    "mMiniBoxes"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-75f118e4f778a970813b4213"></a>

## PARENTLOCK

**macro\_use** · `s-75f118e4f778a970813b4213`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L112">Original source, line 112</a>

Enclosing declaration: [Ball::Ball](Ball.cpp.md#s-462c9a23519d3abdc844ca0b)

```cpp
PARENTLOCK(mMiniCapsules)
```

```json
{
  "arguments": [
    "mMiniCapsules"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-341fb8867521f49a90714b06"></a>

## Ball::~Ball

**destructor** · `s-341fb8867521f49a90714b06`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L124">Original source, line 124</a>

```cpp
Ball::~Ball()
```

```json
{
  "role": "definition"
}
```

```text
//--------------------------------------------------------------------
```

```text
// Destructor
```

```text
//--------------------------------------------------------------------
```

<a id="s-818815eabe4af112d168d4b6"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-818815eabe4af112d168d4b6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L128">Original source, line 128</a>

Enclosing declaration: [Ball::~Ball](Ball.cpp.md#s-341fb8867521f49a90714b06)

```cpp
CCP_LOG_CH( s_ch,"Ball:%p destroyed. Total is: %d\n",this,ballCount)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Ball:%p destroyed. Total is: %d\\n\"",
    "this",
    "ballCount"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-4ea01c9f82f31be40727cd06"></a>

## ClientBall::~ClientBall

**destructor** · `s-4ea01c9f82f31be40727cd06`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L135">Original source, line 135</a>

```cpp
ClientBall::~ClientBall()
```

```json
{
  "role": "definition"
}
```

```text
//--------------------------------------------------------------------
```

```text
// Destructor
```

```text
//--------------------------------------------------------------------
```

<a id="s-8e686389a0513d0619eb586a"></a>

## Py\_DECREF

**macro\_use** · `s-8e686389a0513d0619eb586a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L137">Original source, line 137</a>

Enclosing declaration: [ClientBall::~ClientBall](Ball.cpp.md#s-4ea01c9f82f31be40727cd06)

```cpp
Py_DECREF(mBoxList)
```

```json
{
  "arguments": [
    "mBoxList"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-0075cda30784776a7a1c6827"></a>

## Ball::RegisterBallNotInPark

**method** · `s-0075cda30784776a7a1c6827`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L144">Original source, line 144</a>

```cpp
void Ball::RegisterBallNotInPark()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// RegisterBallNotInPark attempts to call a python callback to deal with BallNotInPark errors
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-ef1f0d96d4a26eb07fc16f79"></a>

## Py\_None

**macro\_use** · `s-ef1f0d96d4a26eb07fc16f79`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L146">Original source, line 146</a>

Enclosing declaration: [Ball::RegisterBallNotInPark](Ball.cpp.md#s-0075cda30784776a7a1c6827)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-1841b164ce75b068c0002343"></a>

## gil

**local** · `s-1841b164ce75b068c0002343`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L148">Original source, line 148</a>

Enclosing declaration: [Ball::RegisterBallNotInPark](Ball.cpp.md#s-0075cda30784776a7a1c6827)

```cpp
auto gil = PyGILState_Ensure();
```

```json
{
  "initializer": "PyGILState_Ensure()",
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-e4bdb5f1242baf8561e387f1"></a>

## ON\_BLOCK\_EXIT

**macro\_use** · `s-e4bdb5f1242baf8561e387f1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L149">Original source, line 149</a>

Enclosing declaration: [Ball::RegisterBallNotInPark](Ball.cpp.md#s-0075cda30784776a7a1c6827)

```cpp
ON_BLOCK_EXIT([&gil] { PyGILState_Release(gil); })
```

```json
{
  "arguments": [
    "[&gil] { PyGILState_Release(gil); }"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-48a9df2560129e525e66dbf2"></a>

## \<lambda@149:23\>

**lambda** · `s-48a9df2560129e525e66dbf2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L149">Original source, line 149</a>

Enclosing declaration: [Ball::RegisterBallNotInPark](Ball.cpp.md#s-0075cda30784776a7a1c6827)

```cpp
[&gil]
```

<a id="s-eab70988e8c97b711b6ab59d"></a>

## pyThis

**local** · `s-eab70988e8c97b711b6ab59d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L150">Original source, line 150</a>

Enclosing declaration: [Ball::RegisterBallNotInPark](Ball.cpp.md#s-0075cda30784776a7a1c6827)

```cpp
PyObject* pyThis = PyOS->WrapBlueObject((IBall *)this);
```

```json
{
  "initializer": "PyOS->WrapBlueObject((IBall *)this)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-93364924fb14185debdd1167"></a>

## ret

**local** · `s-93364924fb14185debdd1167`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L151">Original source, line 151</a>

Enclosing declaration: [Ball::RegisterBallNotInPark](Ball.cpp.md#s-0075cda30784776a7a1c6827)

```cpp
PyObject* ret = PyObject_CallFunction( Ballpark::s_ballNotInParkCallback, (char*)"O", pyThis );
```

```json
{
  "initializer": "PyObject_CallFunction( Ballpark::s_ballNotInParkCallback, (char*)\"O\", pyThis )",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-fdff69c7eeb0dc1d59364f2c"></a>

## Py\_XDECREF

**macro\_use** · `s-fdff69c7eeb0dc1d59364f2c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L152">Original source, line 152</a>

Enclosing declaration: [Ball::RegisterBallNotInPark](Ball.cpp.md#s-0075cda30784776a7a1c6827)

```cpp
Py_XDECREF(pyThis)
```

```json
{
  "arguments": [
    "pyThis"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-5e5a6ad5bf64abb4cf3e5176"></a>

## Py\_XDECREF

**macro\_use** · `s-5e5a6ad5bf64abb4cf3e5176`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L153">Original source, line 153</a>

Enclosing declaration: [Ball::RegisterBallNotInPark](Ball.cpp.md#s-0075cda30784776a7a1c6827)

```cpp
Py_XDECREF(ret)
```

```json
{
  "arguments": [
    "ret"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-e227241742362ac6c7375350"></a>

## Ball::CalculateRelativeVelocities

**method** · `s-e227241742362ac6c7375350`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L161">Original source, line 161</a>

```cpp
void Ball::CalculateRelativeVelocities( Ball* target, bool calcRelative, bool calcRadial, bool calcTransversal, bool calcAngular, Vector3d& relVel, double& radVel, double& shortDist, double& transVel, double& angVel )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "target",
      "spelling": "Ball* target",
      "type": "Ball*"
    },
    {
      "default": "",
      "name": "calcRelative",
      "spelling": "bool calcRelative",
      "type": "bool"
    },
    {
      "default": "",
      "name": "calcRadial",
      "spelling": "bool calcRadial",
      "type": "bool"
    },
    {
      "default": "",
      "name": "calcTransversal",
      "spelling": "bool calcTransversal",
      "type": "bool"
    },
    {
      "default": "",
      "name": "calcAngular",
      "spelling": "bool calcAngular",
      "type": "bool"
    },
    {
      "default": "",
      "name": "relVel",
      "spelling": "Vector3d& relVel",
      "type": "Vector3d&"
    },
    {
      "default": "",
      "name": "radVel",
      "spelling": "double& radVel",
      "type": "double&"
    },
    {
      "default": "",
      "name": "shortDist",
      "spelling": "double& shortDist",
      "type": "double&"
    },
    {
      "default": "",
      "name": "transVel",
      "spelling": "double& transVel",
      "type": "double&"
    },
    {
      "default": "",
      "name": "angVel",
      "spelling": "double& angVel",
      "type": "double&"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Calculates relative velocity of other ball
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-b93e347bd3dc0c264ed79604"></a>

## target

**parameter** · `s-b93e347bd3dc0c264ed79604`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L161">Original source, line 161</a>

Enclosing declaration: [Ball::CalculateRelativeVelocities](Ball.cpp.md#s-e227241742362ac6c7375350)

```cpp
Ball* target
```

```json
{
  "type": "Ball"
}
```

<a id="s-03bd625f93535561782374fa"></a>

## calcRelative

**parameter** · `s-03bd625f93535561782374fa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L161">Original source, line 161</a>

Enclosing declaration: [Ball::CalculateRelativeVelocities](Ball.cpp.md#s-e227241742362ac6c7375350)

```cpp
bool calcRelative
```

```json
{
  "type": "bool"
}
```

<a id="s-8a042dcda7d600502812991a"></a>

## calcRadial

**parameter** · `s-8a042dcda7d600502812991a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L161">Original source, line 161</a>

Enclosing declaration: [Ball::CalculateRelativeVelocities](Ball.cpp.md#s-e227241742362ac6c7375350)

```cpp
bool calcRadial
```

```json
{
  "type": "bool"
}
```

<a id="s-fc1c4e6c95daee1953d9be61"></a>

## calcTransversal

**parameter** · `s-fc1c4e6c95daee1953d9be61`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L161">Original source, line 161</a>

Enclosing declaration: [Ball::CalculateRelativeVelocities](Ball.cpp.md#s-e227241742362ac6c7375350)

```cpp
bool calcTransversal
```

```json
{
  "type": "bool"
}
```

<a id="s-0997426bfd266a83549b7397"></a>

## calcAngular

**parameter** · `s-0997426bfd266a83549b7397`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L161">Original source, line 161</a>

Enclosing declaration: [Ball::CalculateRelativeVelocities](Ball.cpp.md#s-e227241742362ac6c7375350)

```cpp
bool calcAngular
```

```json
{
  "type": "bool"
}
```

<a id="s-99a3797d583b34b41f0be10b"></a>

## relVel

**parameter** · `s-99a3797d583b34b41f0be10b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L161">Original source, line 161</a>

Enclosing declaration: [Ball::CalculateRelativeVelocities](Ball.cpp.md#s-e227241742362ac6c7375350)

```cpp
Vector3d& relVel
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-427a8d9e993f9487cda0b2a0"></a>

## radVel

**parameter** · `s-427a8d9e993f9487cda0b2a0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L161">Original source, line 161</a>

Enclosing declaration: [Ball::CalculateRelativeVelocities](Ball.cpp.md#s-e227241742362ac6c7375350)

```cpp
double& radVel
```

```json
{
  "type": "double"
}
```

<a id="s-a6e20f30ddbe4d1bedb67931"></a>

## shortDist

**parameter** · `s-a6e20f30ddbe4d1bedb67931`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L161">Original source, line 161</a>

Enclosing declaration: [Ball::CalculateRelativeVelocities](Ball.cpp.md#s-e227241742362ac6c7375350)

```cpp
double& shortDist
```

```json
{
  "type": "double"
}
```

<a id="s-49249b2c54b20f56e9c06bcd"></a>

## transVel

**parameter** · `s-49249b2c54b20f56e9c06bcd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L161">Original source, line 161</a>

Enclosing declaration: [Ball::CalculateRelativeVelocities](Ball.cpp.md#s-e227241742362ac6c7375350)

```cpp
double& transVel
```

```json
{
  "type": "double"
}
```

<a id="s-36cd1e182ed712b75d970783"></a>

## angVel

**parameter** · `s-36cd1e182ed712b75d970783`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L161">Original source, line 161</a>

Enclosing declaration: [Ball::CalculateRelativeVelocities](Ball.cpp.md#s-e227241742362ac6c7375350)

```cpp
double& angVel
```

```json
{
  "type": "double"
}
```

<a id="s-0bdf0a17c24856478399ecb7"></a>

## radial

**local** · `s-0bdf0a17c24856478399ecb7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L185">Original source, line 185</a>

Enclosing declaration: [Ball::CalculateRelativeVelocities](Ball.cpp.md#s-e227241742362ac6c7375350)

```cpp
Vector3d radial = target->mNewPos - mNewPos;
```

```json
{
  "initializer": "target->mNewPos - mNewPos",
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// Find the short dist
```

<a id="s-b99d942a630f238bc40a6e57"></a>

## dist

**local** · `s-b99d942a630f238bc40a6e57`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L186">Original source, line 186</a>

Enclosing declaration: [Ball::CalculateRelativeVelocities](Ball.cpp.md#s-e227241742362ac6c7375350)

```cpp
double dist = radial.Length();
```

```json
{
  "initializer": "radial.Length()",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-127847fe536a28aebd5e7dc9"></a>

## transVelVec

**local** · `s-127847fe536a28aebd5e7dc9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L201">Original source, line 201</a>

Enclosing declaration: [Ball::CalculateRelativeVelocities](Ball.cpp.md#s-e227241742362ac6c7375350)

```cpp
Vector3d transVelVec = ( relVel - radVel * radial );
```

```json
{
  "initializer": "( relVel - radVel * radial )",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-d2c4977d2bc2103d678198af"></a>

## omega

**local** · `s-d2c4977d2bc2103d678198af`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L209">Original source, line 209</a>

Enclosing declaration: [Ball::CalculateRelativeVelocities](Ball.cpp.md#s-e227241742362ac6c7375350)

```cpp
Vector3d omega = mNewAngVel;
```

```json
{
  "initializer": "mNewAngVel",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-2ef76ebe9f893c003e8085e0"></a>

## Ball::ClearBoxes

**method** · `s-2ef76ebe9f893c003e8085e0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L228">Original source, line 228</a>

```cpp
void Ball::ClearBoxes()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// ClearBoxes Deletes links to all boxes
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-223854cd2902e591c06a4695"></a>

## i

**local** · `s-223854cd2902e591c06a4695`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L232">Original source, line 232</a>

Enclosing declaration: [Ball::ClearBoxes](Ball.cpp.md#s-2ef76ebe9f893c003e8085e0)

```cpp
int i;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-d0237e678366c66df8669962"></a>

## Ball::AddProximitySensor

**method** · `s-d0237e678366c66df8669962`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L244">Original source, line 244</a>

```cpp
long Ball::AddProximitySensor(float range, double period, int shuffle, bool onlyInteractives)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "range",
      "spelling": "float range",
      "type": "float"
    },
    {
      "default": "",
      "name": "period",
      "spelling": "double period",
      "type": "double"
    },
    {
      "default": "",
      "name": "shuffle",
      "spelling": "int shuffle",
      "type": "int"
    },
    {
      "default": "",
      "name": "onlyInteractives",
      "spelling": "bool onlyInteractives",
      "type": "bool"
    }
  ],
  "role": "definition",
  "type": "long"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// AddProximitySensor adds a proximity sensor with the given range to the ball
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-67f835e19a7cf66184d8b6c6"></a>

## range

**parameter** · `s-67f835e19a7cf66184d8b6c6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L244">Original source, line 244</a>

Enclosing declaration: [Ball::AddProximitySensor](Ball.cpp.md#s-d0237e678366c66df8669962)

```cpp
float range
```

```json
{
  "type": "float"
}
```

<a id="s-0dfa1b437dc95d1d1839464b"></a>

## period

**parameter** · `s-0dfa1b437dc95d1d1839464b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L244">Original source, line 244</a>

Enclosing declaration: [Ball::AddProximitySensor](Ball.cpp.md#s-d0237e678366c66df8669962)

```cpp
double period
```

```json
{
  "type": "double"
}
```

<a id="s-b3a6545309c3c839352dd372"></a>

## shuffle

**parameter** · `s-b3a6545309c3c839352dd372`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L244">Original source, line 244</a>

Enclosing declaration: [Ball::AddProximitySensor](Ball.cpp.md#s-d0237e678366c66df8669962)

```cpp
int shuffle
```

```json
{
  "type": "int"
}
```

<a id="s-eaedc7d173d88fa9a2fc9c88"></a>

## onlyInteractives

**parameter** · `s-eaedc7d173d88fa9a2fc9c88`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L244">Original source, line 244</a>

Enclosing declaration: [Ball::AddProximitySensor](Ball.cpp.md#s-d0237e678366c66df8669962)

```cpp
bool onlyInteractives
```

```json
{
  "type": "bool"
}
```

<a id="s-7a2084a316564eaeb41c9d46"></a>

## Ball::UpdateProximityStatus

**method** · `s-7a2084a316564eaeb41c9d46`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L266">Original source, line 266</a>

```cpp
void Ball::UpdateProximityStatus()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// UpdateProximityStatus removes a previously added proximity sensor
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-947774a90aaa81e3667065d9"></a>

## Ball::RemoveProximitySensor

**method** · `s-947774a90aaa81e3667065d9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L284">Original source, line 284</a>

```cpp
void Ball::RemoveProximitySensor()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// RemoveProximitySensor removes a previously added proximity sensor
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-f02e999e56ec69e985faa53f"></a>

## Ball::SnapOrientation

**method** · `s-f02e999e56ec69e985faa53f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L290">Original source, line 290</a>

```cpp
void Ball::SnapOrientation()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

<a id="s-60615c2e62c9475920d4ce91"></a>

## vel2

**local** · `s-60615c2e62c9475920d4ce91`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L294">Original source, line 294</a>

Enclosing declaration: [Ball::SnapOrientation](Ball.cpp.md#s-f02e999e56ec69e985faa53f)

```cpp
const auto vel2 = mNewVel.LengthSq();
```

```json
{
  "initializer": "mNewVel.LengthSq()",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// Set the orientation in the direction of the velocity vector or
```

```text
// last goto.  Stop any rotation of the ship.
```

<a id="s-ebc600987466f4c2f68b0573"></a>

## direction

**local** · `s-ebc600987466f4c2f68b0573`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L296">Original source, line 296</a>

Enclosing declaration: [Ball::SnapOrientation](Ball.cpp.md#s-f02e999e56ec69e985faa53f)

```cpp
Vector3 direction;
```

```json
{
  "role": "declaration",
  "type": "Vector3"
}
```

<a id="s-82161c1ff2411a9bcac84b8b"></a>

## lenDir

**local** · `s-82161c1ff2411a9bcac84b8b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L307">Original source, line 307</a>

Enclosing declaration: [Ball::SnapOrientation](Ball.cpp.md#s-f02e999e56ec69e985faa53f)

```cpp
const auto lenDir = Length( direction );
```

```json
{
  "initializer": "Length( direction )",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-5ba2b3446f0878491ae291ab"></a>

## vec

**local** · `s-5ba2b3446f0878491ae291ab`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L314">Original source, line 314</a>

Enclosing declaration: [Ball::SnapOrientation](Ball.cpp.md#s-f02e999e56ec69e985faa53f)

```cpp
const auto vec = Cross( Vector3( 0., 0., 1. ), direction );
```

```json
{
  "initializer": "Cross( Vector3( 0., 0., 1. ), direction )",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-8e50a5f90ba3ff1c2d43e7d1"></a>

## angle

**local** · `s-8e50a5f90ba3ff1c2d43e7d1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L315">Original source, line 315</a>

Enclosing declaration: [Ball::SnapOrientation](Ball.cpp.md#s-f02e999e56ec69e985faa53f)

```cpp
const auto angle = std::acos( std::max( -1.0f, std::min( 1.0f, direction.z / lenDir ) ) );
```

```json
{
  "initializer": "std::acos( std::max( -1.0f, std::min( 1.0f, direction.z / lenDir ) ) )",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-cf9b9e51c9dec444ad3154a4"></a>

## invMat

**local** · `s-cf9b9e51c9dec444ad3154a4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L320">Original source, line 320</a>

Enclosing declaration: [Ball::SnapOrientation](Ball.cpp.md#s-f02e999e56ec69e985faa53f)

```cpp
const auto invMat = RotationMatrix( Conjugate( mNewRot ) );
```

```json
{
  "initializer": "RotationMatrix( Conjugate( mNewRot ) )",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// Need to fix the roll to point up
```

```text
// This matrix transforms from world frame to ship frame
```

<a id="s-980b63ece114c6d1557c8cb4"></a>

## up

**local** · `s-980b63ece114c6d1557c8cb4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L321">Original source, line 321</a>

Enclosing declaration: [Ball::SnapOrientation](Ball.cpp.md#s-f02e999e56ec69e985faa53f)

```cpp
const auto up = TransformCoord( Vector3( 0.0f, 1.0f, 0.0f ), invMat );
```

```json
{
  "initializer": "TransformCoord( Vector3( 0.0f, 1.0f, 0.0f ), invMat )",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-d5bb226334f14e84a5dbcd96"></a>

## upRoll

**local** · `s-d5bb226334f14e84a5dbcd96`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L322">Original source, line 322</a>

Enclosing declaration: [Ball::SnapOrientation](Ball.cpp.md#s-f02e999e56ec69e985faa53f)

```cpp
const auto upRoll = std::fabs( up.z < 0.99f ) ? std::atan2( -up.x, up.y ) : 0.0f;
```

```json
{
  "initializer": "std::fabs( up.z < 0.99f ) ? std::atan2( -up.x, up.y ) : 0.0f",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-6ea615d58ea35278826d4c35"></a>

## mat

**local** · `s-6ea615d58ea35278826d4c35`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L325">Original source, line 325</a>

Enclosing declaration: [Ball::SnapOrientation](Ball.cpp.md#s-f02e999e56ec69e985faa53f)

```cpp
const auto mat = RotationMatrix( mNewRot );
```

```json
{
  "initializer": "RotationMatrix( mNewRot )",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// Rotate around the new heading
```

<a id="s-1f0aa69af557dc7533235bb3"></a>

## heading

**local** · `s-1f0aa69af557dc7533235bb3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L326">Original source, line 326</a>

Enclosing declaration: [Ball::SnapOrientation](Ball.cpp.md#s-f02e999e56ec69e985faa53f)

```cpp
const auto heading = TransformCoord( Vector3( 0.0f, 0.0f, 1.0f ), mat );
```

```json
{
  "initializer": "TransformCoord( Vector3( 0.0f, 0.0f, 1.0f ), mat )",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-61237dbc7df553e936c710c3"></a>

## Ball::CalculateYawPitchRoll

**method** · `s-61237dbc7df553e936c710c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L335">Original source, line 335</a>

```cpp
void Ball::CalculateYawPitchRoll(bool snap)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "snap",
      "spelling": "bool snap",
      "type": "bool"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-821ba05f1bcc4f490deffecc"></a>

## snap

**parameter** · `s-821ba05f1bcc4f490deffecc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L335">Original source, line 335</a>

Enclosing declaration: [Ball::CalculateYawPitchRoll](Ball.cpp.md#s-61237dbc7df553e936c710c3)

```cpp
bool snap
```

```json
{
  "type": "bool"
}
```

<a id="s-371a659e43d0c930e0a8744a"></a>

## offset

**local** · `s-371a659e43d0c930e0a8744a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L356">Original source, line 356</a>

Enclosing declaration: [Ball::CalculateYawPitchRoll](Ball.cpp.md#s-61237dbc7df553e936c710c3)

```cpp
Vector3d offset;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// Define some constants
```

<a id="s-6df27e561ea513188127701b"></a>

## direction

**local** · `s-6df27e561ea513188127701b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L357">Original source, line 357</a>

Enclosing declaration: [Ball::CalculateYawPitchRoll](Ball.cpp.md#s-61237dbc7df553e936c710c3)

```cpp
Vector3d direction;
```

```json
{
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-2008b8af1bf04debeb3e06cf"></a>

## massModifier

**local** · `s-2008b8af1bf04debeb3e06cf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L360">Original source, line 360</a>

Enclosing declaration: [Ball::CalculateYawPitchRoll](Ball.cpp.md#s-61237dbc7df553e936c710c3)

```cpp
double massModifier = mMass/mPark->mFriction;
```

```json
{
  "initializer": "mMass/mPark->mFriction",
  "role": "declaration",
  "type": "double"
}
```

```text
// massModifiers is used to make heavier ships slower in rotations
```

<a id="s-1b7830db8620869cb05e08bc"></a>

## vel2

**local** · `s-1b7830db8620869cb05e08bc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L372">Original source, line 372</a>

Enclosing declaration: [Ball::CalculateYawPitchRoll](Ball.cpp.md#s-61237dbc7df553e936c710c3)

```cpp
double vel2 = mNewVel.LengthSq();
```

```json
{
  "initializer": "mNewVel.LengthSq()",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-9f4082cba28facef7aff332e"></a>

## MIN

**macro\_use** · `s-9f4082cba28facef7aff332e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L394">Original source, line 394</a>

Enclosing declaration: [Ball::CalculateYawPitchRoll](Ball.cpp.md#s-61237dbc7df553e936c710c3)

```cpp
MIN(1.0, massModifier * MIN(15.0, (mPark->mCurrentTime-mEffectStamp)*2))
```

```json
{
  "arguments": [
    "1.0",
    "massModifier * MIN(15.0, (mPark->mCurrentTime-mEffectStamp)*2)"
  ],
  "resolution": "source_definition"
}
```

<a id="s-c69eb34c8a507736d4be5300"></a>

## MIN

**macro\_use** · `s-c69eb34c8a507736d4be5300`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L394">Original source, line 394</a>

Enclosing declaration: [MIN](Ball.cpp.md#s-9f4082cba28facef7aff332e)

```cpp
MIN(15.0, (mPark->mCurrentTime-mEffectStamp)*2)
```

```json
{
  "arguments": [
    "15.0",
    "(mPark->mCurrentTime-mEffectStamp)*2"
  ],
  "resolution": "source_definition"
}
```

<a id="s-2d3ec45781b9fa865bc327d3"></a>

## r

**local** · `s-2d3ec45781b9fa865bc327d3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L417">Original source, line 417</a>

Enclosing declaration: [Ball::CalculateYawPitchRoll](Ball.cpp.md#s-61237dbc7df553e936c710c3)

```cpp
double r = direction.Length();
```

```json
{
  "initializer": "direction.Length()",
  "role": "declaration",
  "type": "double"
}
```

```text
// Same thing with pitch
```

<a id="s-fa58f92d3af42c8bc57c3325"></a>

## tmp

**local** · `s-fa58f92d3af42c8bc57c3325`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L438">Original source, line 438</a>

Enclosing declaration: [Ball::CalculateYawPitchRoll](Ball.cpp.md#s-61237dbc7df553e936c710c3)

```cpp
double tmp = 1.0/(1.0 + massModifier*0.5);
```

```json
{
  "initializer": "1.0/(1.0 + massModifier*0.5)",
  "role": "declaration",
  "type": "double"
}
```

```text
// Now actually make the angle change smooth, and dependent on mass.
```

<a id="s-ecbe8b3c43e96c24d240acff"></a>

## \_HALFPI\_

**macro\_use** · `s-ecbe8b3c43e96c24d240acff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L452">Original source, line 452</a>

Enclosing declaration: [Ball::CalculateYawPitchRoll](Ball.cpp.md#s-61237dbc7df553e936c710c3)

```cpp
_HALFPI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-0397cce4969e132e18ae4fc2"></a>

## \_HALFPI\_

**macro\_use** · `s-0397cce4969e132e18ae4fc2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L452">Original source, line 452</a>

Enclosing declaration: [Ball::CalculateYawPitchRoll](Ball.cpp.md#s-61237dbc7df553e936c710c3)

```cpp
_HALFPI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-41a54e387b8aeb77b421db8e"></a>

## \_HALFPI\_

**macro\_use** · `s-41a54e387b8aeb77b421db8e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L461">Original source, line 461</a>

Enclosing declaration: [Ball::CalculateYawPitchRoll](Ball.cpp.md#s-61237dbc7df553e936c710c3)

```cpp
_HALFPI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-377430a029e275f689585db9"></a>

## \_HALFPI\_

**macro\_use** · `s-377430a029e275f689585db9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L461">Original source, line 461</a>

Enclosing declaration: [Ball::CalculateYawPitchRoll](Ball.cpp.md#s-61237dbc7df553e936c710c3)

```cpp
_HALFPI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-833561cba4484b385d704018"></a>

## Ball::DispatchCollisions

**method** · `s-833561cba4484b385d704018`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L468">Original source, line 468</a>

```cpp
void Ball::DispatchCollisions()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// DispatchCollisions dispatches deco messages for collision events
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-a361de0f775d492d54e6e217"></a>

## size

**local** · `s-a361de0f775d492d54e6e217`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L470">Original source, line 470</a>

Enclosing declaration: [Ball::DispatchCollisions](Ball.cpp.md#s-833561cba4484b385d704018)

```cpp
size_t size = mCollisions.size();
```

```json
{
  "initializer": "mCollisions.size()",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-69f44ffe000d56adac32111c"></a>

## i

**local** · `s-69f44ffe000d56adac32111c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L474">Original source, line 474</a>

Enclosing declaration: [Ball::DispatchCollisions](Ball.cpp.md#s-833561cba4484b385d704018)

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

<a id="s-a75f83dde2c20f9c421aad99"></a>

## Ball::CheckForProximity

**method** · `s-a75f83dde2c20f9c421aad99`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L494">Original source, line 494</a>

```cpp
void Ball::CheckForProximity()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// CheckForProximity checks whether balls traverse any of the current sensors
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-7af63376c6b1253b516cdc15"></a>

## Ball::CheckForProximity\_NotificationRange

**method** · `s-7af63376c6b1253b516cdc15`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L520">Original source, line 520</a>

```cpp
void Ball::CheckForProximity_NotificationRange()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

<a id="s-ff5d5d4689521c5621f67ad6"></a>

## sendNotification

**local** · `s-ff5d5d4689521c5621f67ad6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L522">Original source, line 522</a>

Enclosing declaration: [Ball::CheckForProximity\_NotificationRange](Ball.cpp.md#s-7af63376c6b1253b516cdc15)

```cpp
bool sendNotification = false;
```

```json
{
  "initializer": "false",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-789c2c5300216a4ed27e4776"></a>

## inside

**local** · `s-789c2c5300216a4ed27e4776`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L523">Original source, line 523</a>

Enclosing declaration: [Ball::CheckForProximity\_NotificationRange](Ball.cpp.md#s-7af63376c6b1253b516cdc15)

```cpp
bool inside = false;
```

```json
{
  "initializer": "false",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-cd4e4f8e60c1bf81479f098c"></a>

## len2

**local** · `s-cd4e4f8e60c1bf81479f098c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L536">Original source, line 536</a>

Enclosing declaration: [Ball::CheckForProximity\_NotificationRange](Ball.cpp.md#s-7af63376c6b1253b516cdc15)

```cpp
double len2 = (mNewPos-mFollowPtr->mNewPos).LengthSq();
```

```json
{
  "initializer": "(mNewPos-mFollowPtr->mNewPos).LengthSq()",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-56ad1ec979c9226ae7c40552"></a>

## hiLim

**local** · `s-56ad1ec979c9226ae7c40552`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L538">Original source, line 538</a>

Enclosing declaration: [Ball::CheckForProximity\_NotificationRange](Ball.cpp.md#s-7af63376c6b1253b516cdc15)

```cpp
double hiLim = (double)mFollowPtr->mRadius + mFollowRange + mNotificationRange + mRadius;
```

```json
{
  "initializer": "(double)mFollowPtr->mRadius + mFollowRange + mNotificationRange + mRadius",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-9a142f023f0a4f8fbc6c3d62"></a>

## loLim

**local** · `s-9a142f023f0a4f8fbc6c3d62`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L539">Original source, line 539</a>

Enclosing declaration: [Ball::CheckForProximity\_NotificationRange](Ball.cpp.md#s-7af63376c6b1253b516cdc15)

```cpp
double loLim = hiLim - 2.0*mNotificationRange;
```

```json
{
  "initializer": "hiLim - 2.0*mNotificationRange",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-f8a5c967b878c925909f3ebe"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-f8a5c967b878c925909f3ebe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L590">Original source, line 590</a>

Enclosing declaration: [Ball::CheckForProximity\_NotificationRange](Ball.cpp.md#s-7af63376c6b1253b516cdc15)

```cpp
CCP_LOG_CH( s_ch,"Ball %I64d entered range %f of desired position\n", mId, mNotificationRange)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Ball %I64d entered range %f of desired position\\n\"",
    "mId",
    "mNotificationRange"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-9a0dcb1f2eca532d363d95d6"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-9a0dcb1f2eca532d363d95d6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L592">Original source, line 592</a>

Enclosing declaration: [Ball::CheckForProximity\_NotificationRange](Ball.cpp.md#s-7af63376c6b1253b516cdc15)

```cpp
CCP_LOG_CH( s_ch,"Ball %I64d left range %f of desired position\n", mId, mNotificationRange)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Ball %I64d left range %f of desired position\\n\"",
    "mId",
    "mNotificationRange"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-fdf190a2bb3ae4f59196c843"></a>

## Ball::CheckForProximity\_TargetTracking

**method** · `s-fdf190a2bb3ae4f59196c843`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L595">Original source, line 595</a>

```cpp
void Ball::CheckForProximity_TargetTracking()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

<a id="s-660267d44bfc80c1049213b4"></a>

## sendNotification

**local** · `s-660267d44bfc80c1049213b4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L597">Original source, line 597</a>

Enclosing declaration: [Ball::CheckForProximity\_TargetTracking](Ball.cpp.md#s-fdf190a2bb3ae4f59196c843)

```cpp
bool sendNotification = false;
```

```json
{
  "initializer": "false",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-ce9f8690390ce37dd6c2f760"></a>

## distanceToTarget

**local** · `s-ce9f8690390ce37dd6c2f760`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L601">Original source, line 601</a>

Enclosing declaration: [Ball::CheckForProximity\_TargetTracking](Ball.cpp.md#s-fdf190a2bb3ae4f59196c843)

```cpp
double distanceToTarget = (mNewPos - mTrackingPtr->mNewPos).LengthSq();
```

```json
{
  "initializer": "(mNewPos - mTrackingPtr->mNewPos).LengthSq()",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-b9bbaf9863759b9a18131146"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-b9bbaf9863759b9a18131146`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L636">Original source, line 636</a>

Enclosing declaration: [Ball::CheckForProximity\_TargetTracking](Ball.cpp.md#s-fdf190a2bb3ae4f59196c843)

```cpp
CCP_LOG_CH( s_ch,"Ball %I64d entered tracking range %f of %I64d\n", mId, mTrackingRange, mTrackingPtr->mId)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Ball %I64d entered tracking range %f of %I64d\\n\"",
    "mId",
    "mTrackingRange",
    "mTrackingPtr->mId"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-309e01c50b9d76d21156c163"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-309e01c50b9d76d21156c163`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L638">Original source, line 638</a>

Enclosing declaration: [Ball::CheckForProximity\_TargetTracking](Ball.cpp.md#s-fdf190a2bb3ae4f59196c843)

```cpp
CCP_LOG_CH( s_ch,"Ball %I64d left tracking range %f of %I64d\n", mId, mTrackingRange, mTrackingPtr->mId)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Ball %I64d left tracking range %f of %I64d\\n\"",
    "mId",
    "mTrackingRange",
    "mTrackingPtr->mId"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-f2f16e4a7c0c5d0a18bfefc8"></a>

## Ball::CheckForProximity\_Sensor

**method** · `s-f2f16e4a7c0c5d0a18bfefc8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L642">Original source, line 642</a>

```cpp
void Ball::CheckForProximity_Sensor()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

<a id="s-cea36605e6cf18522bc72868"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-cea36605e6cf18522bc72868`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L654">Original source, line 654</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
CCP_LOGWARN_CH( s_ch,"[%d] Checking proximity with range %f", mPark->mCurrentTime, mSensor.range)
```

```json
{
  "arguments": [
    "s_ch",
    "\"[%d] Checking proximity with range %f\"",
    "mPark->mCurrentTime",
    "mSensor.range"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-810e363e1a74882e9136ecd3"></a>

## radius

**local** · `s-810e363e1a74882e9136ecd3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L657">Original source, line 657</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
float radius = mRadius;
```

```json
{
  "initializer": "mRadius",
  "role": "declaration",
  "type": "float"
}
```

```text
// Keep radius and velocity for restoring
```

<a id="s-451892cd58e7c758858e6f07"></a>

## vel

**local** · `s-451892cd58e7c758858e6f07`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L658">Original source, line 658</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
Vector3d vel = mNewVel;
```

```json
{
  "initializer": "mNewVel",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-f3ecb367f66d8b1ea01050da"></a>

## uni

**local** · `s-f3ecb367f66d8b1ea01050da`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L663">Original source, line 663</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
VectorOfBalls uni;
```

```json
{
  "role": "declaration",
  "type": "VectorOfBalls"
}
```

<a id="s-0dc29b05a2856a0ea3fcacb9"></a>

## uniStat

**local** · `s-0dc29b05a2856a0ea3fcacb9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L664">Original source, line 664</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
VectorOfStaticCollidables uniStat;
```

```json
{
  "role": "declaration",
  "type": "VectorOfStaticCollidables"
}
```

<a id="s-43c1b3f20db3b7395f9746f2"></a>

## nearby

**local** · `s-43c1b3f20db3b7395f9746f2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L676">Original source, line 676</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
SetOfIDs nearby;
```

```json
{
  "role": "declaration",
  "type": "SetOfIDs"
}
```

```text
//create the set of nearby ballIDs on demand
```

<a id="s-2583514a2d1a5e9a2af9a323"></a>

## i

**local** · `s-2583514a2d1a5e9a2af9a323`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L677">Original source, line 677</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
VectorOfBalls::iterator i = uni.begin();
```

```json
{
  "initializer": "uni.begin()",
  "role": "declaration",
  "type": "VectorOfBalls::iterator"
}
```

<a id="s-0f8263c1af85621dc516cdf5"></a>

## i

**local** · `s-0f8263c1af85621dc516cdf5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L680">Original source, line 680</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
MapOfLongLongs::iterator i = mSensor.balls.begin();
```

```json
{
  "initializer": "mSensor.balls.begin()",
  "role": "declaration",
  "type": "MapOfLongLongs::iterator"
}
```

<a id="s-2a5d85092f3f0600d1cb9868"></a>

## store

**local** · `s-2a5d85092f3f0600d1cb9868`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L681">Original source, line 681</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
MapOfLongLongs::iterator store = i++;
```

```json
{
  "initializer": "i++",
  "role": "declaration",
  "type": "MapOfLongLongs::iterator"
}
```

<a id="s-fc1f318afdf2345c19a0d333"></a>

## anID

**local** · `s-fc1f318afdf2345c19a0d333`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L682">Original source, line 682</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
ID anID = store->first;
```

```json
{
  "initializer": "store->first",
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-f39d1257b6392700ac7aa5c6"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-f39d1257b6392700ac7aa5c6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L694">Original source, line 694</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
CCP_LOG_CH( s_ch,"Ball:%I64d vanished from proximity of ball:%I64d",anID, mId)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Ball:%I64d vanished from proximity of ball:%I64d\"",
    "anID",
    "mId"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-dfb94105a0770c2b04805503"></a>

## jt

**local** · `s-dfb94105a0770c2b04805503`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L712">Original source, line 712</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
VectorOfBalls::iterator jt;
```

```json
{
  "role": "declaration",
  "type": "VectorOfBalls::iterator"
}
```

```text
// Ok, now cycle over all nearby balls...
```

<a id="s-7135c20d2a6bdd0f811ea9f6"></a>

## b

**local** · `s-7135c20d2a6bdd0f811ea9f6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L716">Original source, line 716</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
Ball *b = *jt;
```

```json
{
  "initializer": "*jt",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-edf1e82fd125c22f8a4e450b"></a>

## ballInSensor

**local** · `s-edf1e82fd125c22f8a4e450b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L726">Original source, line 726</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
bool ballInSensor = mSensor.balls.find(b->mId) != mSensor.balls.end();
```

```json
{
  "initializer": "mSensor.balls.find(b->mId) != mSensor.balls.end()",
  "role": "declaration",
  "type": "bool"
}
```

```text
// First find if we already have that ball in range
```

<a id="s-4da2f30b371c03d5191feff0"></a>

## range

**local** · `s-4da2f30b371c03d5191feff0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L729">Original source, line 729</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
double range = (mNewPos - b->mNewPos).LengthSq();
```

```json
{
  "initializer": "(mNewPos - b->mNewPos).LengthSq()",
  "role": "declaration",
  "type": "double"
}
```

```text
// Now check if it is now within range or not
```

<a id="s-a74a054db0f6f0fc80599552"></a>

## ckRange

**local** · `s-a74a054db0f6f0fc80599552`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L730">Original source, line 730</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
double ckRange = mSensor.range  + b->mRadius + mRadius;
```

```json
{
  "initializer": "mSensor.range  + b->mRadius + mRadius",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-795fe5d912a566ef25bd733a"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-795fe5d912a566ef25bd733a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L738">Original source, line 738</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
CCP_LOG_CH( s_ch,"Ball:%I64d left proximity of ball:%I64d",b->mId, mId)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Ball:%I64d left proximity of ball:%I64d\"",
    "b->mId",
    "mId"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-23594b56a1d8015a715c4268"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-23594b56a1d8015a715c4268`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L757">Original source, line 757</a>

Enclosing declaration: [Ball::CheckForProximity\_Sensor](Ball.cpp.md#s-f2f16e4a7c0c5d0a18bfefc8)

```cpp
CCP_LOG_CH( s_ch,"Ball:%I64d entered proximity of ball:%I64d", b->mId, mId)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Ball:%I64d entered proximity of ball:%I64d\"",
    "b->mId",
    "mId"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6e0139f245b755195ebf1dbf"></a>

## Modulo2pi

**function** · `s-6e0139f245b755195ebf1dbf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L777">Original source, line 777</a>

```cpp
void Modulo2pi(double& a,double& b)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "a",
      "spelling": "double& a",
      "type": "double&"
    },
    {
      "default": "",
      "name": "b",
      "spelling": "double& b",
      "type": "double&"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-c9c84da3b33ab07b146ce591"></a>

## a

**parameter** · `s-c9c84da3b33ab07b146ce591`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L777">Original source, line 777</a>

Enclosing declaration: [Modulo2pi](Ball.cpp.md#s-6e0139f245b755195ebf1dbf)

```cpp
double& a
```

```json
{
  "type": "double"
}
```

<a id="s-705ec0f9a7c1ad7e613df216"></a>

## b

**parameter** · `s-705ec0f9a7c1ad7e613df216`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L777">Original source, line 777</a>

Enclosing declaration: [Modulo2pi](Ball.cpp.md#s-6e0139f245b755195ebf1dbf)

```cpp
double& b
```

```json
{
  "type": "double"
}
```

<a id="s-1c6d278117bfb472d85c1a4c"></a>

## \_2PI\_

**macro\_use** · `s-1c6d278117bfb472d85c1a4c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L779">Original source, line 779</a>

Enclosing declaration: [Modulo2pi](Ball.cpp.md#s-6e0139f245b755195ebf1dbf)

```cpp
_2PI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-f49b7f37bb2a5be9c5443c50"></a>

## \_2PI\_

**macro\_use** · `s-f49b7f37bb2a5be9c5443c50`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L780">Original source, line 780</a>

Enclosing declaration: [Modulo2pi](Ball.cpp.md#s-6e0139f245b755195ebf1dbf)

```cpp
_2PI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-035ff45104bd2b46118fee94"></a>

## ABS

**macro\_use** · `s-035ff45104bd2b46118fee94`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L782">Original source, line 782</a>

Enclosing declaration: [Modulo2pi](Ball.cpp.md#s-6e0139f245b755195ebf1dbf)

```cpp
ABS(b-a)
```

```json
{
  "arguments": [
    "b-a"
  ],
  "resolution": "source_definition"
}
```

<a id="s-3818083270793b7cadd586bf"></a>

## ABS

**macro\_use** · `s-3818083270793b7cadd586bf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L782">Original source, line 782</a>

Enclosing declaration: [Modulo2pi](Ball.cpp.md#s-6e0139f245b755195ebf1dbf)

```cpp
ABS(b+_2PI_-a)
```

```json
{
  "arguments": [
    "b+_2PI_-a"
  ],
  "resolution": "source_definition"
}
```

<a id="s-60aadbb23711472a647baf98"></a>

## \_2PI\_

**macro\_use** · `s-60aadbb23711472a647baf98`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L782">Original source, line 782</a>

Enclosing declaration: [ABS](Ball.cpp.md#s-3818083270793b7cadd586bf)

```cpp
_2PI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-38a99c8c5f8011d7f2e12442"></a>

## ABS

**macro\_use** · `s-38a99c8c5f8011d7f2e12442`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L784">Original source, line 784</a>

Enclosing declaration: [Modulo2pi](Ball.cpp.md#s-6e0139f245b755195ebf1dbf)

```cpp
ABS(b-a)
```

```json
{
  "arguments": [
    "b-a"
  ],
  "resolution": "source_definition"
}
```

<a id="s-970486c75982a7dcb9ac9ba5"></a>

## ABS

**macro\_use** · `s-970486c75982a7dcb9ac9ba5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L784">Original source, line 784</a>

Enclosing declaration: [Modulo2pi](Ball.cpp.md#s-6e0139f245b755195ebf1dbf)

```cpp
ABS(b-_2PI_-a)
```

```json
{
  "arguments": [
    "b-_2PI_-a"
  ],
  "resolution": "source_definition"
}
```

<a id="s-35f8eefb4cc18172ce1302ca"></a>

## \_2PI\_

**macro\_use** · `s-35f8eefb4cc18172ce1302ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L784">Original source, line 784</a>

Enclosing declaration: [ABS](Ball.cpp.md#s-970486c75982a7dcb9ac9ba5)

```cpp
_2PI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-4ef34a61ef0e15b190eb1382"></a>

## \_2PI\_

**macro\_use** · `s-4ef34a61ef0e15b190eb1382`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L790">Original source, line 790</a>

Enclosing declaration: [Modulo2pi](Ball.cpp.md#s-6e0139f245b755195ebf1dbf)

```cpp
_2PI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-2adfc390bdecde681cb28e0b"></a>

## ABS

**macro\_use** · `s-2adfc390bdecde681cb28e0b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L796">Original source, line 796</a>

Enclosing declaration: [Modulo2pi](Ball.cpp.md#s-6e0139f245b755195ebf1dbf)

```cpp
ABS(b+_2PI_-a)
```

```json
{
  "arguments": [
    "b+_2PI_-a"
  ],
  "resolution": "source_definition"
}
```

<a id="s-3f1572072e245ec57c9db03a"></a>

## \_2PI\_

**macro\_use** · `s-3f1572072e245ec57c9db03a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L796">Original source, line 796</a>

Enclosing declaration: [ABS](Ball.cpp.md#s-2adfc390bdecde681cb28e0b)

```cpp
_2PI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-41b2fb41b083ac66c5ea71ed"></a>

## ABS

**macro\_use** · `s-41b2fb41b083ac66c5ea71ed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L796">Original source, line 796</a>

Enclosing declaration: [Modulo2pi](Ball.cpp.md#s-6e0139f245b755195ebf1dbf)

```cpp
ABS(b-_2PI_-a)
```

```json
{
  "arguments": [
    "b-_2PI_-a"
  ],
  "resolution": "source_definition"
}
```

<a id="s-089a44dfd1ed377adb248bf6"></a>

## \_2PI\_

**macro\_use** · `s-089a44dfd1ed377adb248bf6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L796">Original source, line 796</a>

Enclosing declaration: [ABS](Ball.cpp.md#s-41b2fb41b083ac66c5ea71ed)

```cpp
_2PI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-970d3ad3a350365318b9506a"></a>

## \_2PI\_

**macro\_use** · `s-970d3ad3a350365318b9506a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L798">Original source, line 798</a>

Enclosing declaration: [Modulo2pi](Ball.cpp.md#s-6e0139f245b755195ebf1dbf)

```cpp
_2PI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-424400d9e12b4f0c91fd2116"></a>

## \_2PI\_

**macro\_use** · `s-424400d9e12b4f0c91fd2116`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L803">Original source, line 803</a>

Enclosing declaration: [Modulo2pi](Ball.cpp.md#s-6e0139f245b755195ebf1dbf)

```cpp
_2PI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-ce87c7589b8ae543a6ccb78d"></a>

## Ball::DeleteFromBoxes

**method** · `s-ce87c7589b8ae543a6ccb78d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L812">Original source, line 812</a>

```cpp
void Ball::DeleteFromBoxes()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// DeleteBallFromBoxes removes the ball from all its boxes and clears the box list
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-6a036fb97e35bef36a08988b"></a>

## it

**local** · `s-6a036fb97e35bef36a08988b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L814">Original source, line 814</a>

Enclosing declaration: [Ball::DeleteFromBoxes](Ball.cpp.md#s-ce87c7589b8ae543a6ccb78d)

```cpp
SortedSetOfBoxes::iterator it;
```

```json
{
  "role": "declaration",
  "type": "SortedSetOfBoxes::iterator"
}
```

<a id="s-71be055db631d26cf6af1645"></a>

## box

**local** · `s-71be055db631d26cf6af1645`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L815">Original source, line 815</a>

Enclosing declaration: [Ball::DeleteFromBoxes](Ball.cpp.md#s-ce87c7589b8ae543a6ccb78d)

```cpp
Box* box;
```

```json
{
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-cd7e9739e150e856adab9824"></a>

## Ball::InsertInBox

**method** · `s-cd7e9739e150e856adab9824`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L828">Original source, line 828</a>

```cpp
void Ball::InsertInBox(Box* box)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "box",
      "spelling": "Box* box",
      "type": "Box*"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-eb66044213782decbc94c15f"></a>

## box

**parameter** · `s-eb66044213782decbc94c15f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L828">Original source, line 828</a>

Enclosing declaration: [Ball::InsertInBox](Ball.cpp.md#s-cd7e9739e150e856adab9824)

```cpp
Box* box
```

```json
{
  "type": "Box"
}
```

<a id="s-eef8fe8a9c8136b8fc460d0b"></a>

## Ball::GetInflatedRadius

**method** · `s-eef8fe8a9c8136b8fc460d0b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L838">Original source, line 838</a>

```cpp
double Ball::GetInflatedRadius(double dt)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "dt",
      "spelling": "double dt",
      "type": "double"
    }
  ],
  "role": "definition",
  "type": "double"
}
```

<a id="s-0910939c6363032a9919e557"></a>

## dt

**parameter** · `s-0910939c6363032a9919e557`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L838">Original source, line 838</a>

Enclosing declaration: [Ball::GetInflatedRadius](Ball.cpp.md#s-eef8fe8a9c8136b8fc460d0b)

```cpp
double dt
```

```json
{
  "type": "double"
}
```

<a id="s-37738bfd9db38031b12253b7"></a>

## m

**local** · `s-37738bfd9db38031b12253b7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L842">Original source, line 842</a>

Enclosing declaration: [Ball::GetInflatedRadius](Ball.cpp.md#s-eef8fe8a9c8136b8fc460d0b)

```cpp
const auto m = mMass * mAgility;
```

```json
{
  "initializer": "mMass * mAgility",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-62ebc29bbd89e9743193ac5c"></a>

## a

**local** · `s-62ebc29bbd89e9743193ac5c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L843">Original source, line 843</a>

Enclosing declaration: [Ball::GetInflatedRadius](Ball.cpp.md#s-eef8fe8a9c8136b8fc460d0b)

```cpp
const auto a = mPark->mFriction * mSpeedFraction * (double)mMaxVel / m;
```

```json
{
  "initializer": "mPark->mFriction * mSpeedFraction * (double)mMaxVel / m",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-07ed2ac57023bcc22c359876"></a>

## v

**local** · `s-07ed2ac57023bcc22c359876`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L844">Original source, line 844</a>

Enclosing declaration: [Ball::GetInflatedRadius](Ball.cpp.md#s-eef8fe8a9c8136b8fc460d0b)

```cpp
const auto v = mNewVel.Length();
```

```json
{
  "initializer": "mNewVel.Length()",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-47e8c4b3e1f84120d8b8d8a5"></a>

## k

**local** · `s-47e8c4b3e1f84120d8b8d8a5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L845">Original source, line 845</a>

Enclosing declaration: [Ball::GetInflatedRadius](Ball.cpp.md#s-eef8fe8a9c8136b8fc460d0b)

```cpp
const auto k = mPark->mFriction;
```

```json
{
  "initializer": "mPark->mFriction",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-4623f632da8ef4ae69c418da"></a>

## maxPossSpeed

**local** · `s-4623f632da8ef4ae69c418da`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L846">Original source, line 846</a>

Enclosing declaration: [Ball::GetInflatedRadius](Ball.cpp.md#s-eef8fe8a9c8136b8fc460d0b)

```cpp
const auto maxPossSpeed = (m * a - (m * a - v * k) * mTimeFactor) / k;
```

```json
{
  "initializer": "(m * a - (m * a - v * k) * mTimeFactor) / k",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-dcb8bc13936ec7185b0062d8"></a>

## Ball::GetBoundingRadius

**method** · `s-dcb8bc13936ec7185b0062d8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L855">Original source, line 855</a>

```cpp
float Ball::GetBoundingRadius()
```

```json
{
  "role": "definition",
  "type": "float"
}
```

<a id="s-b433f651d6e7d1c0269699b7"></a>

## Ball::SetBoxActive

**method** · `s-b433f651d6e7d1c0269699b7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L860">Original source, line 860</a>

```cpp
void Ball::SetBoxActive(int boxId, bool isActive)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "boxId",
      "spelling": "int boxId",
      "type": "int"
    },
    {
      "default": "",
      "name": "isActive",
      "spelling": "bool isActive",
      "type": "bool"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-037cb5675088af1be0a14f6e"></a>

## boxId

**parameter** · `s-037cb5675088af1be0a14f6e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L860">Original source, line 860</a>

Enclosing declaration: [Ball::SetBoxActive](Ball.cpp.md#s-b433f651d6e7d1c0269699b7)

```cpp
int boxId
```

```json
{
  "type": "int"
}
```

<a id="s-9baca82fcb41ebb58be4d503"></a>

## isActive

**parameter** · `s-9baca82fcb41ebb58be4d503`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L860">Original source, line 860</a>

Enclosing declaration: [Ball::SetBoxActive](Ball.cpp.md#s-b433f651d6e7d1c0269699b7)

```cpp
bool isActive
```

```json
{
  "type": "bool"
}
```

<a id="s-6037cebc2ca22f80c7459ef3"></a>

## ClientBall::CalculateYawPitchRoll

**method** · `s-6037cebc2ca22f80c7459ef3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L865">Original source, line 865</a>

```cpp
void ClientBall::CalculateYawPitchRoll(bool snap)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "snap",
      "spelling": "bool snap",
      "type": "bool"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-8be6b319950872a0d257a76f"></a>

## snap

**parameter** · `s-8be6b319950872a0d257a76f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L865">Original source, line 865</a>

Enclosing declaration: [ClientBall::CalculateYawPitchRoll](Ball.cpp.md#s-6037cebc2ca22f80c7459ef3)

```cpp
bool snap
```

```json
{
  "type": "bool"
}
```

<a id="s-79f463f38d528fc3dfcf41ba"></a>

## ClientBall::InforceContinuity

**method** · `s-79f463f38d528fc3dfcf41ba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L877">Original source, line 877</a>

```cpp
void ClientBall::InforceContinuity()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

<a id="s-ac291bc1184d370e6a0edaaf"></a>

## Ball::SetMode

**method** · `s-ac291bc1184d370e6a0edaaf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L905">Original source, line 905</a>

```cpp
void Ball::SetMode(DSTBALLMODE mode)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "mode",
      "spelling": "DSTBALLMODE mode",
      "type": "DSTBALLMODE"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-035734b0bed4c40895ef4207"></a>

## mode

**parameter** · `s-035734b0bed4c40895ef4207`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L905">Original source, line 905</a>

Enclosing declaration: [Ball::SetMode](Ball.cpp.md#s-ac291bc1184d370e6a0edaaf)

```cpp
DSTBALLMODE mode
```

```json
{
  "type": "DSTBALLMODE"
}
```

<a id="s-f6f4f56f3601a1e60121df43"></a>

## ClientBall::Update

**method** · `s-f6f4f56f3601a1e60121df43`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L951">Original source, line 951</a>

```cpp
Quaternion* ClientBall::Update(
    Quaternion* in,
    Be::Time time
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "in",
      "spelling": "Quaternion* in",
      "type": "Quaternion*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "Be::Time time",
      "type": "Be::Time"
    }
  ],
  "role": "definition",
  "type": "Quaternion"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// ITriQuaternionFunction
```

```text
// If Dynamical Orientation is enabled, return the rotation quaternion
```

```text
// based on the dynamical state of the ship.  Uses internally the rotation integrator
```

```text
// of the park to get a smooth interpolation between steps.
```

```text
//
```

```text
// When Dynamical Orientation is disabled, this function returns a quaternion
```

```text
// based on the current velocity direction of the ball.
```

```text
// The result quaternion is dampened such that discontinous changes are hidden.
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-26956716b16d3e56f0f7c8a5"></a>

## in

**parameter** · `s-26956716b16d3e56f0f7c8a5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L952">Original source, line 952</a>

Enclosing declaration: [ClientBall::Update](Ball.cpp.md#s-f6f4f56f3601a1e60121df43)

```cpp
Quaternion* in
```

```json
{
  "type": "Quaternion"
}
```

<a id="s-8ff000cbc13f0bdedf50689e"></a>

## time

**parameter** · `s-8ff000cbc13f0bdedf50689e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L953">Original source, line 953</a>

Enclosing declaration: [ClientBall::Update](Ball.cpp.md#s-f6f4f56f3601a1e60121df43)

```cpp
Be::Time time
```

```json
{
  "type": "Be::Time"
}
```

<a id="s-f9da859a55ce5120607681e4"></a>

## ClientBall::Update

**method** · `s-f9da859a55ce5120607681e4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L960">Original source, line 960</a>

```cpp
Quaternion* ClientBall::Update(
    Quaternion* in,
    double time
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "in",
      "spelling": "Quaternion* in",
      "type": "Quaternion*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "double time",
      "type": "double"
    }
  ],
  "role": "definition",
  "type": "Quaternion"
}
```

<a id="s-0ac79a136125c14e9e34cf79"></a>

## in

**parameter** · `s-0ac79a136125c14e9e34cf79`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L961">Original source, line 961</a>

Enclosing declaration: [ClientBall::Update](Ball.cpp.md#s-f9da859a55ce5120607681e4)

```cpp
Quaternion* in
```

```json
{
  "type": "Quaternion"
}
```

<a id="s-569d7dfa05451a3385d17538"></a>

## time

**parameter** · `s-569d7dfa05451a3385d17538`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L962">Original source, line 962</a>

Enclosing declaration: [ClientBall::Update](Ball.cpp.md#s-f9da859a55ce5120607681e4)

```cpp
double time
```

```json
{
  "type": "double"
}
```

<a id="s-5f7aa9ab5ec0b2631f0dc5d3"></a>

## ClientBall::GetValueAt

**method** · `s-5f7aa9ab5ec0b2631f0dc5d3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L971">Original source, line 971</a>

```cpp
Quaternion* ClientBall::GetValueAt(
    Quaternion* in,
    Be::Time time
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "in",
      "spelling": "Quaternion* in",
      "type": "Quaternion*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "Be::Time time",
      "type": "Be::Time"
    }
  ],
  "role": "definition",
  "type": "Quaternion"
}
```

<a id="s-6543ed8ee891e26d0bf624db"></a>

## in

**parameter** · `s-6543ed8ee891e26d0bf624db`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L972">Original source, line 972</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5f7aa9ab5ec0b2631f0dc5d3)

```cpp
Quaternion* in
```

```json
{
  "type": "Quaternion"
}
```

<a id="s-be2f9d6dc213e8fcf9e1e0ca"></a>

## time

**parameter** · `s-be2f9d6dc213e8fcf9e1e0ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L973">Original source, line 973</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5f7aa9ab5ec0b2631f0dc5d3)

```cpp
Be::Time time
```

```json
{
  "type": "Be::Time"
}
```

<a id="s-427b24f5c2ab8c31c5df0111"></a>

## shiftedTime

**local** · `s-427b24f5c2ab8c31c5df0111`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L986">Original source, line 986</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5f7aa9ab5ec0b2631f0dc5d3)

```cpp
Be::Time shiftedTime = GetShiftedTime(time);
```

```json
{
  "initializer": "GetShiftedTime(time)",
  "role": "declaration",
  "type": "Be::Time"
}
```

```text
// This is the time reference we use in interpolations
```

<a id="s-a9b09004d4442a98c73d0170"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-a9b09004d4442a98c73d0170`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L997">Original source, line 997</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5f7aa9ab5ec0b2631f0dc5d3)

```cpp
CCP_LOGWARN_CH( s_ch,"Time running backwards in Ball:%I64d",  mId)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Time running backwards in Ball:%I64d\"",
    "mId"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-6d02c6a2db89f8801763faf6"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-6d02c6a2db89f8801763faf6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1010">Original source, line 1010</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5f7aa9ab5ec0b2631f0dc5d3)

```cpp
CCP_LOGWARN_CH( s_ch,"Someone calling Ball:%I64d before an Evolve",  mId)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Someone calling Ball:%I64d before an Evolve\"",
    "mId"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-a65b8f0bf824a063579be0ec"></a>

## deltaTime

**local** · `s-a65b8f0bf824a063579be0ec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1022">Original source, line 1022</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5f7aa9ab5ec0b2631f0dc5d3)

```cpp
Be::Time deltaTime = shiftedTime-mRotUpdateTime;
```

```json
{
  "initializer": "shiftedTime-mRotUpdateTime",
  "role": "declaration",
  "type": "Be::Time"
}
```

<a id="s-73bd2b9e409458d9afff4ca4"></a>

## timeStepFraction

**local** · `s-73bd2b9e409458d9afff4ca4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1024">Original source, line 1024</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5f7aa9ab5ec0b2631f0dc5d3)

```cpp
double timeStepFraction = static_cast<double>( shiftedTime - mOldTime ) / static_cast<double>( mNewTime - mOldTime );
```

```json
{
  "initializer": "static_cast<double>( shiftedTime - mOldTime ) / static_cast<double>( mNewTime - mOldTime )",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-2d48d018d3dbe8097d50a837"></a>

## tau

**local** · `s-2d48d018d3dbe8097d50a837`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1037">Original source, line 1037</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5f7aa9ab5ec0b2631f0dc5d3)

```cpp
const float tau = ( float( mMass ) * mAgility * mRotAgility ) / float( mPark->mFriction );
```

```json
{
  "initializer": "( float( mMass ) * mAgility * mRotAgility ) / float( mPark->mFriction )",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "float"
}
```

<a id="s-c21a271f6d71aa4f08076dc1"></a>

## aYaw

**local** · `s-c21a271f6d71aa4f08076dc1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1046">Original source, line 1046</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5f7aa9ab5ec0b2631f0dc5d3)

```cpp
double aYaw   = mOldYaw   + timeStepFraction*mYawDelta;
```

```json
{
  "initializer": "mOldYaw   + timeStepFraction*mYawDelta",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-f30aa175b47b88954148d80c"></a>

## aPitch

**local** · `s-f30aa175b47b88954148d80c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1047">Original source, line 1047</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5f7aa9ab5ec0b2631f0dc5d3)

```cpp
double aPitch = mOldPitch + timeStepFraction*(mNewPitch - mOldPitch);
```

```json
{
  "initializer": "mOldPitch + timeStepFraction*(mNewPitch - mOldPitch)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-5396b4487c8605a52564bab2"></a>

## aRoll

**local** · `s-5396b4487c8605a52564bab2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1048">Original source, line 1048</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5f7aa9ab5ec0b2631f0dc5d3)

```cpp
double aRoll  = mOldRoll  + timeStepFraction*(mNewRoll  - mOldRoll);
```

```json
{
  "initializer": "mOldRoll  + timeStepFraction*(mNewRoll  - mOldRoll)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-e4a500da67762b28891f776e"></a>

## friction

**local** · `s-e4a500da67762b28891f776e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1050">Original source, line 1050</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5f7aa9ab5ec0b2631f0dc5d3)

```cpp
double friction;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-657cb827ea24cabe80e79ae2"></a>

## dT

**local** · `s-657cb827ea24cabe80e79ae2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1061">Original source, line 1061</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5f7aa9ab5ec0b2631f0dc5d3)

```cpp
double dT = TimeAsDouble(deltaTime);
```

```json
{
  "initializer": "TimeAsDouble(deltaTime)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-e710894f1311040858f6e884"></a>

## tmp

**local** · `s-e710894f1311040858f6e884`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1069">Original source, line 1069</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5f7aa9ab5ec0b2631f0dc5d3)

```cpp
double tmp = 1.0/(1.0 + friction*dT);
```

```json
{
  "initializer": "1.0/(1.0 + friction*dT)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-597924b886e8bd5e0c9017f2"></a>

## ClientBall::GetValueAt

**method** · `s-597924b886e8bd5e0c9017f2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1094">Original source, line 1094</a>

```cpp
Quaternion* ClientBall::GetValueAt(
    Quaternion* in,
    double time
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "in",
      "spelling": "Quaternion* in",
      "type": "Quaternion*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "double time",
      "type": "double"
    }
  ],
  "role": "definition",
  "type": "Quaternion"
}
```

<a id="s-703772c26c95b02090fc3ac1"></a>

## in

**parameter** · `s-703772c26c95b02090fc3ac1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1095">Original source, line 1095</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-597924b886e8bd5e0c9017f2)

```cpp
Quaternion* in
```

```json
{
  "type": "Quaternion"
}
```

<a id="s-4c7513a9dc127e519f7307bb"></a>

## time

**parameter** · `s-4c7513a9dc127e519f7307bb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1096">Original source, line 1096</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-597924b886e8bd5e0c9017f2)

```cpp
double time
```

```json
{
  "type": "double"
}
```

<a id="s-62fb948c5a8a16f83f80a7f3"></a>

## ClientBall::GetValueDotAt

**method** · `s-62fb948c5a8a16f83f80a7f3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1102">Original source, line 1102</a>

```cpp
Quaternion* ClientBall::GetValueDotAt(
    Quaternion* in,
    Be::Time time
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "in",
      "spelling": "Quaternion* in",
      "type": "Quaternion*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "Be::Time time",
      "type": "Be::Time"
    }
  ],
  "role": "definition",
  "type": "Quaternion"
}
```

<a id="s-604dd27432c2552fbcff2a01"></a>

## in

**parameter** · `s-604dd27432c2552fbcff2a01`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1103">Original source, line 1103</a>

Enclosing declaration: [ClientBall::GetValueDotAt](Ball.cpp.md#s-62fb948c5a8a16f83f80a7f3)

```cpp
Quaternion* in
```

```json
{
  "type": "Quaternion"
}
```

<a id="s-023869cfd76f5cb1d17057ae"></a>

## time

**parameter** · `s-023869cfd76f5cb1d17057ae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1104">Original source, line 1104</a>

Enclosing declaration: [ClientBall::GetValueDotAt](Ball.cpp.md#s-62fb948c5a8a16f83f80a7f3)

```cpp
Be::Time time
```

```json
{
  "type": "Be::Time"
}
```

<a id="s-719e419e810f0e15ffb9c45a"></a>

## ClientBall::GetValueDotAt

**method** · `s-719e419e810f0e15ffb9c45a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1110">Original source, line 1110</a>

```cpp
Quaternion* ClientBall::GetValueDotAt(
    Quaternion* in,
    double time
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "in",
      "spelling": "Quaternion* in",
      "type": "Quaternion*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "double time",
      "type": "double"
    }
  ],
  "role": "definition",
  "type": "Quaternion"
}
```

<a id="s-92ad658d58a9517e7a280731"></a>

## in

**parameter** · `s-92ad658d58a9517e7a280731`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1111">Original source, line 1111</a>

Enclosing declaration: [ClientBall::GetValueDotAt](Ball.cpp.md#s-719e419e810f0e15ffb9c45a)

```cpp
Quaternion* in
```

```json
{
  "type": "Quaternion"
}
```

<a id="s-3aa6d09a7290b5cef79f27e9"></a>

## time

**parameter** · `s-3aa6d09a7290b5cef79f27e9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1112">Original source, line 1112</a>

Enclosing declaration: [ClientBall::GetValueDotAt](Ball.cpp.md#s-719e419e810f0e15ffb9c45a)

```cpp
double time
```

```json
{
  "type": "double"
}
```

<a id="s-fcc748a50649caa6d0e145cc"></a>

## ClientBall::CalculateRelativeVelocities

**method** · `s-fcc748a50649caa6d0e145cc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1118">Original source, line 1118</a>

```cpp
void ClientBall::CalculateRelativeVelocities( ClientBall* target, bool calcRelative, bool calcRadial, bool calcTransversal, bool calcAngular, Vector3d& relVel, double& radVel, double& shortDist, double& transVel, double& angVel )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "target",
      "spelling": "ClientBall* target",
      "type": "ClientBall*"
    },
    {
      "default": "",
      "name": "calcRelative",
      "spelling": "bool calcRelative",
      "type": "bool"
    },
    {
      "default": "",
      "name": "calcRadial",
      "spelling": "bool calcRadial",
      "type": "bool"
    },
    {
      "default": "",
      "name": "calcTransversal",
      "spelling": "bool calcTransversal",
      "type": "bool"
    },
    {
      "default": "",
      "name": "calcAngular",
      "spelling": "bool calcAngular",
      "type": "bool"
    },
    {
      "default": "",
      "name": "relVel",
      "spelling": "Vector3d& relVel",
      "type": "Vector3d&"
    },
    {
      "default": "",
      "name": "radVel",
      "spelling": "double& radVel",
      "type": "double&"
    },
    {
      "default": "",
      "name": "shortDist",
      "spelling": "double& shortDist",
      "type": "double&"
    },
    {
      "default": "",
      "name": "transVel",
      "spelling": "double& transVel",
      "type": "double&"
    },
    {
      "default": "",
      "name": "angVel",
      "spelling": "double& angVel",
      "type": "double&"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-aaea48f2adecbcb2202c53d6"></a>

## target

**parameter** · `s-aaea48f2adecbcb2202c53d6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1118">Original source, line 1118</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
ClientBall* target
```

```json
{
  "type": "ClientBall"
}
```

<a id="s-f66a8791d872fc8bc3bcb55a"></a>

## calcRelative

**parameter** · `s-f66a8791d872fc8bc3bcb55a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1118">Original source, line 1118</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
bool calcRelative
```

```json
{
  "type": "bool"
}
```

<a id="s-0cefc03bc2d957ebb524c8c6"></a>

## calcRadial

**parameter** · `s-0cefc03bc2d957ebb524c8c6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1118">Original source, line 1118</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
bool calcRadial
```

```json
{
  "type": "bool"
}
```

<a id="s-8cc983b62f796d8847711cfe"></a>

## calcTransversal

**parameter** · `s-8cc983b62f796d8847711cfe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1118">Original source, line 1118</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
bool calcTransversal
```

```json
{
  "type": "bool"
}
```

<a id="s-26663e64b520ffa92519df00"></a>

## calcAngular

**parameter** · `s-26663e64b520ffa92519df00`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1118">Original source, line 1118</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
bool calcAngular
```

```json
{
  "type": "bool"
}
```

<a id="s-55c0f16687fc9568ea776efc"></a>

## relVel

**parameter** · `s-55c0f16687fc9568ea776efc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1118">Original source, line 1118</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
Vector3d& relVel
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-02732c49449be690e3c5a67f"></a>

## radVel

**parameter** · `s-02732c49449be690e3c5a67f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1118">Original source, line 1118</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
double& radVel
```

```json
{
  "type": "double"
}
```

<a id="s-b78957b7f0fb1c8c764b8756"></a>

## shortDist

**parameter** · `s-b78957b7f0fb1c8c764b8756`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1118">Original source, line 1118</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
double& shortDist
```

```json
{
  "type": "double"
}
```

<a id="s-db51e7ca2cae83bff9a60752"></a>

## transVel

**parameter** · `s-db51e7ca2cae83bff9a60752`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1118">Original source, line 1118</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
double& transVel
```

```json
{
  "type": "double"
}
```

<a id="s-4891ad8f467e80c2a2805c54"></a>

## angVel

**parameter** · `s-4891ad8f467e80c2a2805c54`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1118">Original source, line 1118</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
double& angVel
```

```json
{
  "type": "double"
}
```

<a id="s-8b4c5e7d0ff12f49866fc969"></a>

## currentTime

**local** · `s-8b4c5e7d0ff12f49866fc969`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1137">Original source, line 1137</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
const auto currentTime = std::max( { mOldTime, mPosUpdateTime, mRotUpdateTime, target->mPosUpdateTime } ) + 2 * mPark->mTickInterval * 10000;
```

```json
{
  "initializer": "std::max( { mOldTime, mPosUpdateTime, mRotUpdateTime, target->mPosUpdateTime } ) + 2 * mPark->mTickInterval * 10000",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

```text
// Update the interpolation, using the largest of the src and target interpolation values, accounting for the shifted time functionality
```

<a id="s-e2a78429245cd442c1385ccb"></a>

## srcVel

**local** · `s-e2a78429245cd442c1385ccb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1140">Original source, line 1140</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
Vector3 srcVel, targetVel;
```

```json
{
  "role": "declaration",
  "type": "Vector3"
}
```

```text
// The relative velocity
```

<a id="s-3283a26216916f08c520ea9f"></a>

## targetVel

**local** · `s-3283a26216916f08c520ea9f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1140">Original source, line 1140</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
Vector3 srcVel, targetVel;
```

```json
{
  "role": "declaration",
  "type": "Vector3"
}
```

```text
// The relative velocity
```

<a id="s-c7a350e232952c7b171617b6"></a>

## radial

**local** · `s-c7a350e232952c7b171617b6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1150">Original source, line 1150</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
Vector3d radial = target->mLastPos - mLastPos;
```

```json
{
  "initializer": "target->mLastPos - mLastPos",
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// Find the short dist
```

```text
// The velocity call above updated the position
```

<a id="s-8938737b47e6d53fea1d32c8"></a>

## dist

**local** · `s-8938737b47e6d53fea1d32c8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1152">Original source, line 1152</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
const double dist = radial.Length();
```

```json
{
  "initializer": "radial.Length()",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-384a94c7144091f740bb8965"></a>

## transVelVec

**local** · `s-384a94c7144091f740bb8965`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1167">Original source, line 1167</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
Vector3d transVelVec = ( relVel - radVel * radial );
```

```json
{
  "initializer": "( relVel - radVel * radial )",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-e4f81153f61b6a46e6f894d8"></a>

## tmp

**local** · `s-e4f81153f61b6a46e6f894d8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1176">Original source, line 1176</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
Quaternion tmp;
```

```json
{
  "role": "declaration",
  "type": "Quaternion"
}
```

```text
// Need to update the rotation to make sure everything is consistent
```

<a id="s-b8d2b41d84c595c60ce4e0d4"></a>

## omega

**local** · `s-b8d2b41d84c595c60ce4e0d4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1178">Original source, line 1178</a>

Enclosing declaration: [ClientBall::CalculateRelativeVelocities](Ball.cpp.md#s-fcc748a50649caa6d0e145cc)

```cpp
Vector3d omega = mLastAngVel;
```

```json
{
  "initializer": "mLastAngVel",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-b6d2648d026e8461281e2ad0"></a>

## ClientBall::GetDelta

**method** · `s-b6d2648d026e8461281e2ad0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1194">Original source, line 1194</a>

```cpp
void ClientBall::GetDelta(Vector3 *in, Be::Time time)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "in",
      "spelling": "Vector3 *in",
      "type": "Vector3 *"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "Be::Time time",
      "type": "Be::Time"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-c2eef434787c4f077ba53d1a"></a>

## in

**parameter** · `s-c2eef434787c4f077ba53d1a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1194">Original source, line 1194</a>

Enclosing declaration: [ClientBall::GetDelta](Ball.cpp.md#s-b6d2648d026e8461281e2ad0)

```cpp
Vector3 *in
```

```json
{
  "type": "Vector3"
}
```

<a id="s-4e9af558584d684145ade694"></a>

## time

**parameter** · `s-4e9af558584d684145ade694`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1194">Original source, line 1194</a>

Enclosing declaration: [ClientBall::GetDelta](Ball.cpp.md#s-b6d2648d026e8461281e2ad0)

```cpp
Be::Time time
```

```json
{
  "type": "Be::Time"
}
```

<a id="s-dee6830f8ef9f78a29d86926"></a>

## ClientBall::InterpolatedPosition

**method** · `s-dee6830f8ef9f78a29d86926`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1208">Original source, line 1208</a>

```cpp
Vector3d* ClientBall::InterpolatedPosition(Vector3d* out, Be::Time time)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "out",
      "spelling": "Vector3d* out",
      "type": "Vector3d*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "Be::Time time",
      "type": "Be::Time"
    }
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// InterpolatedPosition returns the absolute interpolated position
```

```text
// It assumes that Evolve has been called at least once to define
```

```text
// interpolation points
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-103fc15dc954022a40c85c87"></a>

## out

**parameter** · `s-103fc15dc954022a40c85c87`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1208">Original source, line 1208</a>

Enclosing declaration: [ClientBall::InterpolatedPosition](Ball.cpp.md#s-dee6830f8ef9f78a29d86926)

```cpp
Vector3d* out
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-d8850c3f204b836fa4add1fd"></a>

## time

**parameter** · `s-d8850c3f204b836fa4add1fd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1208">Original source, line 1208</a>

Enclosing declaration: [ClientBall::InterpolatedPosition](Ball.cpp.md#s-dee6830f8ef9f78a29d86926)

```cpp
Be::Time time
```

```json
{
  "type": "Be::Time"
}
```

<a id="s-8cd90fc4981fbcefb7492dfb"></a>

## shiftedTime

**local** · `s-8cd90fc4981fbcefb7492dfb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1221">Original source, line 1221</a>

Enclosing declaration: [ClientBall::InterpolatedPosition](Ball.cpp.md#s-dee6830f8ef9f78a29d86926)

```cpp
Be::Time shiftedTime  = GetShiftedTime(time);
```

```json
{
  "initializer": "GetShiftedTime(time)",
  "role": "declaration",
  "type": "Be::Time"
}
```

```text
// Shift time down one tick
```

<a id="s-af5ffd8c2c3c5eb84d2ff91f"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-af5ffd8c2c3c5eb84d2ff91f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1247">Original source, line 1247</a>

Enclosing declaration: [ClientBall::InterpolatedPosition](Ball.cpp.md#s-dee6830f8ef9f78a29d86926)

```cpp
CCP_LOG_CH( s_ch,"Time span zero in Ball:%I64d interpolation",  mId)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Time span zero in Ball:%I64d interpolation\"",
    "mId"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-681880416b9cf4af57458850"></a>

## shouldUpdateDist

**local** · `s-681880416b9cf4af57458850`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1257">Original source, line 1257</a>

Enclosing declaration: [ClientBall::InterpolatedPosition](Ball.cpp.md#s-dee6830f8ef9f78a29d86926)

```cpp
bool shouldUpdateDist = false;
```

```json
{
  "initializer": "false",
  "role": "declaration",
  "type": "bool"
}
```

<a id="s-9576128a592c7cc9961d1106"></a>

## timeStepFraction

**local** · `s-9576128a592c7cc9961d1106`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1262">Original source, line 1262</a>

Enclosing declaration: [ClientBall::InterpolatedPosition](Ball.cpp.md#s-dee6830f8ef9f78a29d86926)

```cpp
double timeStepFraction = TimeAsDouble(shiftedTime-mOldTime);
```

```json
{
  "initializer": "TimeAsDouble(shiftedTime-mOldTime)",
  "role": "declaration",
  "type": "double"
}
```

```text
// timeStepFraction tells us how far we are in the interpolation segment. Should usually be between 0 and 1.
```

<a id="s-83177d8c9f64740d6cc547f7"></a>

## deltaTime

**local** · `s-83177d8c9f64740d6cc547f7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1267">Original source, line 1267</a>

Enclosing declaration: [ClientBall::InterpolatedPosition](Ball.cpp.md#s-dee6830f8ef9f78a29d86926)

```cpp
Be::Time deltaTime = shiftedTime-mPosUpdateTime;
```

```json
{
  "initializer": "shiftedTime-mPosUpdateTime",
  "role": "declaration",
  "type": "Be::Time"
}
```

<a id="s-3f136b9a6a22b6fb010a84ef"></a>

## dt

**local** · `s-3f136b9a6a22b6fb010a84ef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1268">Original source, line 1268</a>

Enclosing declaration: [ClientBall::InterpolatedPosition](Ball.cpp.md#s-dee6830f8ef9f78a29d86926)

```cpp
double dt = TimeAsDouble(deltaTime);
```

```json
{
  "initializer": "TimeAsDouble(deltaTime)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-25678de1ee06d840e4d3b79d"></a>

## t

**local** · `s-25678de1ee06d840e4d3b79d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1278">Original source, line 1278</a>

Enclosing declaration: [ClientBall::InterpolatedPosition](Ball.cpp.md#s-dee6830f8ef9f78a29d86926)

```cpp
double t = ((mPark->mCurrentTime - mEffectStamp) - 1 + timeStepFraction)*mPark->dt;
```

```json
{
  "initializer": "((mPark->mCurrentTime - mEffectStamp) - 1 + timeStepFraction)*mPark->dt",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-f8557a3c7314083375133299"></a>

## reference

**local** · `s-f8557a3c7314083375133299`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1302">Original source, line 1302</a>

Enclosing declaration: [ClientBall::InterpolatedPosition](Ball.cpp.md#s-dee6830f8ef9f78a29d86926)

```cpp
Vector3d reference(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-a8f36a25660d5dc80ceef9b4"></a>

## ClientBall::GetShiftedTime

**method** · `s-a8f36a25660d5dc80ceef9b4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1318">Original source, line 1318</a>

```cpp
Be::Time ClientBall::GetShiftedTime(Be::Time time)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "time",
      "spelling": "Be::Time time",
      "type": "Be::Time"
    }
  ],
  "role": "definition",
  "type": "Be::Time"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// This will standardize the getting of the Shifted time to be called when we set the
```

```text
// the mPosUpdateTime.
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-2bef429b92300ea7adf1eab3"></a>

## time

**parameter** · `s-2bef429b92300ea7adf1eab3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1318">Original source, line 1318</a>

Enclosing declaration: [ClientBall::GetShiftedTime](Ball.cpp.md#s-a8f36a25660d5dc80ceef9b4)

```cpp
Be::Time time
```

```json
{
  "type": "Be::Time"
}
```

<a id="s-ebc1309d2bf49563112e1e00"></a>

## ClientBall::Update

**method** · `s-ebc1309d2bf49563112e1e00`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1330">Original source, line 1330</a>

```cpp
Vector3* ClientBall::Update(
    Vector3* in,
    Be::Time time
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "in",
      "spelling": "Vector3* in",
      "type": "Vector3*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "Be::Time time",
      "type": "Be::Time"
    }
  ],
  "role": "definition",
  "type": "Vector3"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// ITriVectorFunction
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-c8a6e54b0cd5d9b9f2e2e693"></a>

## in

**parameter** · `s-c8a6e54b0cd5d9b9f2e2e693`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1331">Original source, line 1331</a>

Enclosing declaration: [ClientBall::Update](Ball.cpp.md#s-ebc1309d2bf49563112e1e00)

```cpp
Vector3* in
```

```json
{
  "type": "Vector3"
}
```

<a id="s-589ce8113c46fd461e7952a4"></a>

## time

**parameter** · `s-589ce8113c46fd461e7952a4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1332">Original source, line 1332</a>

Enclosing declaration: [ClientBall::Update](Ball.cpp.md#s-ebc1309d2bf49563112e1e00)

```cpp
Be::Time time
```

```json
{
  "type": "Be::Time"
}
```

<a id="s-f558060c6e3c907a49cb9293"></a>

## ClientBall::Update

**method** · `s-f558060c6e3c907a49cb9293`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1339">Original source, line 1339</a>

```cpp
Vector3* ClientBall::Update(
    Vector3* in,
    double time
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "in",
      "spelling": "Vector3* in",
      "type": "Vector3*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "double time",
      "type": "double"
    }
  ],
  "role": "definition",
  "type": "Vector3"
}
```

<a id="s-18aa6537457284d940d3f3eb"></a>

## in

**parameter** · `s-18aa6537457284d940d3f3eb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1340">Original source, line 1340</a>

Enclosing declaration: [ClientBall::Update](Ball.cpp.md#s-f558060c6e3c907a49cb9293)

```cpp
Vector3* in
```

```json
{
  "type": "Vector3"
}
```

<a id="s-2bdc3c50cece140dcf9dd294"></a>

## time

**parameter** · `s-2bdc3c50cece140dcf9dd294`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1341">Original source, line 1341</a>

Enclosing declaration: [ClientBall::Update](Ball.cpp.md#s-f558060c6e3c907a49cb9293)

```cpp
double time
```

```json
{
  "type": "double"
}
```

<a id="s-dc4203626d7321b31389d07d"></a>

## ClientBall::GetValueAt

**method** · `s-dc4203626d7321b31389d07d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1350">Original source, line 1350</a>

```cpp
Vector3* ClientBall::GetValueAt(
    Vector3* in,
    Be::Time time
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "in",
      "spelling": "Vector3* in",
      "type": "Vector3*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "Be::Time time",
      "type": "Be::Time"
    }
  ],
  "role": "definition",
  "type": "Vector3"
}
```

<a id="s-ec37606993322d62bec08048"></a>

## in

**parameter** · `s-ec37606993322d62bec08048`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1351">Original source, line 1351</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-dc4203626d7321b31389d07d)

```cpp
Vector3* in
```

```json
{
  "type": "Vector3"
}
```

<a id="s-a47dd69e8de09928643ff861"></a>

## time

**parameter** · `s-a47dd69e8de09928643ff861`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1352">Original source, line 1352</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-dc4203626d7321b31389d07d)

```cpp
Be::Time time
```

```json
{
  "type": "Be::Time"
}
```

<a id="s-7cfe744152c2520825c1d706"></a>

## theEgo

**local** · `s-7cfe744152c2520825c1d706`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1365">Original source, line 1365</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-dc4203626d7321b31389d07d)

```cpp
Ball *theEgo = mPark->GetEgo();
```

```json
{
  "initializer": "mPark->GetEgo()",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-1555138417baae91f6340db6"></a>

## CCP\_LOGERR\_CH

**macro\_use** · `s-1555138417baae91f6340db6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1377">Original source, line 1377</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-dc4203626d7321b31389d07d)

```cpp
CCP_LOGERR_CH( s_ch,"Ball: No valid ego, GetValueAt(Vector3)")
```

```json
{
  "arguments": [
    "s_ch",
    "\"Ball: No valid ego, GetValueAt(Vector3)\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-97a78e5fbe6576a401047bdb"></a>

## reference

**local** · `s-97a78e5fbe6576a401047bdb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1381">Original source, line 1381</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-dc4203626d7321b31389d07d)

```cpp
Vector3d reference(0.0, 0.0, 0.0);
```

```json
{
  "initializer": "(0.0, 0.0, 0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-42551a383f58d8fdc22ee37c"></a>

## ip

**local** · `s-42551a383f58d8fdc22ee37c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1412">Original source, line 1412</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-dc4203626d7321b31389d07d)

```cpp
Vector3d ip(0.0,0.0,0.0);
```

```json
{
  "initializer": "(0.0,0.0,0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-5177ecde0ed6c98f62279a12"></a>

## ClientBall::GetValueAt

**method** · `s-5177ecde0ed6c98f62279a12`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1429">Original source, line 1429</a>

```cpp
Vector3* ClientBall::GetValueAt(
    Vector3* in,
    double time
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "in",
      "spelling": "Vector3* in",
      "type": "Vector3*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "double time",
      "type": "double"
    }
  ],
  "role": "definition",
  "type": "Vector3"
}
```

<a id="s-06faedca0ed0924b5a59a4d5"></a>

## in

**parameter** · `s-06faedca0ed0924b5a59a4d5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1430">Original source, line 1430</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5177ecde0ed6c98f62279a12)

```cpp
Vector3* in
```

```json
{
  "type": "Vector3"
}
```

<a id="s-aa830935b3dd27eeea06b611"></a>

## time

**parameter** · `s-aa830935b3dd27eeea06b611`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1431">Original source, line 1431</a>

Enclosing declaration: [ClientBall::GetValueAt](Ball.cpp.md#s-5177ecde0ed6c98f62279a12)

```cpp
double time
```

```json
{
  "type": "double"
}
```

<a id="s-676c40642530bbf35253aac2"></a>

## ClientBall::GetValueDotAt

**method** · `s-676c40642530bbf35253aac2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1438">Original source, line 1438</a>

```cpp
Vector3* ClientBall::GetValueDotAt(
    Vector3* in,
    Be::Time time
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "in",
      "spelling": "Vector3* in",
      "type": "Vector3*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "Be::Time time",
      "type": "Be::Time"
    }
  ],
  "role": "definition",
  "type": "Vector3"
}
```

<a id="s-729ec9a76f104339a6cadc1e"></a>

## in

**parameter** · `s-729ec9a76f104339a6cadc1e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1439">Original source, line 1439</a>

Enclosing declaration: [ClientBall::GetValueDotAt](Ball.cpp.md#s-676c40642530bbf35253aac2)

```cpp
Vector3* in
```

```json
{
  "type": "Vector3"
}
```

<a id="s-2a7a5ad0501e9f58d3355862"></a>

## time

**parameter** · `s-2a7a5ad0501e9f58d3355862`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1440">Original source, line 1440</a>

Enclosing declaration: [ClientBall::GetValueDotAt](Ball.cpp.md#s-676c40642530bbf35253aac2)

```cpp
Be::Time time
```

```json
{
  "type": "Be::Time"
}
```

<a id="s-48b283bf41b702dc8a03025b"></a>

## yada

**local** · `s-48b283bf41b702dc8a03025b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1452">Original source, line 1452</a>

Enclosing declaration: [ClientBall::GetValueDotAt](Ball.cpp.md#s-676c40642530bbf35253aac2)

```cpp
Vector3d yada(0.0,0.0,0.0);
```

```json
{
  "initializer": "(0.0,0.0,0.0)",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-1ede2544c16b907ca855ebf0"></a>

## ClientBall::GetValueDotAt

**method** · `s-1ede2544c16b907ca855ebf0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1460">Original source, line 1460</a>

```cpp
Vector3* ClientBall::GetValueDotAt(
    Vector3* in,
    double time
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "in",
      "spelling": "Vector3* in",
      "type": "Vector3*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "double time",
      "type": "double"
    }
  ],
  "role": "definition",
  "type": "Vector3"
}
```

<a id="s-8c7dbebf7197483a2438495d"></a>

## in

**parameter** · `s-8c7dbebf7197483a2438495d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1461">Original source, line 1461</a>

Enclosing declaration: [ClientBall::GetValueDotAt](Ball.cpp.md#s-1ede2544c16b907ca855ebf0)

```cpp
Vector3* in
```

```json
{
  "type": "Vector3"
}
```

<a id="s-459b68c4916d0b599349a0d8"></a>

## time

**parameter** · `s-459b68c4916d0b599349a0d8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1462">Original source, line 1462</a>

Enclosing declaration: [ClientBall::GetValueDotAt](Ball.cpp.md#s-1ede2544c16b907ca855ebf0)

```cpp
double time
```

```json
{
  "type": "double"
}
```

<a id="s-37152c7cafe0269e70934fc4"></a>

## ClientBall::GetValueDoubleDotAt

**method** · `s-37152c7cafe0269e70934fc4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1469">Original source, line 1469</a>

```cpp
Vector3* ClientBall::GetValueDoubleDotAt(
    Vector3* in,
    Be::Time time
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "in",
      "spelling": "Vector3* in",
      "type": "Vector3*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "Be::Time time",
      "type": "Be::Time"
    }
  ],
  "role": "definition",
  "type": "Vector3"
}
```

<a id="s-eee989dddbfff71341c64a7f"></a>

## in

**parameter** · `s-eee989dddbfff71341c64a7f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1470">Original source, line 1470</a>

Enclosing declaration: [ClientBall::GetValueDoubleDotAt](Ball.cpp.md#s-37152c7cafe0269e70934fc4)

```cpp
Vector3* in
```

```json
{
  "type": "Vector3"
}
```

<a id="s-cdc2c6bda084df9a44426232"></a>

## time

**parameter** · `s-cdc2c6bda084df9a44426232`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1471">Original source, line 1471</a>

Enclosing declaration: [ClientBall::GetValueDoubleDotAt](Ball.cpp.md#s-37152c7cafe0269e70934fc4)

```cpp
Be::Time time
```

```json
{
  "type": "Be::Time"
}
```

<a id="s-20739ce8d161340f0b96c843"></a>

## ClientBall::GetValueDoubleDotAt

**method** · `s-20739ce8d161340f0b96c843`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1490">Original source, line 1490</a>

```cpp
Vector3* ClientBall::GetValueDoubleDotAt(
    Vector3* in,
    double time
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "in",
      "spelling": "Vector3* in",
      "type": "Vector3*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "double time",
      "type": "double"
    }
  ],
  "role": "definition",
  "type": "Vector3"
}
```

<a id="s-b4733ef458a424f3e565d136"></a>

## in

**parameter** · `s-b4733ef458a424f3e565d136`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1491">Original source, line 1491</a>

Enclosing declaration: [ClientBall::GetValueDoubleDotAt](Ball.cpp.md#s-20739ce8d161340f0b96c843)

```cpp
Vector3* in
```

```json
{
  "type": "Vector3"
}
```

<a id="s-d67250a796b55dc4fb9f2e2e"></a>

## time

**parameter** · `s-d67250a796b55dc4fb9f2e2e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1492">Original source, line 1492</a>

Enclosing declaration: [ClientBall::GetValueDoubleDotAt](Ball.cpp.md#s-20739ce8d161340f0b96c843)

```cpp
double time
```

```json
{
  "type": "double"
}
```

<a id="s-b062079c9192b857c9849cd3"></a>

## Ball::OnModified

**method** · `s-b062079c9192b857c9849cd3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1507">Original source, line 1507</a>

```cpp
bool Ball::OnModified(
    Be::Var* value
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "value",
      "spelling": "Be::Var* value",
      "type": "Be::Var*"
    }
  ],
  "role": "definition",
  "type": "bool"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// INotify::OnModified
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-e9867b7a65be86674ff05d6d"></a>

## value

**parameter** · `s-e9867b7a65be86674ff05d6d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1508">Original source, line 1508</a>

Enclosing declaration: [Ball::OnModified](Ball.cpp.md#s-b062079c9192b857c9849cd3)

```cpp
Be::Var* value
```

```json
{
  "type": "Be::Var"
}
```

<a id="s-66cc3c51d358ea10614b0346"></a>

## Ball::AddMiniBalls

**method** · `s-66cc3c51d358ea10614b0346`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1634">Original source, line 1634</a>

```cpp
void Ball::AddMiniBalls()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

<a id="s-33fabcc934eba4667952c032"></a>

## miniballSize

**local** · `s-33fabcc934eba4667952c032`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1641">Original source, line 1641</a>

Enclosing declaration: [Ball::AddMiniBalls](Ball.cpp.md#s-66cc3c51d358ea10614b0346)

```cpp
ssize_t miniballSize = mMiniBalls.GetSize();
```

```json
{
  "initializer": "mMiniBalls.GetSize()",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-1fd6af71cebe88fa486323c7"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-1fd6af71cebe88fa486323c7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1644">Original source, line 1644</a>

Enclosing declaration: [Ball::AddMiniBalls](Ball.cpp.md#s-66cc3c51d358ea10614b0346)

```cpp
CCP_LOG_CH( s_ch,"Adding %d miniballs", miniballSize)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Adding %d miniballs\"",
    "miniballSize"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-519b01212f1df695d178cdaa"></a>

## i

**local** · `s-519b01212f1df695d178cdaa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1646">Original source, line 1646</a>

Enclosing declaration: [Ball::AddMiniBalls](Ball.cpp.md#s-66cc3c51d358ea10614b0346)

```cpp
ssize_t i=0 ;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-164d7ce6cd71575de9da38cd"></a>

## mb

**local** · `s-164d7ce6cd71575de9da38cd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1648">Original source, line 1648</a>

Enclosing declaration: [Ball::AddMiniBalls](Ball.cpp.md#s-66cc3c51d358ea10614b0346)

```cpp
MiniBall *mb = (MiniBall *)(void *)(mMiniBalls.GetAt(i));
```

```json
{
  "initializer": "(MiniBall *)(void *)(mMiniBalls.GetAt(i))",
  "role": "declaration",
  "type": "MiniBall"
}
```

<a id="s-8731cbc6a8c12449cfe36868"></a>

## Ball::RemoveMiniBalls

**method** · `s-8731cbc6a8c12449cfe36868`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1654">Original source, line 1654</a>

```cpp
void Ball::RemoveMiniBalls()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

<a id="s-5f500b0cd94a7cde611884a4"></a>

## miniballSize

**local** · `s-5f500b0cd94a7cde611884a4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1656">Original source, line 1656</a>

Enclosing declaration: [Ball::RemoveMiniBalls](Ball.cpp.md#s-8731cbc6a8c12449cfe36868)

```cpp
ssize_t miniballSize = mMiniBalls.GetSize();
```

```json
{
  "initializer": "mMiniBalls.GetSize()",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-4fe0a8a67781de6ba696f883"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-4fe0a8a67781de6ba696f883`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1658">Original source, line 1658</a>

Enclosing declaration: [Ball::RemoveMiniBalls](Ball.cpp.md#s-8731cbc6a8c12449cfe36868)

```cpp
CCP_LOG_CH( s_ch,"Removing %d miniballs", miniballSize)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Removing %d miniballs\"",
    "miniballSize"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-9e30b1fc226d9c5e1c119ca3"></a>

## i

**local** · `s-9e30b1fc226d9c5e1c119ca3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1660">Original source, line 1660</a>

Enclosing declaration: [Ball::RemoveMiniBalls](Ball.cpp.md#s-8731cbc6a8c12449cfe36868)

```cpp
ssize_t i=0 ;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-45c80aeb81c00b8bed4a063f"></a>

## mb

**local** · `s-45c80aeb81c00b8bed4a063f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1662">Original source, line 1662</a>

Enclosing declaration: [Ball::RemoveMiniBalls](Ball.cpp.md#s-8731cbc6a8c12449cfe36868)

```cpp
MiniBall *mb = (MiniBall *)(void *)(mMiniBalls.GetAt(i));
```

```json
{
  "initializer": "(MiniBall *)(void *)(mMiniBalls.GetAt(i))",
  "role": "declaration",
  "type": "MiniBall"
}
```

<a id="s-bb865a513328207d65739882"></a>

## Ball::AddActualMiniball

**method** · `s-bb865a513328207d65739882`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1667">Original source, line 1667</a>

```cpp
void Ball::AddActualMiniball(MiniBall *b)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "b",
      "spelling": "MiniBall *b",
      "type": "MiniBall *"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-046583b270c17e0e53e399a4"></a>

## b

**parameter** · `s-046583b270c17e0e53e399a4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1667">Original source, line 1667</a>

Enclosing declaration: [Ball::AddActualMiniball](Ball.cpp.md#s-bb865a513328207d65739882)

```cpp
MiniBall *b
```

```json
{
  "type": "MiniBall"
}
```

<a id="s-89ae4d5a321f75e62ec1bc4d"></a>

## ball

**local** · `s-89ae4d5a321f75e62ec1bc4d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1680">Original source, line 1680</a>

Enclosing declaration: [Ball::AddActualMiniball](Ball.cpp.md#s-bb865a513328207d65739882)

```cpp
Ball *ball = mPark->AddMiniball(
		mId, mMass, b->mRadius,
		mNewPos.x + b->mPos.x, mNewPos.y + b->mPos.y, mNewPos.z + b->mPos.z
		);
```

```json
{
  "initializer": "mPark->AddMiniball(\n\t\tmId, mMass, b->mRadius,\n\t\tmNewPos.x + b->mPos.x, mNewPos.y + b->mPos.y, mNewPos.z + b->mPos.z\n\t\t)",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-9f75eee0efe372f9a6cb1974"></a>

## Ball::AddMiniBall

**method** · `s-9f75eee0efe372f9a6cb1974`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1688">Original source, line 1688</a>

```cpp
void Ball::AddMiniBall(
    double x,
    double y,
    double z,
    float r
    )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "x",
      "spelling": "double x",
      "type": "double"
    },
    {
      "default": "",
      "name": "y",
      "spelling": "double y",
      "type": "double"
    },
    {
      "default": "",
      "name": "z",
      "spelling": "double z",
      "type": "double"
    },
    {
      "default": "",
      "name": "r",
      "spelling": "float r",
      "type": "float"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-1618756d4ea17f0a903e63e0"></a>

## x

**parameter** · `s-1618756d4ea17f0a903e63e0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1689">Original source, line 1689</a>

Enclosing declaration: [Ball::AddMiniBall](Ball.cpp.md#s-9f75eee0efe372f9a6cb1974)

```cpp
double x
```

```json
{
  "type": "double"
}
```

<a id="s-0f89026041f2fc355f24b041"></a>

## y

**parameter** · `s-0f89026041f2fc355f24b041`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1690">Original source, line 1690</a>

Enclosing declaration: [Ball::AddMiniBall](Ball.cpp.md#s-9f75eee0efe372f9a6cb1974)

```cpp
double y
```

```json
{
  "type": "double"
}
```

<a id="s-7014faee478f912825f2505b"></a>

## z

**parameter** · `s-7014faee478f912825f2505b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1691">Original source, line 1691</a>

Enclosing declaration: [Ball::AddMiniBall](Ball.cpp.md#s-9f75eee0efe372f9a6cb1974)

```cpp
double z
```

```json
{
  "type": "double"
}
```

<a id="s-0fcf86d5932a2a67cacd9dbc"></a>

## r

**parameter** · `s-0fcf86d5932a2a67cacd9dbc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1692">Original source, line 1692</a>

Enclosing declaration: [Ball::AddMiniBall](Ball.cpp.md#s-9f75eee0efe372f9a6cb1974)

```cpp
float r
```

```json
{
  "type": "float"
}
```

<a id="s-b853174c58f5bf998c49874c"></a>

## b

**local** · `s-b853174c58f5bf998c49874c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1695">Original source, line 1695</a>

Enclosing declaration: [Ball::AddMiniBall](Ball.cpp.md#s-9f75eee0efe372f9a6cb1974)

```cpp
MiniBall* b = new OMiniBall;
```

```json
{
  "initializer": "new OMiniBall",
  "role": "declaration",
  "type": "MiniBall"
}
```

<a id="s-4cfc7879b7a6d4625a880e37"></a>

## Ball::AddMiniCapsules

**method** · `s-4cfc7879b7a6d4625a880e37`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1711">Original source, line 1711</a>

```cpp
void Ball::AddMiniCapsules()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

<a id="s-e8db4de802a56f1ffec9d0bd"></a>

## minicapsuleSize

**local** · `s-e8db4de802a56f1ffec9d0bd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1718">Original source, line 1718</a>

Enclosing declaration: [Ball::AddMiniCapsules](Ball.cpp.md#s-4cfc7879b7a6d4625a880e37)

```cpp
ssize_t minicapsuleSize = mMiniCapsules.GetSize();
```

```json
{
  "initializer": "mMiniCapsules.GetSize()",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-a4a6f4403225fcf7f2e7fcba"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-a4a6f4403225fcf7f2e7fcba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1721">Original source, line 1721</a>

Enclosing declaration: [Ball::AddMiniCapsules](Ball.cpp.md#s-4cfc7879b7a6d4625a880e37)

```cpp
CCP_LOG_CH( s_ch,"Adding %d minicapsules", minicapsuleSize)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Adding %d minicapsules\"",
    "minicapsuleSize"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-50c2b71139cea3b2c83c9fc1"></a>

## i

**local** · `s-50c2b71139cea3b2c83c9fc1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1723">Original source, line 1723</a>

Enclosing declaration: [Ball::AddMiniCapsules](Ball.cpp.md#s-4cfc7879b7a6d4625a880e37)

```cpp
ssize_t i=0 ;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-0acd03bd5b88b9a372152d21"></a>

## mc

**local** · `s-0acd03bd5b88b9a372152d21`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1725">Original source, line 1725</a>

Enclosing declaration: [Ball::AddMiniCapsules](Ball.cpp.md#s-4cfc7879b7a6d4625a880e37)

```cpp
MiniCapsule *mc = (MiniCapsule *)(void *)(mMiniCapsules.GetAt(i));
```

```json
{
  "initializer": "(MiniCapsule *)(void *)(mMiniCapsules.GetAt(i))",
  "role": "declaration",
  "type": "MiniCapsule"
}
```

<a id="s-81dca3f90678d60d2f6d0cf1"></a>

## Ball::RemoveMiniCapsules

**method** · `s-81dca3f90678d60d2f6d0cf1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1730">Original source, line 1730</a>

```cpp
void Ball::RemoveMiniCapsules()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

<a id="s-9135f183151aaf8586754177"></a>

## miniCapsuleSize

**local** · `s-9135f183151aaf8586754177`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1732">Original source, line 1732</a>

Enclosing declaration: [Ball::RemoveMiniCapsules](Ball.cpp.md#s-81dca3f90678d60d2f6d0cf1)

```cpp
ssize_t miniCapsuleSize = mMiniCapsules.GetSize();
```

```json
{
  "initializer": "mMiniCapsules.GetSize()",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-ba86a70b06d53051fdc1eca5"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-ba86a70b06d53051fdc1eca5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1734">Original source, line 1734</a>

Enclosing declaration: [Ball::RemoveMiniCapsules](Ball.cpp.md#s-81dca3f90678d60d2f6d0cf1)

```cpp
CCP_LOG_CH( s_ch,"Removing %d minicapsules", miniCapsuleSize)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Removing %d minicapsules\"",
    "miniCapsuleSize"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-3392c126f440c2dc13f03fef"></a>

## i

**local** · `s-3392c126f440c2dc13f03fef`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1736">Original source, line 1736</a>

Enclosing declaration: [Ball::RemoveMiniCapsules](Ball.cpp.md#s-81dca3f90678d60d2f6d0cf1)

```cpp
ssize_t i=0 ;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-7565c2a555854b2d068b8f43"></a>

## mb

**local** · `s-7565c2a555854b2d068b8f43`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1738">Original source, line 1738</a>

Enclosing declaration: [Ball::RemoveMiniCapsules](Ball.cpp.md#s-81dca3f90678d60d2f6d0cf1)

```cpp
MiniCapsule *mb = (MiniCapsule *)(void *)(mMiniCapsules.GetAt(i));
```

```json
{
  "initializer": "(MiniCapsule *)(void *)(mMiniCapsules.GetAt(i))",
  "role": "declaration",
  "type": "MiniCapsule"
}
```

<a id="s-14456d241752f1c1d102cf7d"></a>

## Ball::AddActualMinicapsule

**method** · `s-14456d241752f1c1d102cf7d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1743">Original source, line 1743</a>

```cpp
void Ball::AddActualMinicapsule(MiniCapsule* c)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "c",
      "spelling": "MiniCapsule* c",
      "type": "MiniCapsule*"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-96925cd442375185069feba3"></a>

## c

**parameter** · `s-96925cd442375185069feba3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1743">Original source, line 1743</a>

Enclosing declaration: [Ball::AddActualMinicapsule](Ball.cpp.md#s-14456d241752f1c1d102cf7d)

```cpp
MiniCapsule* c
```

```json
{
  "type": "MiniCapsule"
}
```

<a id="s-3211381517e9f3dbff306e20"></a>

## theId

**local** · `s-3211381517e9f3dbff306e20`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1756">Original source, line 1756</a>

Enclosing declaration: [Ball::AddActualMinicapsule](Ball.cpp.md#s-14456d241752f1c1d102cf7d)

```cpp
ID theId = -1;
```

```json
{
  "initializer": "-1",
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-e4aa2d6d7709cd4bbdb77ca4"></a>

## capsule

**local** · `s-e4aa2d6d7709cd4bbdb77ca4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1758">Original source, line 1758</a>

Enclosing declaration: [Ball::AddActualMinicapsule](Ball.cpp.md#s-14456d241752f1c1d102cf7d)

```cpp
Capsule *capsule = mPark->AddCapsule(
		-1,
		c->mParentBallID,
		mNewPos.x + c->mHemisphereA.x, mNewPos.y + c->mHemisphereA.y, mNewPos.z + c->mHemisphereA.z, 
		mNewPos.x + c->mHemisphereB.x, mNewPos.y + c->mHemisphereB.y, mNewPos.z + c->mHemisphereB.z, 
		c->mRadius);
```

```json
{
  "initializer": "mPark->AddCapsule(\n\t\t-1,\n\t\tc->mParentBallID,\n\t\tmNewPos.x + c->mHemisphereA.x, mNewPos.y + c->mHemisphereA.y, mNewPos.z + c->mHemisphereA.z, \n\t\tmNewPos.x + c->mHemisphereB.x, mNewPos.y + c->mHemisphereB.y, mNewPos.z + c->mHemisphereB.z, \n\t\tc->mRadius)",
  "role": "declaration",
  "type": "Capsule"
}
```

<a id="s-a49364f8a14f331b62df7628"></a>

## Ball::AddMiniCapsule

**method** · `s-a49364f8a14f331b62df7628`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1769">Original source, line 1769</a>

```cpp
void Ball::AddMiniCapsule(
	double ax,
	double ay,
	double az,
	double bx,
	double by,
	double bz,
	float r
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "ax",
      "spelling": "double ax",
      "type": "double"
    },
    {
      "default": "",
      "name": "ay",
      "spelling": "double ay",
      "type": "double"
    },
    {
      "default": "",
      "name": "az",
      "spelling": "double az",
      "type": "double"
    },
    {
      "default": "",
      "name": "bx",
      "spelling": "double bx",
      "type": "double"
    },
    {
      "default": "",
      "name": "by",
      "spelling": "double by",
      "type": "double"
    },
    {
      "default": "",
      "name": "bz",
      "spelling": "double bz",
      "type": "double"
    },
    {
      "default": "",
      "name": "r",
      "spelling": "float r",
      "type": "float"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-d3ff0670ed1efcd6c3727900"></a>

## ax

**parameter** · `s-d3ff0670ed1efcd6c3727900`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1770">Original source, line 1770</a>

Enclosing declaration: [Ball::AddMiniCapsule](Ball.cpp.md#s-a49364f8a14f331b62df7628)

```cpp
double ax
```

```json
{
  "type": "double"
}
```

<a id="s-03b844c336050d2fd2f5e58f"></a>

## ay

**parameter** · `s-03b844c336050d2fd2f5e58f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1771">Original source, line 1771</a>

Enclosing declaration: [Ball::AddMiniCapsule](Ball.cpp.md#s-a49364f8a14f331b62df7628)

```cpp
double ay
```

```json
{
  "type": "double"
}
```

<a id="s-60ac6571cc48d9bcc5dba974"></a>

## az

**parameter** · `s-60ac6571cc48d9bcc5dba974`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1772">Original source, line 1772</a>

Enclosing declaration: [Ball::AddMiniCapsule](Ball.cpp.md#s-a49364f8a14f331b62df7628)

```cpp
double az
```

```json
{
  "type": "double"
}
```

<a id="s-143ee788cdc9eaaca07a83ed"></a>

## bx

**parameter** · `s-143ee788cdc9eaaca07a83ed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1773">Original source, line 1773</a>

Enclosing declaration: [Ball::AddMiniCapsule](Ball.cpp.md#s-a49364f8a14f331b62df7628)

```cpp
double bx
```

```json
{
  "type": "double"
}
```

<a id="s-efdc0edcb7ffc1966a1e09e0"></a>

## by

**parameter** · `s-efdc0edcb7ffc1966a1e09e0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1774">Original source, line 1774</a>

Enclosing declaration: [Ball::AddMiniCapsule](Ball.cpp.md#s-a49364f8a14f331b62df7628)

```cpp
double by
```

```json
{
  "type": "double"
}
```

<a id="s-6858b4ff8aea5305bf8a4116"></a>

## bz

**parameter** · `s-6858b4ff8aea5305bf8a4116`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1775">Original source, line 1775</a>

Enclosing declaration: [Ball::AddMiniCapsule](Ball.cpp.md#s-a49364f8a14f331b62df7628)

```cpp
double bz
```

```json
{
  "type": "double"
}
```

<a id="s-c496948bb1abd9303dfb143d"></a>

## r

**parameter** · `s-c496948bb1abd9303dfb143d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1776">Original source, line 1776</a>

Enclosing declaration: [Ball::AddMiniCapsule](Ball.cpp.md#s-a49364f8a14f331b62df7628)

```cpp
float r
```

```json
{
  "type": "float"
}
```

<a id="s-964d07176b4fbd6eb511e18d"></a>

## c

**local** · `s-964d07176b4fbd6eb511e18d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1779">Original source, line 1779</a>

Enclosing declaration: [Ball::AddMiniCapsule](Ball.cpp.md#s-a49364f8a14f331b62df7628)

```cpp
MiniCapsule* c = new OMiniCapsule;
```

```json
{
  "initializer": "new OMiniCapsule",
  "role": "declaration",
  "type": "MiniCapsule"
}
```

<a id="s-ccefcd083e88a6e1307dea85"></a>

## Ball::AddMiniBox

**method** · `s-ccefcd083e88a6e1307dea85`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1798">Original source, line 1798</a>

```cpp
void Ball::AddMiniBox(
	Vector3d corner,
	Vector3d localX,
	Vector3d localY,
	Vector3d localZ
	)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "corner",
      "spelling": "Vector3d corner",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "localX",
      "spelling": "Vector3d localX",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "localY",
      "spelling": "Vector3d localY",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "localZ",
      "spelling": "Vector3d localZ",
      "type": "Vector3d"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-c93a2b935f55ab35fc8c4174"></a>

## corner

**parameter** · `s-c93a2b935f55ab35fc8c4174`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1799">Original source, line 1799</a>

Enclosing declaration: [Ball::AddMiniBox](Ball.cpp.md#s-ccefcd083e88a6e1307dea85)

```cpp
Vector3d corner
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-ca7fb40d08f128b43528cae3"></a>

## localX

**parameter** · `s-ca7fb40d08f128b43528cae3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1800">Original source, line 1800</a>

Enclosing declaration: [Ball::AddMiniBox](Ball.cpp.md#s-ccefcd083e88a6e1307dea85)

```cpp
Vector3d localX
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-c51bbd6de0295a54d3e1f873"></a>

## localY

**parameter** · `s-c51bbd6de0295a54d3e1f873`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1801">Original source, line 1801</a>

Enclosing declaration: [Ball::AddMiniBox](Ball.cpp.md#s-ccefcd083e88a6e1307dea85)

```cpp
Vector3d localY
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-e4c15db79f9d52e1f05bea3d"></a>

## localZ

**parameter** · `s-e4c15db79f9d52e1f05bea3d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1802">Original source, line 1802</a>

Enclosing declaration: [Ball::AddMiniBox](Ball.cpp.md#s-ccefcd083e88a6e1307dea85)

```cpp
Vector3d localZ
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-aa976fabfb22051644a42c13"></a>

## b

**local** · `s-aa976fabfb22051644a42c13`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1805">Original source, line 1805</a>

Enclosing declaration: [Ball::AddMiniBox](Ball.cpp.md#s-ccefcd083e88a6e1307dea85)

```cpp
MiniBox* b = new OMiniBox;
```

```json
{
  "initializer": "new OMiniBox",
  "role": "declaration",
  "type": "MiniBox"
}
```

<a id="s-f1478e84ff7dce93db9fbccd"></a>

## Ball::AddMiniBoxes

**method** · `s-f1478e84ff7dce93db9fbccd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1823">Original source, line 1823</a>

```cpp
void Ball::AddMiniBoxes()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

<a id="s-d5e3800e64720f22a97c119f"></a>

## miniboxSize

**local** · `s-d5e3800e64720f22a97c119f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1830">Original source, line 1830</a>

Enclosing declaration: [Ball::AddMiniBoxes](Ball.cpp.md#s-f1478e84ff7dce93db9fbccd)

```cpp
ssize_t miniboxSize = mMiniBoxes.GetSize();
```

```json
{
  "initializer": "mMiniBoxes.GetSize()",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-d66d2765140398a7523c0023"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-d66d2765140398a7523c0023`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1833">Original source, line 1833</a>

Enclosing declaration: [Ball::AddMiniBoxes](Ball.cpp.md#s-f1478e84ff7dce93db9fbccd)

```cpp
CCP_LOG_CH( s_ch,"Adding %d miniboxes", miniboxSize)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Adding %d miniboxes\"",
    "miniboxSize"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-1c6c5b2d61b17079e5770e57"></a>

## i

**local** · `s-1c6c5b2d61b17079e5770e57`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1835">Original source, line 1835</a>

Enclosing declaration: [Ball::AddMiniBoxes](Ball.cpp.md#s-f1478e84ff7dce93db9fbccd)

```cpp
ssize_t i=0 ;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-0c8dbe3cfd3ee50d5c671c6a"></a>

## mb

**local** · `s-0c8dbe3cfd3ee50d5c671c6a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1837">Original source, line 1837</a>

Enclosing declaration: [Ball::AddMiniBoxes](Ball.cpp.md#s-f1478e84ff7dce93db9fbccd)

```cpp
MiniBox *mb = (MiniBox*)(void *)(mMiniBoxes.GetAt(i));
```

```json
{
  "initializer": "(MiniBox*)(void *)(mMiniBoxes.GetAt(i))",
  "role": "declaration",
  "type": "MiniBox"
}
```

<a id="s-bd0d8569fd2406b7609d6b1e"></a>

## Ball::RemoveMiniBoxes

**method** · `s-bd0d8569fd2406b7609d6b1e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1842">Original source, line 1842</a>

```cpp
void Ball::RemoveMiniBoxes()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

<a id="s-9686732ac87821dd2184a93f"></a>

## miniBoxSize

**local** · `s-9686732ac87821dd2184a93f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1844">Original source, line 1844</a>

Enclosing declaration: [Ball::RemoveMiniBoxes](Ball.cpp.md#s-bd0d8569fd2406b7609d6b1e)

```cpp
ssize_t miniBoxSize = mMiniBoxes.GetSize();
```

```json
{
  "initializer": "mMiniBoxes.GetSize()",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-4e464ed30bfc567f73b20759"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-4e464ed30bfc567f73b20759`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1846">Original source, line 1846</a>

Enclosing declaration: [Ball::RemoveMiniBoxes](Ball.cpp.md#s-bd0d8569fd2406b7609d6b1e)

```cpp
CCP_LOG_CH( s_ch,"Removing %d miniboxes", miniBoxSize)
```

```json
{
  "arguments": [
    "s_ch",
    "\"Removing %d miniboxes\"",
    "miniBoxSize"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-d769a0488e05ca6a6fe283e4"></a>

## i

**local** · `s-d769a0488e05ca6a6fe283e4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1848">Original source, line 1848</a>

Enclosing declaration: [Ball::RemoveMiniBoxes](Ball.cpp.md#s-bd0d8569fd2406b7609d6b1e)

```cpp
ssize_t i=0 ;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-af10856e97db0e6a8cda7e8b"></a>

## mb

**local** · `s-af10856e97db0e6a8cda7e8b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1850">Original source, line 1850</a>

Enclosing declaration: [Ball::RemoveMiniBoxes](Ball.cpp.md#s-bd0d8569fd2406b7609d6b1e)

```cpp
MiniBox *mb = (MiniBox *)(void *)(mMiniBoxes.GetAt(i));
```

```json
{
  "initializer": "(MiniBox *)(void *)(mMiniBoxes.GetAt(i))",
  "role": "declaration",
  "type": "MiniBox"
}
```

<a id="s-eafc309811818af1f567d27d"></a>

## Ball::AddActualMiniBox

**method** · `s-eafc309811818af1f567d27d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1855">Original source, line 1855</a>

```cpp
void Ball::AddActualMiniBox(MiniBox* b)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "b",
      "spelling": "MiniBox* b",
      "type": "MiniBox*"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-8860aed03ab62978f100a6a0"></a>

## b

**parameter** · `s-8860aed03ab62978f100a6a0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1855">Original source, line 1855</a>

Enclosing declaration: [Ball::AddActualMiniBox](Ball.cpp.md#s-eafc309811818af1f567d27d)

```cpp
MiniBox* b
```

```json
{
  "type": "MiniBox"
}
```

<a id="s-12f33e8a7e2ae04b67277b1f"></a>

## theId

**local** · `s-12f33e8a7e2ae04b67277b1f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1868">Original source, line 1868</a>

Enclosing declaration: [Ball::AddActualMiniBox](Ball.cpp.md#s-eafc309811818af1f567d27d)

```cpp
ID theId = -1;
```

```json
{
  "initializer": "-1",
  "role": "declaration",
  "type": "ID"
}
```

<a id="s-8c1233159a379a2181a200f6"></a>

## box

**local** · `s-8c1233159a379a2181a200f6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1870">Original source, line 1870</a>

Enclosing declaration: [Ball::AddActualMiniBox](Ball.cpp.md#s-eafc309811818af1f567d27d)

```cpp
OrientedBox *box = mPark->AddOrientedBox(
		-1,
		b->mParentBallID,
		b->mCorner.x + mNewPos.x, b->mCorner.y + mNewPos.y, b->mCorner.z + mNewPos.z,
		b->mLocalX.x, b->mLocalX.y, b->mLocalX.z,
		b->mLocalY.x, b->mLocalY.y, b->mLocalY.z,
		b->mLocalZ.x, b->mLocalZ.y, b->mLocalZ.z);
```

```json
{
  "initializer": "mPark->AddOrientedBox(\n\t\t-1,\n\t\tb->mParentBallID,\n\t\tb->mCorner.x + mNewPos.x, b->mCorner.y + mNewPos.y, b->mCorner.z + mNewPos.z,\n\t\tb->mLocalX.x, b->mLocalX.y, b->mLocalX.z,\n\t\tb->mLocalY.x, b->mLocalY.y, b->mLocalY.z,\n\t\tb->mLocalZ.x, b->mLocalZ.y, b->mLocalZ.z)",
  "role": "declaration",
  "type": "OrientedBox"
}
```

<a id="s-97b7ce34c0a567abf5a013d8"></a>

## Ball::IsWarpish

**method** · `s-97b7ce34c0a567abf5a013d8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1885">Original source, line 1885</a>

```cpp
bool Ball::IsWarpish()  // Returns True if the ball is either aligning for warp or warping.
```

```json
{
  "role": "definition",
  "type": "bool"
}
```

```text
//
```

```text
// Warp state of ball
```

```text
//
```

<a id="s-49fedc8b116074869a88f432"></a>

## Ball::IsAligningForWarp

**method** · `s-49fedc8b116074869a88f432`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1890">Original source, line 1890</a>

```cpp
bool Ball::IsAligningForWarp()  // Returns True iif the ball is in the alignment phase of a warp.
```

```json
{
  "role": "definition",
  "type": "bool"
}
```

<a id="s-c8ea6cb0e29ec87373cbed28"></a>

## Ball::IsWarping

**method** · `s-c8ea6cb0e29ec87373cbed28`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1895">Original source, line 1895</a>

```cpp
bool Ball::IsWarping()  // Returns True iif the ball is in proper warp.
```

```json
{
  "role": "definition",
  "type": "bool"
}
```

<a id="s-63ac44814c60b118a9a58803"></a>

## Ball::IsAlignedForWarp

**method** · `s-63ac44814c60b118a9a58803`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1900">Original source, line 1900</a>

```cpp
bool Ball::IsAlignedForWarp()  // Returns true iif the ball qualifies for entering proper warp, but hasn't yet.
```

```json
{
  "role": "definition",
  "type": "bool"
}
```

<a id="s-514ebe8aac259a66c4212322"></a>

## dir

**local** · `s-514ebe8aac259a66c4212322`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1906">Original source, line 1906</a>

Enclosing declaration: [Ball::IsAlignedForWarp](Ball.cpp.md#s-63ac44814c60b118a9a58803)

```cpp
Vector3d dir = mGoto - mNewPos;
```

```json
{
  "initializer": "mGoto - mNewPos",
  "role": "declaration",
  "type": "Vector3d"
}
```

```text
// Find the angle we make the direction
```

<a id="s-873ea1daf22bd1de36e0db1f"></a>

## velDir

**local** · `s-873ea1daf22bd1de36e0db1f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1908">Original source, line 1908</a>

Enclosing declaration: [Ball::IsAlignedForWarp](Ball.cpp.md#s-63ac44814c60b118a9a58803)

```cpp
Vector3d velDir = mNewVel;
```

```json
{
  "initializer": "mNewVel",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-b24517e277fff8ceb025c55e"></a>

## ABS

**macro\_use** · `s-b24517e277fff8ceb025c55e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1913">Original source, line 1913</a>

Enclosing declaration: [Ball::IsAlignedForWarp](Ball.cpp.md#s-63ac44814c60b118a9a58803)

```cpp
ABS(1.0 - velDir * dir)
```

```json
{
  "arguments": [
    "1.0 - velDir * dir"
  ],
  "resolution": "source_definition"
}
```

<a id="s-c4967f81a9b93db65856a14e"></a>

## ABS

**macro\_use** · `s-c4967f81a9b93db65856a14e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1917">Original source, line 1917</a>

Enclosing declaration: [Ball::IsAlignedForWarp](Ball.cpp.md#s-63ac44814c60b118a9a58803)

```cpp
ABS(mEffectStamp)
```

```json
{
  "arguments": [
    "mEffectStamp"
  ],
  "resolution": "source_definition"
}
```

<a id="s-c88702469b4084c8823fbd43"></a>

## MAX\_ALIGN\_TICKS

**macro\_use** · `s-c88702469b4084c8823fbd43`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1917">Original source, line 1917</a>

Enclosing declaration: [Ball::IsAlignedForWarp](Ball.cpp.md#s-63ac44814c60b118a9a58803)

```cpp
MAX_ALIGN_TICKS
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-1782d0119678561a743a52da"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-1782d0119678561a743a52da`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1919">Original source, line 1919</a>

Enclosing declaration: [Ball::IsAlignedForWarp](Ball.cpp.md#s-63ac44814c60b118a9a58803)

```cpp
CCP_LOG_CH(s_ch, "AlignForWarp: Forcing warp as %I64d has been aligning for %d ticks.", mId, ABS(mEffectStamp))
```

```json
{
  "arguments": [
    "s_ch",
    "\"AlignForWarp: Forcing warp as %I64d has been aligning for %d ticks.\"",
    "mId",
    "ABS(mEffectStamp)"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-004689750b4f37d9a14e61b4"></a>

## ABS

**macro\_use** · `s-004689750b4f37d9a14e61b4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1919">Original source, line 1919</a>

Enclosing declaration: [CCP\_LOG\_CH](Ball.cpp.md#s-1782d0119678561a743a52da)

```cpp
ABS(mEffectStamp)
```

```json
{
  "arguments": [
    "mEffectStamp"
  ],
  "resolution": "source_definition"
}
```

<a id="s-615e8671df25b5d4cf7c78fe"></a>

## ClientBall::GetReferencePoint

**method** · `s-615e8671df25b5d4cf7c78fe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1927">Original source, line 1927</a>

```cpp
Vector3d* ClientBall::GetReferencePoint( Vector3d* out, Be::Time time )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "out",
      "spelling": "Vector3d* out",
      "type": "Vector3d*"
    },
    {
      "default": "",
      "name": "time",
      "spelling": "Be::Time time",
      "type": "Be::Time"
    }
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-46353feacd5f31cc99f849bb"></a>

## out

**parameter** · `s-46353feacd5f31cc99f849bb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1927">Original source, line 1927</a>

Enclosing declaration: [ClientBall::GetReferencePoint](Ball.cpp.md#s-615e8671df25b5d4cf7c78fe)

```cpp
Vector3d* out
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-3fb783cdfb18c94e57e825bf"></a>

## time

**parameter** · `s-3fb783cdfb18c94e57e825bf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1927">Original source, line 1927</a>

Enclosing declaration: [ClientBall::GetReferencePoint](Ball.cpp.md#s-615e8671df25b5d4cf7c78fe)

```cpp
Be::Time time
```

```json
{
  "type": "Be::Time"
}
```

<a id="s-e571c7f268573f347231667e"></a>

## Ball::Py\_\_init\_\_

**method** · `s-e571c7f268573f347231667e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1940">Original source, line 1940</a>

```cpp
PyObject* Ball::Py__init__(
    PyObject* args
    )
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

```text
//---------------------------------------------------------------------------------------
```

```text
// Python thunkers
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-1d0d33720a4f2920639a7684"></a>

## args

**parameter** · `s-1d0d33720a4f2920639a7684`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1941">Original source, line 1941</a>

Enclosing declaration: [Ball::Py\_\_init\_\_](Ball.cpp.md#s-e571c7f268573f347231667e)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-00e13dcea2074b7c95b7760c"></a>

## Py\_INCREF

**macro\_use** · `s-00e13dcea2074b7c95b7760c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1947">Original source, line 1947</a>

Enclosing declaration: [Ball::Py\_\_init\_\_](Ball.cpp.md#s-e571c7f268573f347231667e)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-7efc84f8cadf3baa5582364e"></a>

## Py\_None

**macro\_use** · `s-7efc84f8cadf3baa5582364e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1947">Original source, line 1947</a>

Enclosing declaration: [Py\_INCREF](Ball.cpp.md#s-00e13dcea2074b7c95b7760c)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-05e82968a9711a955fcd22ed"></a>

## Py\_None

**macro\_use** · `s-05e82968a9711a955fcd22ed`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1948">Original source, line 1948</a>

Enclosing declaration: [Ball::Py\_\_init\_\_](Ball.cpp.md#s-e571c7f268573f347231667e)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-d01b437d48d1bcf203c774ca"></a>

## ClientBall::DispatchPartition

**method** · `s-d01b437d48d1bcf203c774ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1951">Original source, line 1951</a>

```cpp
void ClientBall::DispatchPartition()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

<a id="s-d0356e775c80d7ef858dd879"></a>

## i

**local** · `s-d0356e775c80d7ef858dd879`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1953">Original source, line 1953</a>

Enclosing declaration: [ClientBall::DispatchPartition](Ball.cpp.md#s-d01b437d48d1bcf203c774ca)

```cpp
int i =0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-d8c02b9ba5cba6e3df24cca1"></a>

## PyList\_SET\_ITEM

**macro\_use** · `s-d8c02b9ba5cba6e3df24cca1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1955">Original source, line 1955</a>

Enclosing declaration: [ClientBall::DispatchPartition](Ball.cpp.md#s-d01b437d48d1bcf203c774ca)

```cpp
PyList_SET_ITEM(mBoxList, i, PyLong_FromLong(mActiveBoxes[i]))
```

```json
{
  "arguments": [
    "mBoxList",
    "i",
    "PyLong_FromLong(mActiveBoxes[i])"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-72a12d5f8751b773c6fec9c3"></a>

## ClientBall::PyGetPartitionBoxes

**method** · `s-72a12d5f8751b773c6fec9c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1979">Original source, line 1979</a>

```cpp
PyObject* ClientBall::PyGetPartitionBoxes(PyObject* args)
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

```text
//---------------------------------------------------------------------------------------
```

```text
// GetPartitionBoxes
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-63b5d61775c79b7470d652b2"></a>

## args

**parameter** · `s-63b5d61775c79b7470d652b2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1979">Original source, line 1979</a>

Enclosing declaration: [ClientBall::PyGetPartitionBoxes](Ball.cpp.md#s-72a12d5f8751b773c6fec9c3)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-95247f69aa46981b6752a89b"></a>

## boxes

**local** · `s-95247f69aa46981b6752a89b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1984">Original source, line 1984</a>

Enclosing declaration: [ClientBall::PyGetPartitionBoxes](Ball.cpp.md#s-72a12d5f8751b773c6fec9c3)

```cpp
PyObject* boxes = PyList_New(27);
```

```json
{
  "initializer": "PyList_New(27)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-b3ce20461dfad457b2995dca"></a>

## i

**local** · `s-b3ce20461dfad457b2995dca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1986">Original source, line 1986</a>

Enclosing declaration: [ClientBall::PyGetPartitionBoxes](Ball.cpp.md#s-72a12d5f8751b773c6fec9c3)

```cpp
int i =0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-b05023a49c3204ac59e5c291"></a>

## PyList\_SET\_ITEM

**macro\_use** · `s-b05023a49c3204ac59e5c291`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1988">Original source, line 1988</a>

Enclosing declaration: [ClientBall::PyGetPartitionBoxes](Ball.cpp.md#s-72a12d5f8751b773c6fec9c3)

```cpp
PyList_SET_ITEM(boxes, i, PyLong_FromLong(mActiveBoxes[i]))
```

```json
{
  "arguments": [
    "boxes",
    "i",
    "PyLong_FromLong(mActiveBoxes[i])"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-92c4091d643ce243fa76c7e4"></a>

## ret

**local** · `s-92c4091d643ce243fa76c7e4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1992">Original source, line 1992</a>

Enclosing declaration: [ClientBall::PyGetPartitionBoxes](Ball.cpp.md#s-72a12d5f8751b773c6fec9c3)

```cpp
PyObject *ret =  Py_BuildValue("fffffffO", mMyBox->lo[0]-mNewPos.x,mMyBox->lo[1]-mNewPos.y,mMyBox->lo[2]-mNewPos.z, mMyBox->hi[0]-mNewPos.x,mMyBox->hi[1]-mNewPos.y,mMyBox->hi[2]-mNewPos.z, mRadius + mPark->dt*mNewVel.Length(), boxes);
```

```json
{
  "initializer": "Py_BuildValue(\"fffffffO\", mMyBox->lo[0]-mNewPos.x,mMyBox->lo[1]-mNewPos.y,mMyBox->lo[2]-mNewPos.z, mMyBox->hi[0]-mNewPos.x,mMyBox->hi[1]-mNewPos.y,mMyBox->hi[2]-mNewPos.z, mRadius + mPark->dt*mNewVel.Length(), boxes)",
  "role": "declaration",
  "type": "PyObject"
}
```

```text
// this is what we are returing (lox, loy, loz,hix,hiy,hiz, r, [boxinfo])
```

<a id="s-296936a9b073c1d1d106bea7"></a>

## Py\_DECREF

**macro\_use** · `s-296936a9b073c1d1d106bea7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L1993">Original source, line 1993</a>

Enclosing declaration: [ClientBall::PyGetPartitionBoxes](Ball.cpp.md#s-72a12d5f8751b773c6fec9c3)

```cpp
Py_DECREF(boxes)
```

```json
{
  "arguments": [
    "boxes"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-e47363d805d044a26a860258"></a>

## ClientBall::ApplyImpulsiveForceAtPosition

**method** · `s-e47363d805d044a26a860258`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2000">Original source, line 2000</a>

```cpp
void ClientBall::ApplyImpulsiveForceAtPosition( const Vector3 &impactForce, const Vector3 &pos )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "impactForce",
      "spelling": "const Vector3 &impactForce",
      "type": "const Vector3 &"
    },
    {
      "default": "",
      "name": "pos",
      "spelling": "const Vector3 &pos",
      "type": "const Vector3 &"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Physical impact methods
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-40d865f9a184b43685cefa27"></a>

## impactForce

**parameter** · `s-40d865f9a184b43685cefa27`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2000">Original source, line 2000</a>

Enclosing declaration: [ClientBall::ApplyImpulsiveForceAtPosition](Ball.cpp.md#s-e47363d805d044a26a860258)

```cpp
const Vector3 &impactForce
```

```json
{
  "type": "Vector3"
}
```

<a id="s-a3121eda9a56464993c26915"></a>

## pos

**parameter** · `s-a3121eda9a56464993c26915`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2000">Original source, line 2000</a>

Enclosing declaration: [ClientBall::ApplyImpulsiveForceAtPosition](Ball.cpp.md#s-e47363d805d044a26a860258)

```cpp
const Vector3 &pos
```

```json
{
  "type": "Vector3"
}
```

<a id="s-b6edb62e00fa5e3b47b29299"></a>

## axis

**local** · `s-b6edb62e00fa5e3b47b29299`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2007">Original source, line 2007</a>

Enclosing declaration: [ClientBall::ApplyImpulsiveForceAtPosition](Ball.cpp.md#s-e47363d805d044a26a860258)

```cpp
Vector3 axis;
```

```json
{
  "role": "declaration",
  "type": "Vector3"
}
```

<a id="s-d2101c50f20b5050091d45ca"></a>

## posFromCenter

**local** · `s-d2101c50f20b5050091d45ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2008">Original source, line 2008</a>

Enclosing declaration: [ClientBall::ApplyImpulsiveForceAtPosition](Ball.cpp.md#s-e47363d805d044a26a860258)

```cpp
Vector3 posFromCenter = pos;
```

```json
{
  "initializer": "pos",
  "role": "declaration",
  "type": "Vector3"
}
```

<a id="s-9eec14fd47bfcaefd9cddae3"></a>

## force

**local** · `s-9eec14fd47bfcaefd9cddae3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2009">Original source, line 2009</a>

Enclosing declaration: [ClientBall::ApplyImpulsiveForceAtPosition](Ball.cpp.md#s-e47363d805d044a26a860258)

```cpp
Vector3 force = impactForce;
```

```json
{
  "initializer": "impactForce",
  "role": "declaration",
  "type": "Vector3"
}
```

<a id="s-2954d3e58a1d466d2b3e6a97"></a>

## newVelocityAroundAxis

**local** · `s-2954d3e58a1d466d2b3e6a97`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2012">Original source, line 2012</a>

Enclosing declaration: [ClientBall::ApplyImpulsiveForceAtPosition](Ball.cpp.md#s-e47363d805d044a26a860258)

```cpp
Quaternion newVelocityAroundAxis;
```

```json
{
  "role": "declaration",
  "type": "Quaternion"
}
```

<a id="s-d39c31be54dd77da31299f4b"></a>

## angularVelocity

**local** · `s-d39c31be54dd77da31299f4b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2014">Original source, line 2014</a>

Enclosing declaration: [ClientBall::ApplyImpulsiveForceAtPosition](Ball.cpp.md#s-e47363d805d044a26a860258)

```cpp
float angularVelocity = Length( axis ) * 0.05f;
```

```json
{
  "initializer": "Length( axis ) * 0.05f",
  "role": "declaration",
  "type": "float"
}
```

```text
// Apply the acceleration for 0.05 seconds to get the velocity
```

<a id="s-5b877eacfb182db9977f0c63"></a>

## axisAngle

**local** · `s-5b877eacfb182db9977f0c63`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2030">Original source, line 2030</a>

Enclosing declaration: [ClientBall::ApplyImpulsiveForceAtPosition](Ball.cpp.md#s-e47363d805d044a26a860258)

```cpp
auto axisAngle = GetAxisAngle( mImpactVelocityGoal );
```

```json
{
  "initializer": "GetAxisAngle( mImpactVelocityGoal )",
  "role": "declaration",
  "type": "auto"
}
```

```text
// Cap the velocity to the max
```

<a id="s-77a4d4b6bee44953b7836396"></a>

## ClientBall::ProcessImpact

**method** · `s-77a4d4b6bee44953b7836396`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2039">Original source, line 2039</a>

```cpp
void ClientBall::ProcessImpact(float dt)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "dt",
      "spelling": "float dt",
      "type": "float"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-3d8a780eb90af1eb5aca3cbe"></a>

## dt

**parameter** · `s-3d8a780eb90af1eb5aca3cbe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2039">Original source, line 2039</a>

Enclosing declaration: [ClientBall::ProcessImpact](Ball.cpp.md#s-77a4d4b6bee44953b7836396)

```cpp
float dt
```

```json
{
  "type": "float"
}
```

<a id="s-d019fe089bb32577cad67d44"></a>

## qi

**local** · `s-d019fe089bb32577cad67d44`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2041">Original source, line 2041</a>

Enclosing declaration: [ClientBall::ProcessImpact](Ball.cpp.md#s-77a4d4b6bee44953b7836396)

```cpp
Quaternion qi = IdentityQuaternion();
```

```json
{
  "initializer": "IdentityQuaternion()",
  "role": "declaration",
  "type": "Quaternion"
}
```

<a id="s-25c5667023709087fa9c6472"></a>

## deterioration

**local** · `s-25c5667023709087fa9c6472`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2047">Original source, line 2047</a>

Enclosing declaration: [ClientBall::ProcessImpact](Ball.cpp.md#s-77a4d4b6bee44953b7836396)

```cpp
float deterioration = mSpeedModifier * mInvInertiaTensor * (float)mMass * (dt * dt) * mMaxVel;
```

```json
{
  "initializer": "mSpeedModifier * mInvInertiaTensor * (float)mMass * (dt * dt) * mMaxVel",
  "role": "declaration",
  "type": "float"
}
```

```text
// Move the current impact velocity to the goal
```

<a id="s-ee6c87105575880d5df11e33"></a>

## influence

**local** · `s-ee6c87105575880d5df11e33`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2050">Original source, line 2050</a>

Enclosing declaration: [ClientBall::ProcessImpact](Ball.cpp.md#s-77a4d4b6bee44953b7836396)

```cpp
float influence = sin( float( _PI_ ) / 2.0f * ( mCurrentVelocityInfluence - 1.0f ) ) + 1.0f;
```

```json
{
  "initializer": "sin( float( _PI_ ) / 2.0f * ( mCurrentVelocityInfluence - 1.0f ) ) + 1.0f",
  "role": "declaration",
  "type": "float"
}
```

<a id="s-88091f565cbd7a680f14ccc5"></a>

## \_PI\_

**macro\_use** · `s-88091f565cbd7a680f14ccc5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2050">Original source, line 2050</a>

Enclosing declaration: [ClientBall::ProcessImpact::influence](Ball.cpp.md#s-ee6c87105575880d5df11e33)

```cpp
_PI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-288d26eb4e3fc3bcde6e2c48"></a>

## deterioration

**local** · `s-288d26eb4e3fc3bcde6e2c48`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2062">Original source, line 2062</a>

Enclosing declaration: [ClientBall::ProcessImpact](Ball.cpp.md#s-77a4d4b6bee44953b7836396)

```cpp
float deterioration = mInvInertiaTensor * (float)mMass * (dt * dt) * mMaxVel;
```

```json
{
  "initializer": "mInvInertiaTensor * (float)mMass * (dt * dt) * mMaxVel",
  "role": "declaration",
  "type": "float"
}
```

```text
// Counter rotation
```

<a id="s-1f080bddf0746266c9aa4d2c"></a>

## influence

**local** · `s-1f080bddf0746266c9aa4d2c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2066">Original source, line 2066</a>

Enclosing declaration: [ClientBall::ProcessImpact](Ball.cpp.md#s-77a4d4b6bee44953b7836396)

```cpp
float influence = ( cos( float( _PI_ ) * ( 0.9f * mImpactRotationDeterioration - 1.0f ) ) + 1.0f ) * 0.5f;
```

```json
{
  "initializer": "( cos( float( _PI_ ) * ( 0.9f * mImpactRotationDeterioration - 1.0f ) ) + 1.0f ) * 0.5f",
  "role": "declaration",
  "type": "float"
}
```

<a id="s-242b9ca99ac9b40449a61c48"></a>

## \_PI\_

**macro\_use** · `s-242b9ca99ac9b40449a61c48`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2066">Original source, line 2066</a>

Enclosing declaration: [ClientBall::ProcessImpact::influence](Ball.cpp.md#s-1f080bddf0746266c9aa4d2c)

```cpp
_PI_
```

```json
{
  "resolution": "source_definition"
}
```

<a id="s-b0c3f447b949959eb2d1d576"></a>

## axisAngle

**local** · `s-b0c3f447b949959eb2d1d576`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2075">Original source, line 2075</a>

Enclosing declaration: [ClientBall::ProcessImpact](Ball.cpp.md#s-77a4d4b6bee44953b7836396)

```cpp
auto axisAngle = GetAxisAngle( mImpactRotation );
```

```json
{
  "initializer": "GetAxisAngle( mImpactRotation )",
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-d5d60bb96a56a8378ae6ca10"></a>

## ClientBall::ApplyAngularVelocityToRotation

**method** · `s-d5d60bb96a56a8378ae6ca10`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2086">Original source, line 2086</a>

```cpp
void ClientBall::ApplyAngularVelocityToRotation( float dt )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "dt",
      "spelling": "float dt",
      "type": "float"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-e5be426d87a9da0f17820f17"></a>

## dt

**parameter** · `s-e5be426d87a9da0f17820f17`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2086">Original source, line 2086</a>

Enclosing declaration: [ClientBall::ApplyAngularVelocityToRotation](Ball.cpp.md#s-d5d60bb96a56a8378ae6ca10)

```cpp
float dt
```

```json
{
  "type": "float"
}
```

<a id="s-52a8ae4e017e047da29990c4"></a>

## deltaAngle

**local** · `s-52a8ae4e017e047da29990c4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2088">Original source, line 2088</a>

Enclosing declaration: [ClientBall::ApplyAngularVelocityToRotation](Ball.cpp.md#s-d5d60bb96a56a8378ae6ca10)

```cpp
Quaternion deltaAngle = IdentityQuaternion();
```

```json
{
  "initializer": "IdentityQuaternion()",
  "role": "declaration",
  "type": "Quaternion"
}
```

<a id="s-2c704227316a41c21d09b211"></a>

## axisAngle

**local** · `s-2c704227316a41c21d09b211`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2093">Original source, line 2093</a>

Enclosing declaration: [ClientBall::ApplyAngularVelocityToRotation](Ball.cpp.md#s-d5d60bb96a56a8378ae6ca10)

```cpp
auto axisAngle = GetAxisAngle( mImpactVelocity );
```

```json
{
  "initializer": "GetAxisAngle( mImpactVelocity )",
  "role": "declaration",
  "type": "auto"
}
```

```text
// Get the current velocity axis and velocity
```

<a id="s-d4d3ebf653e4fa1074912f07"></a>

## ClientBall::GetSurfaceDistance

**method** · `s-d4d3ebf653e4fa1074912f07`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2102">Original source, line 2102</a>

```cpp
double ClientBall::GetSurfaceDistance()
```

```json
{
  "role": "definition",
  "type": "double"
}
```

<a id="s-1e81558b3be494d494fadfa5"></a>

## egoBall

**local** · `s-1e81558b3be494d494fadfa5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2108">Original source, line 2108</a>

Enclosing declaration: [ClientBall::GetSurfaceDistance](Ball.cpp.md#s-d4d3ebf653e4fa1074912f07)

```cpp
Ball *egoBall = mPark->mBalls[mPark->mEgo];
```

```json
{
  "initializer": "mPark->mBalls[mPark->mEgo]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-5988d8fa6d110573b0710bc3"></a>

## ClientBall::GetCenterDistance

**method** · `s-5988d8fa6d110573b0710bc3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2115">Original source, line 2115</a>

```cpp
double ClientBall::GetCenterDistance()
```

```json
{
  "role": "definition",
  "type": "double"
}
```

<a id="s-38888cb3eef521b7062867c0"></a>

## egoBall

**local** · `s-38888cb3eef521b7062867c0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2119">Original source, line 2119</a>

Enclosing declaration: [ClientBall::GetCenterDistance](Ball.cpp.md#s-5988d8fa6d110573b0710bc3)

```cpp
Ball *egoBall = mPark->mBalls[mPark->mEgo];
```

```json
{
  "initializer": "mPark->mBalls[mPark->mEgo]",
  "role": "declaration",
  "type": "Ball"
}
```

<a id="s-ee444f37b1cebadbc21ba00b"></a>

## Ball::PyAddMiniBall

**method** · `s-ee444f37b1cebadbc21ba00b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2129">Original source, line 2129</a>

```cpp
PyObject* Ball::PyAddMiniBall(PyObject* args)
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

```text
//---------------------------------------------------------------------------------------
```

```text
// TestingPythonMethod
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-b78c2209b0b98ab39fa8121a"></a>

## args

**parameter** · `s-b78c2209b0b98ab39fa8121a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2129">Original source, line 2129</a>

Enclosing declaration: [Ball::PyAddMiniBall](Ball.cpp.md#s-ee444f37b1cebadbc21ba00b)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-f3bd8dfd56ddf7c56c1d239d"></a>

## x

**local** · `s-f3bd8dfd56ddf7c56c1d239d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2131">Original source, line 2131</a>

Enclosing declaration: [Ball::PyAddMiniBall](Ball.cpp.md#s-ee444f37b1cebadbc21ba00b)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-7ac5374b1d276a1a83ba1aad"></a>

## y

**local** · `s-7ac5374b1d276a1a83ba1aad`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2131">Original source, line 2131</a>

Enclosing declaration: [Ball::PyAddMiniBall](Ball.cpp.md#s-ee444f37b1cebadbc21ba00b)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-b7bc03dadd3e2e3e3edcb443"></a>

## z

**local** · `s-b7bc03dadd3e2e3e3edcb443`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2131">Original source, line 2131</a>

Enclosing declaration: [Ball::PyAddMiniBall](Ball.cpp.md#s-ee444f37b1cebadbc21ba00b)

```cpp
double x,y,z;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-11e249ac4089a4ceb0d70b45"></a>

## r

**local** · `s-11e249ac4089a4ceb0d70b45`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2132">Original source, line 2132</a>

Enclosing declaration: [Ball::PyAddMiniBall](Ball.cpp.md#s-ee444f37b1cebadbc21ba00b)

```cpp
float r;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-ab8b189e2f9ddc0d53fdf141"></a>

## Py\_INCREF

**macro\_use** · `s-ab8b189e2f9ddc0d53fdf141`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2139">Original source, line 2139</a>

Enclosing declaration: [Ball::PyAddMiniBall](Ball.cpp.md#s-ee444f37b1cebadbc21ba00b)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-5daa28d4a22baab835d731db"></a>

## Py\_None

**macro\_use** · `s-5daa28d4a22baab835d731db`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2139">Original source, line 2139</a>

Enclosing declaration: [Py\_INCREF](Ball.cpp.md#s-ab8b189e2f9ddc0d53fdf141)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-384e5c9b4b2620b1862639fc"></a>

## Py\_None

**macro\_use** · `s-384e5c9b4b2620b1862639fc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2140">Original source, line 2140</a>

Enclosing declaration: [Ball::PyAddMiniBall](Ball.cpp.md#s-ee444f37b1cebadbc21ba00b)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-8167508684394bd2fcacde2f"></a>

## Ball::PyAddMiniCapsule

**method** · `s-8167508684394bd2fcacde2f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2143">Original source, line 2143</a>

```cpp
PyObject* Ball::PyAddMiniCapsule(PyObject* args)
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

<a id="s-062fd2a8ad872bcbdaa1eaf4"></a>

## args

**parameter** · `s-062fd2a8ad872bcbdaa1eaf4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2143">Original source, line 2143</a>

Enclosing declaration: [Ball::PyAddMiniCapsule](Ball.cpp.md#s-8167508684394bd2fcacde2f)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-76a6a3d83af0d960c39fea37"></a>

## ax

**local** · `s-76a6a3d83af0d960c39fea37`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2145">Original source, line 2145</a>

Enclosing declaration: [Ball::PyAddMiniCapsule](Ball.cpp.md#s-8167508684394bd2fcacde2f)

```cpp
double ax, ay, az, bx, by, bz;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-632ac191b1df1fd7814b47e4"></a>

## ay

**local** · `s-632ac191b1df1fd7814b47e4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2145">Original source, line 2145</a>

Enclosing declaration: [Ball::PyAddMiniCapsule](Ball.cpp.md#s-8167508684394bd2fcacde2f)

```cpp
double ax, ay, az, bx, by, bz;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-cfef26be72911238db8e513f"></a>

## az

**local** · `s-cfef26be72911238db8e513f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2145">Original source, line 2145</a>

Enclosing declaration: [Ball::PyAddMiniCapsule](Ball.cpp.md#s-8167508684394bd2fcacde2f)

```cpp
double ax, ay, az, bx, by, bz;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-ee541855380959f6571f8f05"></a>

## bx

**local** · `s-ee541855380959f6571f8f05`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2145">Original source, line 2145</a>

Enclosing declaration: [Ball::PyAddMiniCapsule](Ball.cpp.md#s-8167508684394bd2fcacde2f)

```cpp
double ax, ay, az, bx, by, bz;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-0eb47c22aaa96b61dace836d"></a>

## by

**local** · `s-0eb47c22aaa96b61dace836d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2145">Original source, line 2145</a>

Enclosing declaration: [Ball::PyAddMiniCapsule](Ball.cpp.md#s-8167508684394bd2fcacde2f)

```cpp
double ax, ay, az, bx, by, bz;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-02f06591e19f74446e8bf428"></a>

## bz

**local** · `s-02f06591e19f74446e8bf428`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2145">Original source, line 2145</a>

Enclosing declaration: [Ball::PyAddMiniCapsule](Ball.cpp.md#s-8167508684394bd2fcacde2f)

```cpp
double ax, ay, az, bx, by, bz;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-dc47b0f5a0d9e819b9e9f99b"></a>

## r

**local** · `s-dc47b0f5a0d9e819b9e9f99b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2146">Original source, line 2146</a>

Enclosing declaration: [Ball::PyAddMiniCapsule](Ball.cpp.md#s-8167508684394bd2fcacde2f)

```cpp
float r;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-81a886c62b244c5bc4437b0e"></a>

## Py\_INCREF

**macro\_use** · `s-81a886c62b244c5bc4437b0e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2164">Original source, line 2164</a>

Enclosing declaration: [Ball::PyAddMiniCapsule](Ball.cpp.md#s-8167508684394bd2fcacde2f)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-ce4b8f7e737bc90c49233b52"></a>

## Py\_None

**macro\_use** · `s-ce4b8f7e737bc90c49233b52`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2164">Original source, line 2164</a>

Enclosing declaration: [Py\_INCREF](Ball.cpp.md#s-81a886c62b244c5bc4437b0e)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-37f10ea249d78cab8cc4ca7c"></a>

## Py\_None

**macro\_use** · `s-37f10ea249d78cab8cc4ca7c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2165">Original source, line 2165</a>

Enclosing declaration: [Ball::PyAddMiniCapsule](Ball.cpp.md#s-8167508684394bd2fcacde2f)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-cc7051f6915faf4247ec11ff"></a>

## Ball::PyAddMiniBox

**method** · `s-cc7051f6915faf4247ec11ff`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2168">Original source, line 2168</a>

```cpp
PyObject* Ball::PyAddMiniBox(PyObject* args)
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

<a id="s-3f1502717a1eb89ae51eeb0f"></a>

## args

**parameter** · `s-3f1502717a1eb89ae51eeb0f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2168">Original source, line 2168</a>

Enclosing declaration: [Ball::PyAddMiniBox](Ball.cpp.md#s-cc7051f6915faf4247ec11ff)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-b12f5ba69e434bb62a6c0801"></a>

## c0

**local** · `s-b12f5ba69e434bb62a6c0801`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2170">Original source, line 2170</a>

Enclosing declaration: [Ball::PyAddMiniBox](Ball.cpp.md#s-cc7051f6915faf4247ec11ff)

```cpp
double c0, c1, c2, x0, x1, x2, y0, y1, y2, z0, z1, z2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-ba55a29577ea6e7039946f83"></a>

## c1

**local** · `s-ba55a29577ea6e7039946f83`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2170">Original source, line 2170</a>

Enclosing declaration: [Ball::PyAddMiniBox](Ball.cpp.md#s-cc7051f6915faf4247ec11ff)

```cpp
double c0, c1, c2, x0, x1, x2, y0, y1, y2, z0, z1, z2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-6d61aacb52363424bdcfc113"></a>

## c2

**local** · `s-6d61aacb52363424bdcfc113`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2170">Original source, line 2170</a>

Enclosing declaration: [Ball::PyAddMiniBox](Ball.cpp.md#s-cc7051f6915faf4247ec11ff)

```cpp
double c0, c1, c2, x0, x1, x2, y0, y1, y2, z0, z1, z2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-a6e3c6a9b490d17e955861d4"></a>

## x0

**local** · `s-a6e3c6a9b490d17e955861d4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2170">Original source, line 2170</a>

Enclosing declaration: [Ball::PyAddMiniBox](Ball.cpp.md#s-cc7051f6915faf4247ec11ff)

```cpp
double c0, c1, c2, x0, x1, x2, y0, y1, y2, z0, z1, z2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-ed134eb435bf1b02dd20007a"></a>

## x1

**local** · `s-ed134eb435bf1b02dd20007a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2170">Original source, line 2170</a>

Enclosing declaration: [Ball::PyAddMiniBox](Ball.cpp.md#s-cc7051f6915faf4247ec11ff)

```cpp
double c0, c1, c2, x0, x1, x2, y0, y1, y2, z0, z1, z2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-7b0c9644e93d88e20b272493"></a>

## x2

**local** · `s-7b0c9644e93d88e20b272493`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2170">Original source, line 2170</a>

Enclosing declaration: [Ball::PyAddMiniBox](Ball.cpp.md#s-cc7051f6915faf4247ec11ff)

```cpp
double c0, c1, c2, x0, x1, x2, y0, y1, y2, z0, z1, z2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-a448632478b312f279a25419"></a>

## y0

**local** · `s-a448632478b312f279a25419`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2170">Original source, line 2170</a>

Enclosing declaration: [Ball::PyAddMiniBox](Ball.cpp.md#s-cc7051f6915faf4247ec11ff)

```cpp
double c0, c1, c2, x0, x1, x2, y0, y1, y2, z0, z1, z2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-f7a58652669bc345323945bd"></a>

## y1

**local** · `s-f7a58652669bc345323945bd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2170">Original source, line 2170</a>

Enclosing declaration: [Ball::PyAddMiniBox](Ball.cpp.md#s-cc7051f6915faf4247ec11ff)

```cpp
double c0, c1, c2, x0, x1, x2, y0, y1, y2, z0, z1, z2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-cdcf013b92bdea8acb6ba4e8"></a>

## y2

**local** · `s-cdcf013b92bdea8acb6ba4e8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2170">Original source, line 2170</a>

Enclosing declaration: [Ball::PyAddMiniBox](Ball.cpp.md#s-cc7051f6915faf4247ec11ff)

```cpp
double c0, c1, c2, x0, x1, x2, y0, y1, y2, z0, z1, z2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-5df72d9aa0f8863d93660277"></a>

## z0

**local** · `s-5df72d9aa0f8863d93660277`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2170">Original source, line 2170</a>

Enclosing declaration: [Ball::PyAddMiniBox](Ball.cpp.md#s-cc7051f6915faf4247ec11ff)

```cpp
double c0, c1, c2, x0, x1, x2, y0, y1, y2, z0, z1, z2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-6cc2ba3ca755c99758fc4855"></a>

## z1

**local** · `s-6cc2ba3ca755c99758fc4855`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2170">Original source, line 2170</a>

Enclosing declaration: [Ball::PyAddMiniBox](Ball.cpp.md#s-cc7051f6915faf4247ec11ff)

```cpp
double c0, c1, c2, x0, x1, x2, y0, y1, y2, z0, z1, z2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-9dc313a230c75db61094eced"></a>

## z2

**local** · `s-9dc313a230c75db61094eced`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2170">Original source, line 2170</a>

Enclosing declaration: [Ball::PyAddMiniBox](Ball.cpp.md#s-cc7051f6915faf4247ec11ff)

```cpp
double c0, c1, c2, x0, x1, x2, y0, y1, y2, z0, z1, z2;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-7ec6863cd9b46cce3d66de71"></a>

## Py\_INCREF

**macro\_use** · `s-7ec6863cd9b46cce3d66de71`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2186">Original source, line 2186</a>

Enclosing declaration: [Ball::PyAddMiniBox](Ball.cpp.md#s-cc7051f6915faf4247ec11ff)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-ddea02a37634034a051751cc"></a>

## Py\_None

**macro\_use** · `s-ddea02a37634034a051751cc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2186">Original source, line 2186</a>

Enclosing declaration: [Py\_INCREF](Ball.cpp.md#s-7ec6863cd9b46cce3d66de71)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-7af2f35049325eeba50247e8"></a>

## Py\_None

**macro\_use** · `s-7af2f35049325eeba50247e8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2187">Original source, line 2187</a>

Enclosing declaration: [Ball::PyAddMiniBox](Ball.cpp.md#s-cc7051f6915faf4247ec11ff)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-97b85575b1a1a09d56fc5832"></a>

## Ball::GetRotatedVector

**method** · `s-97b85575b1a1a09d56fc5832`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2191">Original source, line 2191</a>

```cpp
void Ball::GetRotatedVector(Vector3& vec)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "vec",
      "spelling": "Vector3& vec",
      "type": "Vector3&"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-713a11cccc6a3bb88979204d"></a>

## vec

**parameter** · `s-713a11cccc6a3bb88979204d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2191">Original source, line 2191</a>

Enclosing declaration: [Ball::GetRotatedVector](Ball.cpp.md#s-97b85575b1a1a09d56fc5832)

```cpp
Vector3& vec
```

```json
{
  "type": "Vector3"
}
```

<a id="s-81a3152f7e124785fecb2166"></a>

## mat

**local** · `s-81a3152f7e124785fecb2166`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2195">Original source, line 2195</a>

Enclosing declaration: [Ball::GetRotatedVector](Ball.cpp.md#s-97b85575b1a1a09d56fc5832)

```cpp
const auto mat = RotationMatrix( mNewRot );
```

```json
{
  "initializer": "RotationMatrix( mNewRot )",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-2e6880f5aa47c7f8f7eeab44"></a>

## mat

**local** · `s-2e6880f5aa47c7f8f7eeab44`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2200">Original source, line 2200</a>

Enclosing declaration: [Ball::GetRotatedVector](Ball.cpp.md#s-97b85575b1a1a09d56fc5832)

```cpp
const auto mat = RotationMatrix( RotationQuaternion( float( mNewYaw ), float( mNewPitch ), float( mNewRoll ) ) );
```

```json
{
  "initializer": "RotationMatrix( RotationQuaternion( float( mNewYaw ), float( mNewPitch ), float( mNewRoll ) ) )",
  "qualifiers": [
    "const"
  ],
  "role": "declaration",
  "type": "auto"
}
```

<a id="s-378466a4d0beff2bad824235"></a>

## Ball::PyGetRotatedVector

**method** · `s-378466a4d0beff2bad824235`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2208">Original source, line 2208</a>

```cpp
PyObject* Ball::PyGetRotatedVector(PyObject* args)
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

```text
//---------------------------------------------------------------------------------------
```

```text
// GetAtVector
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-2dd129ef1f19c4b5d5b01a5a"></a>

## args

**parameter** · `s-2dd129ef1f19c4b5d5b01a5a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2208">Original source, line 2208</a>

Enclosing declaration: [Ball::PyGetRotatedVector](Ball.cpp.md#s-378466a4d0beff2bad824235)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-01700f42497eb23d49454f06"></a>

## list

**local** · `s-01700f42497eb23d49454f06`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2210">Original source, line 2210</a>

Enclosing declaration: [Ball::PyGetRotatedVector](Ball.cpp.md#s-378466a4d0beff2bad824235)

```cpp
PyObject *list;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-81cbfc0845a9078777ad0f0a"></a>

## vec

**local** · `s-81cbfc0845a9078777ad0f0a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2214">Original source, line 2214</a>

Enclosing declaration: [Ball::PyGetRotatedVector](Ball.cpp.md#s-378466a4d0beff2bad824235)

```cpp
Vector3 vec;
```

```json
{
  "role": "declaration",
  "type": "Vector3"
}
```

<a id="s-75880185cd9d10a3aa21b6e1"></a>

## i

**local** · `s-75880185cd9d10a3aa21b6e1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2216">Original source, line 2216</a>

Enclosing declaration: [Ball::PyGetRotatedVector](Ball.cpp.md#s-378466a4d0beff2bad824235)

```cpp
int i;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-1a928a4b26625e5c8bab7b83"></a>

## val

**local** · `s-1a928a4b26625e5c8bab7b83`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2217">Original source, line 2217</a>

Enclosing declaration: [Ball::PyGetRotatedVector](Ball.cpp.md#s-378466a4d0beff2bad824235)

```cpp
PyObject *val;
```

```json
{
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-79c0fa692f3009d0030e1e85"></a>

## CCP\_LOGERR\_CH

**macro\_use** · `s-79c0fa692f3009d0030e1e85`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2223">Original source, line 2223</a>

Enclosing declaration: [Ball::PyGetRotatedVector](Ball.cpp.md#s-378466a4d0beff2bad824235)

```cpp
CCP_LOGERR_CH( s_ch,"GetRotatedVector: Illegal parameters")
```

```json
{
  "arguments": [
    "s_ch",
    "\"GetRotatedVector: Illegal parameters\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-bd4bb7c9dc6c2e947c92a2ac"></a>

## PyFloat\_AS\_DOUBLE

**macro\_use** · `s-bd4bb7c9dc6c2e947c92a2ac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2227">Original source, line 2227</a>

Enclosing declaration: [Ball::PyGetRotatedVector](Ball.cpp.md#s-378466a4d0beff2bad824235)

```cpp
PyFloat_AS_DOUBLE(val)
```

```json
{
  "arguments": [
    "val"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-ef142ce107c8020b9dfb9919"></a>

## PyList\_SET\_ITEM

**macro\_use** · `s-ef142ce107c8020b9dfb9919`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2232">Original source, line 2232</a>

Enclosing declaration: [Ball::PyGetRotatedVector](Ball.cpp.md#s-378466a4d0beff2bad824235)

```cpp
PyList_SET_ITEM(list, 0, PyFloat_FromDouble(vec[0]))
```

```json
{
  "arguments": [
    "list",
    "0",
    "PyFloat_FromDouble(vec[0])"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-4327c80e1f408f7d6abe96d1"></a>

## PyList\_SET\_ITEM

**macro\_use** · `s-4327c80e1f408f7d6abe96d1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2233">Original source, line 2233</a>

Enclosing declaration: [Ball::PyGetRotatedVector](Ball.cpp.md#s-378466a4d0beff2bad824235)

```cpp
PyList_SET_ITEM(list, 1, PyFloat_FromDouble(vec[1]))
```

```json
{
  "arguments": [
    "list",
    "1",
    "PyFloat_FromDouble(vec[1])"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-87d5349278f8eb03d56efe40"></a>

## PyList\_SET\_ITEM

**macro\_use** · `s-87d5349278f8eb03d56efe40`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2234">Original source, line 2234</a>

Enclosing declaration: [Ball::PyGetRotatedVector](Ball.cpp.md#s-378466a4d0beff2bad824235)

```cpp
PyList_SET_ITEM(list, 2, PyFloat_FromDouble(vec[2]))
```

```json
{
  "arguments": [
    "list",
    "2",
    "PyFloat_FromDouble(vec[2])"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-026bfc91ccca7870d2a2f8d3"></a>

## Py\_INCREF

**macro\_use** · `s-026bfc91ccca7870d2a2f8d3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2236">Original source, line 2236</a>

Enclosing declaration: [Ball::PyGetRotatedVector](Ball.cpp.md#s-378466a4d0beff2bad824235)

```cpp
Py_INCREF(list)
```

```json
{
  "arguments": [
    "list"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-a77a1607eb262cf4948a2f7f"></a>

## Ball::PyAddProximitySensor

**method** · `s-a77a1607eb262cf4948a2f7f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2243">Original source, line 2243</a>

```cpp
PyObject* Ball::PyAddProximitySensor(
    PyObject* args
    )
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

```text
//---------------------------------------------------------------------------------------
```

```text
// Ball::PyAddProximitySensor
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-aa6f6f4d054690a7890dfa95"></a>

## args

**parameter** · `s-aa6f6f4d054690a7890dfa95`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2244">Original source, line 2244</a>

Enclosing declaration: [Ball::PyAddProximitySensor](Ball.cpp.md#s-a77a1607eb262cf4948a2f7f)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-998e024d6163d4769155e397"></a>

## range

**local** · `s-998e024d6163d4769155e397`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2247">Original source, line 2247</a>

Enclosing declaration: [Ball::PyAddProximitySensor](Ball.cpp.md#s-a77a1607eb262cf4948a2f7f)

```cpp
float range;
```

```json
{
  "role": "declaration",
  "type": "float"
}
```

<a id="s-af08fa73f31ceb23c7b2e335"></a>

## period

**local** · `s-af08fa73f31ceb23c7b2e335`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2248">Original source, line 2248</a>

Enclosing declaration: [Ball::PyAddProximitySensor](Ball.cpp.md#s-a77a1607eb262cf4948a2f7f)

```cpp
double period = 2.0;
```

```json
{
  "initializer": "2.0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-16e5dd54577a307926da69c3"></a>

## shuffle

**local** · `s-16e5dd54577a307926da69c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2249">Original source, line 2249</a>

Enclosing declaration: [Ball::PyAddProximitySensor](Ball.cpp.md#s-a77a1607eb262cf4948a2f7f)

```cpp
int shuffle = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-bff9248881cb7292578f6dfe"></a>

## onlyInteractives

**local** · `s-bff9248881cb7292578f6dfe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2250">Original source, line 2250</a>

Enclosing declaration: [Ball::PyAddProximitySensor](Ball.cpp.md#s-a77a1607eb262cf4948a2f7f)

```cpp
char onlyInteractives = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "char"
}
```

<a id="s-5610e415f14dea72f05635c1"></a>

## Py\_INCREF

**macro\_use** · `s-5610e415f14dea72f05635c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2262">Original source, line 2262</a>

Enclosing declaration: [Ball::PyAddProximitySensor](Ball.cpp.md#s-a77a1607eb262cf4948a2f7f)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-0f376e12dadee1d91c0f999a"></a>

## Py\_None

**macro\_use** · `s-0f376e12dadee1d91c0f999a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2262">Original source, line 2262</a>

Enclosing declaration: [Py\_INCREF](Ball.cpp.md#s-5610e415f14dea72f05635c1)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-01f35b0c7183a2bf863451a0"></a>

## Py\_None

**macro\_use** · `s-01f35b0c7183a2bf863451a0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2263">Original source, line 2263</a>

Enclosing declaration: [Ball::PyAddProximitySensor](Ball.cpp.md#s-a77a1607eb262cf4948a2f7f)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-2ed570cc501405c175eb502e"></a>

## Ball::PyReserveFormationSlot

**method** · `s-2ed570cc501405c175eb502e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2266">Original source, line 2266</a>

```cpp
PyObject* Ball::PyReserveFormationSlot(
    PyObject* args
    )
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

<a id="s-16d1b790c3796da2ae678ba7"></a>

## args

**parameter** · `s-16d1b790c3796da2ae678ba7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2267">Original source, line 2267</a>

Enclosing declaration: [Ball::PyReserveFormationSlot](Ball.cpp.md#s-2ed570cc501405c175eb502e)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-7ac74f890411fa52828d2c30"></a>

## slot

**local** · `s-7ac74f890411fa52828d2c30`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2270">Original source, line 2270</a>

Enclosing declaration: [Ball::PyReserveFormationSlot](Ball.cpp.md#s-2ed570cc501405c175eb502e)

```cpp
char slot = ReserveFormationSlot();
```

```json
{
  "initializer": "ReserveFormationSlot()",
  "role": "declaration",
  "type": "char"
}
```

<a id="s-95ba93f1e889da87b8437b34"></a>

## Ball::ReserveFormationSlot

**method** · `s-95ba93f1e889da87b8437b34`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2275">Original source, line 2275</a>

```cpp
char Ball::ReserveFormationSlot()
```

```json
{
  "role": "definition",
  "type": "char"
}
```

<a id="s-3e1c07f7db99cac6d4b8a3e2"></a>

## numberOfSlots

**local** · `s-3e1c07f7db99cac6d4b8a3e2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2286">Original source, line 2286</a>

Enclosing declaration: [Ball::ReserveFormationSlot](Ball.cpp.md#s-95ba93f1e889da87b8437b34)

```cpp
size_t numberOfSlots = mPark->mFormations[mFormationID].size();
```

```json
{
  "initializer": "mPark->mFormations[mFormationID].size()",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-cbb05a5d44e04714307820ac"></a>

## slot

**local** · `s-cbb05a5d44e04714307820ac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2291">Original source, line 2291</a>

Enclosing declaration: [Ball::ReserveFormationSlot](Ball.cpp.md#s-95ba93f1e889da87b8437b34)

```cpp
char slot = -1;
```

```json
{
  "initializer": "-1",
  "role": "declaration",
  "type": "char"
}
```

<a id="s-e463512d5f4af260e942e2c1"></a>

## i

**local** · `s-e463512d5f4af260e942e2c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2292">Original source, line 2292</a>

Enclosing declaration: [Ball::ReserveFormationSlot](Ball.cpp.md#s-95ba93f1e889da87b8437b34)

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

<a id="s-ef459ffc5640393f969e554b"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-ef459ffc5640393f969e554b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2303">Original source, line 2303</a>

Enclosing declaration: [Ball::ReserveFormationSlot](Ball.cpp.md#s-95ba93f1e889da87b8437b34)

```cpp
CCP_LOG_CH( s_ch, "[%d] Reserving formation slot %d in ball %I64d", mPark->mCurrentTime, slot, mId)
```

```json
{
  "arguments": [
    "s_ch",
    "\"[%d] Reserving formation slot %d in ball %I64d\"",
    "mPark->mCurrentTime",
    "slot",
    "mId"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-68db74333bc35c4b9c63486b"></a>

## Ball::PyFreeFormationSlot

**method** · `s-68db74333bc35c4b9c63486b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2308">Original source, line 2308</a>

```cpp
PyObject* Ball::PyFreeFormationSlot(
    PyObject* args
    )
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

<a id="s-19204fc3fe34e1f58dcb3984"></a>

## args

**parameter** · `s-19204fc3fe34e1f58dcb3984`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2309">Original source, line 2309</a>

Enclosing declaration: [Ball::PyFreeFormationSlot](Ball.cpp.md#s-68db74333bc35c4b9c63486b)

```cpp
PyObject* args
```

```json
{
  "type": "PyObject"
}
```

<a id="s-518f40c2bb91a76c65da10d2"></a>

## slot

**local** · `s-518f40c2bb91a76c65da10d2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2312">Original source, line 2312</a>

Enclosing declaration: [Ball::PyFreeFormationSlot](Ball.cpp.md#s-68db74333bc35c4b9c63486b)

```cpp
int slot;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-469d6dac4e8f83daa34f6712"></a>

## Py\_INCREF

**macro\_use** · `s-469d6dac4e8f83daa34f6712`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2321">Original source, line 2321</a>

Enclosing declaration: [Ball::PyFreeFormationSlot](Ball.cpp.md#s-68db74333bc35c4b9c63486b)

```cpp
Py_INCREF(Py_None)
```

```json
{
  "arguments": [
    "Py_None"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-52a2966884443814eeee63c0"></a>

## Py\_None

**macro\_use** · `s-52a2966884443814eeee63c0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2321">Original source, line 2321</a>

Enclosing declaration: [Py\_INCREF](Ball.cpp.md#s-469d6dac4e8f83daa34f6712)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-182361ee002508895e070388"></a>

## Py\_None

**macro\_use** · `s-182361ee002508895e070388`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2322">Original source, line 2322</a>

Enclosing declaration: [Ball::PyFreeFormationSlot](Ball.cpp.md#s-68db74333bc35c4b9c63486b)

```cpp
Py_None
```

```json
{
  "resolution": "external_candidate"
}
```

<a id="s-24c38b39c81caf36c2bc303f"></a>

## Ball::FreeFormationSlot

**method** · `s-24c38b39c81caf36c2bc303f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2324">Original source, line 2324</a>

```cpp
void Ball::FreeFormationSlot(size_t slot)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "slot",
      "spelling": "size_t slot",
      "type": "size_t"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-0d765f428c50740079a083f9"></a>

## slot

**parameter** · `s-0d765f428c50740079a083f9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2324">Original source, line 2324</a>

Enclosing declaration: [Ball::FreeFormationSlot](Ball.cpp.md#s-24c38b39c81caf36c2bc303f)

```cpp
size_t slot
```

```json
{
  "type": "size_t"
}
```

<a id="s-17830916e92050459546763f"></a>

## numberOfSlots

**local** · `s-17830916e92050459546763f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2341">Original source, line 2341</a>

Enclosing declaration: [Ball::FreeFormationSlot](Ball.cpp.md#s-24c38b39c81caf36c2bc303f)

```cpp
size_t numberOfSlots = mPark->mFormations[mFormationID].size();
```

```json
{
  "initializer": "mPark->mFormations[mFormationID].size()",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-fdbf54dc1914251a05fc8b29"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-fdbf54dc1914251a05fc8b29`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2348">Original source, line 2348</a>

Enclosing declaration: [Ball::FreeFormationSlot](Ball.cpp.md#s-24c38b39c81caf36c2bc303f)

```cpp
CCP_LOG_CH( s_ch, "[%d] Freeing formation slot %d in ball %I64d", mPark->mCurrentTime, slot, mId)
```

```json
{
  "arguments": [
    "s_ch",
    "\"[%d] Freeing formation slot %d in ball %I64d\"",
    "mPark->mCurrentTime",
    "slot",
    "mId"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-fd779a8a671d52c51af71012"></a>

## Ball::InsertInBoxes

**method** · `s-fd779a8a671d52c51af71012`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2354">Original source, line 2354</a>

```cpp
void Ball::InsertInBoxes(Box* box1, Box* top, long newBubbleId)
```

```json
{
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
  "role": "definition",
  "type": "void"
}
```

<a id="s-b89c73be380707d60b6bccd1"></a>

## box1

**parameter** · `s-b89c73be380707d60b6bccd1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2354">Original source, line 2354</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
Box* box1
```

```json
{
  "type": "Box"
}
```

<a id="s-74a25c0693e46eab6b18b421"></a>

## top

**parameter** · `s-74a25c0693e46eab6b18b421`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2354">Original source, line 2354</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
Box* top
```

```json
{
  "type": "Box"
}
```

<a id="s-545e3a8745bb5c4c1f640e1d"></a>

## newBubbleId

**parameter** · `s-545e3a8745bb5c4c1f640e1d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2354">Original source, line 2354</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
long newBubbleId
```

```json
{
  "type": "long"
}
```

<a id="s-f150f85e59b71486fa34c4ca"></a>

## q

**local** · `s-f150f85e59b71486fa34c4ca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2356">Original source, line 2356</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
int q;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

<a id="s-06c23e9d2cef3a4c1d5de482"></a>

## mod

**local** · `s-06c23e9d2cef3a4c1d5de482`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2357">Original source, line 2357</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
short mod[3];
```

```json
{
  "role": "declaration",
  "type": "short"
}
```

<a id="s-69e66b3644a4030a5490b0a8"></a>

## inflatedRadius

**local** · `s-69e66b3644a4030a5490b0a8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2359">Original source, line 2359</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
double inflatedRadius = GetInflatedRadius(mPark->dt);
```

```json
{
  "initializer": "GetInflatedRadius(mPark->dt)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-1d59f24c9845cb31bb4e4084"></a>

## box2

**local** · `s-1d59f24c9845cb31bb4e4084`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2360">Original source, line 2360</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
Box *box2;
```

```json
{
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-62f066ed5c52c43ca7ab67a7"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-62f066ed5c52c43ca7ab67a7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2383">Original source, line 2383</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
CCP_LOGWARN_CH( s_ch,"[%d] Old box is: %d - New box is: %d", mPark->mCurrentTime, mMyBox, box1)
```

```json
{
  "arguments": [
    "s_ch",
    "\"[%d] Old box is: %d - New box is: %d\"",
    "mPark->mCurrentTime",
    "mMyBox",
    "box1"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-9c1a9a6c6960b33a274b8ea7"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-9c1a9a6c6960b33a274b8ea7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2385">Original source, line 2385</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
CCP_LOGWARN_CH( s_ch,"[%d] Mod state: [(%d,%d),(%d,%d),(%d,%d)]", mPark->mCurrentTime, mod[0], mod[0],mod[1], mod[1],mod[2], mod[2])
```

```json
{
  "arguments": [
    "s_ch",
    "\"[%d] Mod state: [(%d,%d),(%d,%d),(%d,%d)]\"",
    "mPark->mCurrentTime",
    "mod[0]",
    "mod[0]",
    "mod[1]",
    "mod[1]",
    "mod[2]",
    "mod[2]"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-f75276d6a61dfceae16859f0"></a>

## CCP\_LOGWARN\_CH

**macro\_use** · `s-f75276d6a61dfceae16859f0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2393">Original source, line 2393</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
CCP_LOGWARN_CH( s_ch,"[%d] Skipping stuff as they are the same", mPark->mCurrentTime)
```

```json
{
  "arguments": [
    "s_ch",
    "\"[%d] Skipping stuff as they are the same\"",
    "mPark->mCurrentTime"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-e1da183d710292fb50fcf7a0"></a>

## ix

**local** · `s-e1da183d710292fb50fcf7a0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2415">Original source, line 2415</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
int64_t ix,iy,iz;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-cd42967ad481953b99c599f6"></a>

## iy

**local** · `s-cd42967ad481953b99c599f6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2415">Original source, line 2415</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
int64_t ix,iy,iz;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-e445719a8be0e97329c26766"></a>

## iz

**local** · `s-e445719a8be0e97329c26766`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2415">Original source, line 2415</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
int64_t ix,iy,iz;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-e38007a62ccc89e78f9623a7"></a>

## level

**local** · `s-e38007a62ccc89e78f9623a7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2420">Original source, line 2420</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
long level = box1->mLevel;
```

```json
{
  "initializer": "box1->mLevel",
  "role": "declaration",
  "type": "long"
}
```

<a id="s-4c5da88eeb20c55196fe1f5c"></a>

## x

**local** · `s-4c5da88eeb20c55196fe1f5c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2445">Original source, line 2445</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
int x, y, z;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

```text
// If the ball diameter is larger than the top-level box width, then the ball probably overlaps
```

```text
// adjacent boxes in both positive and negative directions on each axis.
```

```text
// (One example of this is the sentry-gun sensors around stations, which have approx 300km diameter.
```

```text
// compared to the top-level grid size of 245km)
```

```text
// This assumption is always valid for stations and stargates for example, because they are always
```

```text
// placed at the centre of a box.
```

```text
// Rather than handling this in a complex way, simply insert the ball to ALL adjacent boxes
```

<a id="s-a9e0416621bab2dce2cf7cb3"></a>

## y

**local** · `s-a9e0416621bab2dce2cf7cb3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2445">Original source, line 2445</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
int x, y, z;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

```text
// If the ball diameter is larger than the top-level box width, then the ball probably overlaps
```

```text
// adjacent boxes in both positive and negative directions on each axis.
```

```text
// (One example of this is the sentry-gun sensors around stations, which have approx 300km diameter.
```

```text
// compared to the top-level grid size of 245km)
```

```text
// This assumption is always valid for stations and stargates for example, because they are always
```

```text
// placed at the centre of a box.
```

```text
// Rather than handling this in a complex way, simply insert the ball to ALL adjacent boxes
```

<a id="s-cdecb84debfcfe84f1167c1d"></a>

## z

**local** · `s-cdecb84debfcfe84f1167c1d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2445">Original source, line 2445</a>

Enclosing declaration: [Ball::InsertInBoxes](Ball.cpp.md#s-fd779a8a671d52c51af71012)

```cpp
int x, y, z;
```

```json
{
  "role": "declaration",
  "type": "int"
}
```

```text
// If the ball diameter is larger than the top-level box width, then the ball probably overlaps
```

```text
// adjacent boxes in both positive and negative directions on each axis.
```

```text
// (One example of this is the sentry-gun sensors around stations, which have approx 300km diameter.
```

```text
// compared to the top-level grid size of 245km)
```

```text
// This assumption is always valid for stations and stargates for example, because they are always
```

```text
// placed at the centre of a box.
```

```text
// Rather than handling this in a complex way, simply insert the ball to ALL adjacent boxes
```

<a id="s-ce63e6d2204e50fc8beacc7f"></a>

## BallSortComparer::operator \(\)

**operator** · `s-ce63e6d2204e50fc8beacc7f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2528">Original source, line 2528</a>

```cpp
bool BallSortComparer::operator () (const Ball* x, const Ball* y) const
```

```json
{
  "callable_suffix": "const",
  "parameters": [
    {
      "default": "",
      "name": "x",
      "spelling": "const Ball* x",
      "type": "const Ball*"
    },
    {
      "default": "",
      "name": "y",
      "spelling": "const Ball* y",
      "type": "const Ball*"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-7991f874ae65338b53abb85d"></a>

## x

**parameter** · `s-7991f874ae65338b53abb85d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2528">Original source, line 2528</a>

Enclosing declaration: [BallSortComparer::operator \(\)](Ball.cpp.md#s-ce63e6d2204e50fc8beacc7f)

```cpp
const Ball* x
```

```json
{
  "type": "Ball"
}
```

<a id="s-765d52f0c5c0057035ce0716"></a>

## y

**parameter** · `s-765d52f0c5c0057035ce0716`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Ball.cpp#L2528">Original source, line 2528</a>

Enclosing declaration: [BallSortComparer::operator \(\)](Ball.cpp.md#s-ce63e6d2204e50fc8beacc7f)

```cpp
const Ball* y
```

```json
{
  "type": "Ball"
}
```
