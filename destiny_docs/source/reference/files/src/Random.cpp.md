# src/Random.cpp

Source SHA-256: `06e6c6140cdf91964bd2cf034c7ba4545a83b3e4f37599bcd47f8e4067e96f67`

[Catalog](../../index.md)

<a id="s-bd24adcc37239c56b0124686"></a>

## "StdAfx.h"

**include** · `s-bd24adcc37239c56b0124686`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2014 CCP ehf.
```

<a id="s-9c01b3dec8b60149767247e9"></a>

## "Random.h"

**include** · `s-9c01b3dec8b60149767247e9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L4">Original source, line 4</a>

```cpp
#include "Random.h"
```

<a id="s-19c9ae325ba3c314ef879958"></a>

## A

**variable** · `s-19c9ae325ba3c314ef879958`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L7">Original source, line 7</a>

```cpp
static const int A = 48271;
```

```json
{
  "initializer": "48271",
  "qualifiers": [
    "static",
    "const"
  ],
  "role": "declaration",
  "type": "int"
}
```

<a id="s-a3547a0e5d35cc9c4cc8682d"></a>

## M

**variable** · `s-a3547a0e5d35cc9c4cc8682d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L8">Original source, line 8</a>

```cpp
static const int M = 2147483647;
```

```json
{
  "initializer": "2147483647",
  "qualifiers": [
    "static",
    "const"
  ],
  "role": "declaration",
  "type": "int"
}
```

<a id="s-9479d24c708b7203e2ff81e7"></a>

## Q

**variable** · `s-9479d24c708b7203e2ff81e7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L9">Original source, line 9</a>

```cpp
static const int Q = M / A;
```

```json
{
  "initializer": "M / A",
  "qualifiers": [
    "static",
    "const"
  ],
  "role": "declaration",
  "type": "int"
}
```

<a id="s-8cdf056424779a6bed9bf28e"></a>

## R

**variable** · `s-8cdf056424779a6bed9bf28e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L10">Original source, line 10</a>

```cpp
static const int R = M % A;
```

```json
{
  "initializer": "M % A",
  "qualifiers": [
    "static",
    "const"
  ],
  "role": "declaration",
  "type": "int"
}
```

<a id="s-db57e86af4cc7c2fe13f43e2"></a>

## Random::Random

**constructor** · `s-db57e86af4cc7c2fe13f43e2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L15">Original source, line 15</a>

```cpp
Random::Random( int initialValue )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "initialValue",
      "spelling": "int initialValue",
      "type": "int"
    }
  ],
  "role": "definition"
}
```

```text
/**
         * Construct with initialValue for the state.
         */
```

<a id="s-44907d6ee22a8ca9d92083b0"></a>

## initialValue

**parameter** · `s-44907d6ee22a8ca9d92083b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L15">Original source, line 15</a>

Enclosing declaration: [Random::Random](Random.cpp.md#s-db57e86af4cc7c2fe13f43e2)

```cpp
int initialValue
```

```json
{
  "type": "int"
}
```

<a id="s-ea00c1682a273feb34573bec"></a>

## Random::randomInt

**method** · `s-ea00c1682a273feb34573bec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L29">Original source, line 29</a>

```cpp
int Random::randomInt( )
```

```json
{
  "role": "definition",
  "type": "int"
}
```

```text
/**
         * Return a pseudorandom int, and change the
         * internal state.
         */
```

<a id="s-4b6cf8a7e72a268965734428"></a>

## tmpState

**local** · `s-4b6cf8a7e72a268965734428`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L31">Original source, line 31</a>

Enclosing declaration: [Random::randomInt](Random.cpp.md#s-ea00c1682a273feb34573bec)

```cpp
int tmpState = A * ( state % Q ) - R * ( state / Q );
```

```json
{
  "initializer": "A * ( state % Q ) - R * ( state / Q )",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-a10d553dd5bceecfbf8d9b91"></a>

## Random::randomIntWRONG

**method** · `s-a10d553dd5bceecfbf8d9b91`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L44">Original source, line 44</a>

```cpp
int Random::randomIntWRONG( )
```

```json
{
  "role": "definition",
  "type": "int"
}
```

```text
/**
         * Return a pseudorandom int, and change the
         * internal state. DOES NOT WORK.
         */
```

<a id="s-c844d5e36e058897a9b517b7"></a>

## Random::random0\_1

**method** · `s-c844d5e36e058897a9b517b7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L53">Original source, line 53</a>

```cpp
double Random::random0_1( )
```

```json
{
  "role": "definition",
  "type": "double"
}
```

```text
/**
         * Return a pseudorandom double in the open range 0..1
         * and change the internal state.
         */
```

<a id="s-f9535714ecafd2f05e1d2bb7"></a>

## Random::randomInt

**method** · `s-f9535714ecafd2f05e1d2bb7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L62">Original source, line 62</a>

```cpp
int Random::randomInt( int low, int high )
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "low",
      "spelling": "int low",
      "type": "int"
    },
    {
      "default": "",
      "name": "high",
      "spelling": "int high",
      "type": "int"
    }
  ],
  "role": "definition",
  "type": "int"
}
```

```text
/**
         * Return an int in the closed range [low,high], and
         * change the internal state.
         */
```

<a id="s-00bc163d2a7793786e759dc9"></a>

## low

**parameter** · `s-00bc163d2a7793786e759dc9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L62">Original source, line 62</a>

Enclosing declaration: [Random::randomInt](Random.cpp.md#s-f9535714ecafd2f05e1d2bb7)

```cpp
int low
```

```json
{
  "type": "int"
}
```

<a id="s-2c5b89a6d87aa90ac7332bcf"></a>

## high

**parameter** · `s-2c5b89a6d87aa90ac7332bcf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L62">Original source, line 62</a>

Enclosing declaration: [Random::randomInt](Random.cpp.md#s-f9535714ecafd2f05e1d2bb7)

```cpp
int high
```

```json
{
  "type": "int"
}
```

<a id="s-c5309c272208cb9e23f5eeba"></a>

## partitionSize

**local** · `s-c5309c272208cb9e23f5eeba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.cpp#L64">Original source, line 64</a>

Enclosing declaration: [Random::randomInt](Random.cpp.md#s-f9535714ecafd2f05e1d2bb7)

```cpp
double partitionSize = (double) M / ( high - low + 1 );
```

```json
{
  "initializer": "(double) M / ( high - low + 1 )",
  "role": "declaration",
  "type": "double"
}
```
