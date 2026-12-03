# src/Triangle.cpp

Source SHA-256: `2c64bc0eb39abbc4b9f397174b15ba3828684593b8138a3befeb3c7405cf4809`

[Catalog](../../index.md)

<a id="s-5459bccfc91198361f4cd017"></a>

## "StdAfx.h"

**include** · `s-5459bccfc91198361f4cd017`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2015 CCP ehf.
```

<a id="s-8ee9cf79d1b4676a4f47eae8"></a>

## "Triangle.h"

**include** · `s-8ee9cf79d1b4676a4f47eae8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L4">Original source, line 4</a>

```cpp
#include "Triangle.h"
```

<a id="s-8597eedae26bc0bc176a265c"></a>

## Triangle::Triangle

**constructor** · `s-8597eedae26bc0bc176a265c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L7">Original source, line 7</a>

```cpp
Triangle::Triangle(Vector3d a, Vector3d b, Vector3d c)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "a",
      "spelling": "Vector3d a",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "b",
      "spelling": "Vector3d b",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "c",
      "spelling": "Vector3d c",
      "type": "Vector3d"
    }
  ],
  "role": "definition"
}
```

<a id="s-b7ae276aaa17cebea226558a"></a>

## a

**parameter** · `s-b7ae276aaa17cebea226558a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L7">Original source, line 7</a>

