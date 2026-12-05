# src/CollisionStructures.cpp

Source SHA-256: `3393b69d26ba10ae1411d49739d3af02b4c92bccbc9a4cd2df7fe915dd847200`

[Catalog](../../index.md)

<a id="s-ad387c9d24afecde2168c04e"></a>

## "CollisionStructures.h"

**include** · `s-ad387c9d24afecde2168c04e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.cpp#L3">Original source, line 3</a>

```cpp
#include "CollisionStructures.h"
```

```text
// Copyright © 2023 CCP ehf.
```

<a id="s-4d7de68f9c38c89e8a36a364"></a>

## CollisionItem::CollisionItem

**constructor** · `s-4d7de68f9c38c89e8a36a364`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.cpp#L6">Original source, line 6</a>

```cpp
CollisionItem::CollisionItem() :
	timeOfImpact( -1.0 ),
	collider( nullptr ),
	mbIndex1( -2 ),
	mbIndex2( -2 ),
	impact( nullptr )
```

```json
{
  "role": "definition"
}
```

<a id="s-7edfa2b18af892562939e8ba"></a>

## BallLocation::BallLocation

**constructor** · `s-7edfa2b18af892562939e8ba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/CollisionStructures.cpp#L15">Original source, line 15</a>

```cpp
BallLocation::BallLocation() :
	time( -1.0 ),
	collider( -1 )
```

```json
{
  "role": "definition"
}
```
