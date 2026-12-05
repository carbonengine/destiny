# src/Partitionable.cpp

Source SHA-256: `39190aeb458e8bea2aae4ea09d53b9f251338bbf738b116d0538ae6c4dc93fea`

[Catalog](../../index.md)

<a id="s-aad5c7fcbf2b76d72b56baa7"></a>

## "StdAfx.h"

**include** · `s-aad5c7fcbf2b76d72b56baa7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-520aa992e57e0564293c1330"></a>

## "Partitionable.h"

**include** · `s-520aa992e57e0564293c1330`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.cpp#L4">Original source, line 4</a>

```cpp
#include "Partitionable.h"
```

<a id="s-661e773a13ebbe4cd5e5ec44"></a>

## Partitionable::Partitionable

**constructor** · `s-661e773a13ebbe4cd5e5ec44`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partitionable.cpp#L6">Original source, line 6</a>

```cpp
Partitionable::Partitionable():
	mId(0),
	mMyBox(nullptr),
	mPark(nullptr),
	mHandled(false),
	mNewBubble(-1),
	mOldBubble(-1),
	isInteractive(false),
	mEffectStamp(0),
	isMoribund(false)
```

```json
{
  "role": "definition"
}
```