Enclosing declaration: [Triangle::Triangle](Triangle.cpp.md#s-8597eedae26bc0bc176a265c)

```cpp
Vector3d a
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-8dc243c24cd6cd48309eb70c"></a>

## b

**parameter** · `s-8dc243c24cd6cd48309eb70c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L7">Original source, line 7</a>

Enclosing declaration: [Triangle::Triangle](Triangle.cpp.md#s-8597eedae26bc0bc176a265c)

```cpp
Vector3d b
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-9b223b85580ba81b6df4fd69"></a>

## c

**parameter** · `s-9b223b85580ba81b6df4fd69`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L7">Original source, line 7</a>

Enclosing declaration: [Triangle::Triangle](Triangle.cpp.md#s-8597eedae26bc0bc176a265c)

```cpp
Vector3d c
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-a165fa975ddb0d99ff8c8613"></a>

## Triangle::GetNormal

**method** · `s-a165fa975ddb0d99ff8c8613`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L14">Original source, line 14</a>

```cpp
Vector3d Triangle::GetNormal()
```

```json
{
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-8c55dd54fa60324d553a3c19"></a>

## ab

**local** · `s-8c55dd54fa60324d553a3c19`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L16">Original source, line 16</a>

Enclosing declaration: [Triangle::GetNormal](Triangle.cpp.md#s-a165fa975ddb0d99ff8c8613)

```cpp
Vector3d ab = b - a;
```

```json
{
  "initializer": "b - a",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-da63b52ed42225b9e8bd504a"></a>

## ac

**local** · `s-da63b52ed42225b9e8bd504a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L17">Original source, line 17</a>

Enclosing declaration: [Triangle::GetNormal](Triangle.cpp.md#s-a165fa975ddb0d99ff8c8613)

```cpp
Vector3d ac = c - a;
```

```json
{
  "initializer": "c - a",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-fe5ab26563615cdda40a84a9"></a>

## Triangle::GetClosestPoint

**method** · `s-fe5ab26563615cdda40a84a9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L22">Original source, line 22</a>

```cpp
Vector3d Triangle::GetClosestPoint(Vector3d p)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "p",
      "spelling": "Vector3d p",
      "type": "Vector3d"
    }
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-c0fc9a35fd36d226231f39e5"></a>

## p

**parameter** · `s-c0fc9a35fd36d226231f39e5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L22">Original source, line 22</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
Vector3d p
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-a0ffad130b5e9dd4fa8801ec"></a>

## ab

**local** · `s-a0ffad130b5e9dd4fa8801ec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L24">Original source, line 24</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
Vector3d ab = b - a;
```

```json
{
  "initializer": "b - a",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-6a5eebc1dd916a0704e85fa7"></a>

## ac

**local** · `s-6a5eebc1dd916a0704e85fa7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L25">Original source, line 25</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
Vector3d ac = c - a;
```

```json
{
  "initializer": "c - a",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-12106d75473d3456b61ad449"></a>

## ap

**local** · `s-12106d75473d3456b61ad449`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L27">Original source, line 27</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
Vector3d ap = p - a;
```

```json
{
  "initializer": "p - a",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-b660ed656a904b44f9cd5e3f"></a>

## d1

**local** · `s-b660ed656a904b44f9cd5e3f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L28">Original source, line 28</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
double d1 = ab * ap;
```

```json
{
  "initializer": "ab * ap",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-fc8e53771130bed9c70abb8e"></a>

## d2

**local** · `s-fc8e53771130bed9c70abb8e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L29">Original source, line 29</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
double d2 = ac * ap;
```

```json
{
  "initializer": "ac * ap",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-d4ac25fb73f20076dd126501"></a>

## bp

**local** · `s-d4ac25fb73f20076dd126501`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L36">Original source, line 36</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
Vector3d bp = p - b;
```

```json
{
  "initializer": "p - b",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-b2dba3979f82a0e155d5be49"></a>

## d3

**local** · `s-b2dba3979f82a0e155d5be49`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L37">Original source, line 37</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
double d3 = ab * bp;
```

```json
{
  "initializer": "ab * bp",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-30a91ce6d1a649d275c7c670"></a>

## d4

**local** · `s-30a91ce6d1a649d275c7c670`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L38">Original source, line 38</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
double d4 = ac * bp;
```

```json
{
  "initializer": "ac * bp",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-0244cb0dbd015e114243601f"></a>

## vc

**local** · `s-0244cb0dbd015e114243601f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L44">Original source, line 44</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
double vc = d1*d4 - d3*d2;
```

```json
{
  "initializer": "d1*d4 - d3*d2",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-390f01bde70767bc75eed798"></a>

## v

**local** · `s-390f01bde70767bc75eed798`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L47">Original source, line 47</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
double v = d1 / (d1 - d3);
```

```json
{
  "initializer": "d1 / (d1 - d3)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-d23533c962d07bda7c4fd87f"></a>

## cp

**local** · `s-d23533c962d07bda7c4fd87f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L51">Original source, line 51</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
Vector3d cp = p - c;
```

```json
{
  "initializer": "p - c",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-07af3a72fecb502a9a4547ea"></a>

## d5

**local** · `s-07af3a72fecb502a9a4547ea`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L52">Original source, line 52</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
double d5 = ab * cp;
```

```json
{
  "initializer": "ab * cp",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-bf209e2eb223ec371bf51761"></a>

## d6

**local** · `s-bf209e2eb223ec371bf51761`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L53">Original source, line 53</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
double d6 = ac * cp;
```

```json
{
  "initializer": "ac * cp",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-f27ca7bf381941522b05e3d4"></a>

## vb

**local** · `s-f27ca7bf381941522b05e3d4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L59">Original source, line 59</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
double vb = d5*d2 - d1*d6;
```

```json
{
  "initializer": "d5*d2 - d1*d6",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-23ef0bfda76f8ffbfb3fb043"></a>

## w

**local** · `s-23ef0bfda76f8ffbfb3fb043`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L62">Original source, line 62</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
double w = d2 / (d2 - d6);
```

```json
{
  "initializer": "d2 / (d2 - d6)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-db6f621d819d668743ecc477"></a>

## va

**local** · `s-db6f621d819d668743ecc477`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L66">Original source, line 66</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
double va = d3*d6 - d5*d4;
```

```json
{
  "initializer": "d3*d6 - d5*d4",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-cbf7a55f6c15aa4cb9d9cf1f"></a>

## w

**local** · `s-cbf7a55f6c15aa4cb9d9cf1f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L69">Original source, line 69</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
double w = (d4-d3) / ((d4-d3)+(d5-d6));
```

```json
{
  "initializer": "(d4-d3) / ((d4-d3)+(d5-d6))",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-76ac443b7b2c970bf5d5b4a5"></a>

## denom

**local** · `s-76ac443b7b2c970bf5d5b4a5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L73">Original source, line 73</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
double denom = 1.0 / (va+vb+vc);
```

```json
{
  "initializer": "1.0 / (va+vb+vc)",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-1fb29231bd9dff008b988b6b"></a>

## v

**local** · `s-1fb29231bd9dff008b988b6b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L74">Original source, line 74</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
double v = vb * denom;
```

```json
{
  "initializer": "vb * denom",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4a9fd5f6bcb1a110efacff3d"></a>

## w

**local** · `s-4a9fd5f6bcb1a110efacff3d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L75">Original source, line 75</a>

Enclosing declaration: [Triangle::GetClosestPoint](Triangle.cpp.md#s-fe5ab26563615cdda40a84a9)

```cpp
double w = vc * denom;
```

```json
{
  "initializer": "vc * denom",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-0b14c6ccc9b143e04570bea1"></a>

## Triangle::ContainsPoint

**method** · `s-0b14c6ccc9b143e04570bea1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L80">Original source, line 80</a>

```cpp
bool Triangle::ContainsPoint(Vector3d p)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "p",
      "spelling": "Vector3d p",
      "type": "Vector3d"
    }
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-ad4b30089746b05156c089a5"></a>

## p

**parameter** · `s-ad4b30089746b05156c089a5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L80">Original source, line 80</a>

Enclosing declaration: [Triangle::ContainsPoint](Triangle.cpp.md#s-0b14c6ccc9b143e04570bea1)

```cpp
Vector3d p
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-e47c8af4bf627d61777f6d39"></a>

## v0

**local** · `s-e47c8af4bf627d61777f6d39`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L82">Original source, line 82</a>

Enclosing declaration: [Triangle::ContainsPoint](Triangle.cpp.md#s-0b14c6ccc9b143e04570bea1)

```cpp
Vector3d v0 = c - a;
```

```json
{
  "initializer": "c - a",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-40bf8ff1c63ec201a5d6101b"></a>

## v1

**local** · `s-40bf8ff1c63ec201a5d6101b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L83">Original source, line 83</a>

Enclosing declaration: [Triangle::ContainsPoint](Triangle.cpp.md#s-0b14c6ccc9b143e04570bea1)

```cpp
Vector3d v1 = b - a;
```

```json
{
  "initializer": "b - a",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-9d5b2c0f9d4e502da8fc5639"></a>

## v2

**local** · `s-9d5b2c0f9d4e502da8fc5639`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L84">Original source, line 84</a>

Enclosing declaration: [Triangle::ContainsPoint](Triangle.cpp.md#s-0b14c6ccc9b143e04570bea1)

```cpp
Vector3d v2 = p - a;
```

```json
{
  "initializer": "p - a",
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-edf82374b86a080e0f614a6e"></a>

## dot00

**local** · `s-edf82374b86a080e0f614a6e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L86">Original source, line 86</a>

Enclosing declaration: [Triangle::ContainsPoint](Triangle.cpp.md#s-0b14c6ccc9b143e04570bea1)

```cpp
double dot00 = v0 * v0;
```

```json
{
  "initializer": "v0 * v0",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-8cc58f40fb51697cd8692bac"></a>

## dot01

**local** · `s-8cc58f40fb51697cd8692bac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L87">Original source, line 87</a>

Enclosing declaration: [Triangle::ContainsPoint](Triangle.cpp.md#s-0b14c6ccc9b143e04570bea1)

```cpp
double dot01 = v0 * v1;
```

```json
{
  "initializer": "v0 * v1",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-04cb79f50944602f13b2ca93"></a>

## dot02

**local** · `s-04cb79f50944602f13b2ca93`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L88">Original source, line 88</a>

Enclosing declaration: [Triangle::ContainsPoint](Triangle.cpp.md#s-0b14c6ccc9b143e04570bea1)

```cpp
double dot02 = v0 * v2;
```

```json
{
  "initializer": "v0 * v2",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-fd27d2b76231a7a7544e7d94"></a>

## dot11

**local** · `s-fd27d2b76231a7a7544e7d94`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L89">Original source, line 89</a>

Enclosing declaration: [Triangle::ContainsPoint](Triangle.cpp.md#s-0b14c6ccc9b143e04570bea1)

```cpp
double dot11 = v1 * v1;
```

```json
{
  "initializer": "v1 * v1",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-56f2c5c0b20ff79a5b7e4b8f"></a>

## dot12

**local** · `s-56f2c5c0b20ff79a5b7e4b8f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L90">Original source, line 90</a>

Enclosing declaration: [Triangle::ContainsPoint](Triangle.cpp.md#s-0b14c6ccc9b143e04570bea1)

```cpp
double dot12 = v1 * v2;
```

```json
{
  "initializer": "v1 * v2",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-319450752483d98ec44a0d50"></a>

## invDenom

**local** · `s-319450752483d98ec44a0d50`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L93">Original source, line 93</a>

Enclosing declaration: [Triangle::ContainsPoint](Triangle.cpp.md#s-0b14c6ccc9b143e04570bea1)

```cpp
double invDenom = 1.0 / (dot00 * dot11 - dot01 * dot01);
```

```json
{
  "initializer": "1.0 / (dot00 * dot11 - dot01 * dot01)",
  "role": "declaration",
  "type": "double"
}
```

```text
// Compute barycentric coordinates
```

<a id="s-b4d67600cdddb6aca80aa583"></a>

## u

**local** · `s-b4d67600cdddb6aca80aa583`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L94">Original source, line 94</a>

Enclosing declaration: [Triangle::ContainsPoint](Triangle.cpp.md#s-0b14c6ccc9b143e04570bea1)

```cpp
double u = (dot11 * dot02 - dot01 * dot12) * invDenom;
```

```json
{
  "initializer": "(dot11 * dot02 - dot01 * dot12) * invDenom",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-9ec9f28ca7d2b7596caf0967"></a>

## v

**local** · `s-9ec9f28ca7d2b7596caf0967`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Triangle.cpp#L95">Original source, line 95</a>

Enclosing declaration: [Triangle::ContainsPoint](Triangle.cpp.md#s-0b14c6ccc9b143e04570bea1)

```cpp
double v = (dot00 * dot12 - dot01 * dot02) * invDenom;
```

```json
{
  "initializer": "(dot00 * dot12 - dot01 * dot02) * invDenom",
  "role": "declaration",
  "type": "double"
}
```
