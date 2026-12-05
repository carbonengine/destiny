# src/Random.h

Source SHA-256: `d01fa71d948e5d7c0fe6003ac3ebb1e0b6d71d4afb5fc0605646fd89a3e055b5`

[Catalog](../../index.md)

<a id="s-aa2d17724d452090de07fe3c"></a>

## RANDOM\_H\_

**macro\_definition** · `s-aa2d17724d452090de07fe3c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.h#L4">Original source, line 4</a>

```cpp
#define RANDOM_H_
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef RANDOM_H_",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-f47c3b46aff25c861810ea78"></a>

## Random

**class** · `s-f47c3b46aff25c861810ea78`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.h#L19">Original source, line 19</a>

```cpp
class Random
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef RANDOM_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

```text
// Random class
```

```text
// This code assumes 32-bit ints,
```

```text
// which are standard on modern compilers.
```

```text
//
```

```text
// CONSTRUCTION: with (a) no initializer or (b) an integer
```

```text
//     that specifies the initial state of the generator
```

```text
//
```

```text
// ******************PUBLIC OPERATIONS*********************
```

```text
//     Return a random number according to some distribution:
```

```text
// int randomInt( )                     --> Uniform, 1 to 2^31-1
```

```text
// int random0_1( )                     --> Uniform, 0 to 1
```

```text
// int randomInt( int low, int high )   --> Uniform low..high
```

<a id="s-de18d26457c1f32e2330a137"></a>

## Random

**constructor** · `s-de18d26457c1f32e2330a137`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.h#L22">Original source, line 22</a>

Enclosing declaration: [Random](Random.h.md#s-f47c3b46aff25c861810ea78)

```cpp
explicit Random( int initialValue = 1 );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef RANDOM_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "1",
      "name": "initialValue",
      "spelling": "int initialValue = 1",
      "type": "int"
    }
  ],
  "qualifiers": [
    "explicit"
  ],
  "role": "declaration"
}
```

<a id="s-5be82b7abcc5696019f8b347"></a>

## initialValue

**parameter** · `s-5be82b7abcc5696019f8b347`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.h#L22">Original source, line 22</a>

Enclosing declaration: [Random::Random](Random.h.md#s-de18d26457c1f32e2330a137)

```cpp
int initialValue = 1
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef RANDOM_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "default": "1",
  "type": "int"
}
```

<a id="s-b75d4ffc5cd56895ab5ffdac"></a>

## randomInt

**method** · `s-b75d4ffc5cd56895ab5ffdac`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.h#L24">Original source, line 24</a>

Enclosing declaration: [Random](Random.h.md#s-f47c3b46aff25c861810ea78)

```cpp
int randomInt( );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef RANDOM_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "int"
}
```

<a id="s-19c51d92e382360184114711"></a>

## randomIntWRONG

**method** · `s-19c51d92e382360184114711`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.h#L25">Original source, line 25</a>

Enclosing declaration: [Random](Random.h.md#s-f47c3b46aff25c861810ea78)

```cpp
int randomIntWRONG( );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef RANDOM_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "int"
}
```

<a id="s-c2e41df498112c347645edb5"></a>

## random0\_1

**method** · `s-c2e41df498112c347645edb5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.h#L26">Original source, line 26</a>

Enclosing declaration: [Random](Random.h.md#s-f47c3b46aff25c861810ea78)

```cpp
double random0_1( );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef RANDOM_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-a801e34d16f06d96ecb3bb5e"></a>

## randomInt

**method** · `s-a801e34d16f06d96ecb3bb5e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.h#L27">Original source, line 27</a>

Enclosing declaration: [Random](Random.h.md#s-f47c3b46aff25c861810ea78)

```cpp
int randomInt( int low, int high );
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef RANDOM_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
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
  "role": "declaration",
  "type": "int"
}
```

<a id="s-8d63b59dae0025067c5fd36f"></a>

## low

**parameter** · `s-8d63b59dae0025067c5fd36f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.h#L27">Original source, line 27</a>

Enclosing declaration: [Random::randomInt](Random.h.md#s-a801e34d16f06d96ecb3bb5e)

```cpp
int low
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef RANDOM_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int"
}
```

<a id="s-e6c1e0deb259797c830a41b8"></a>

## high

**parameter** · `s-e6c1e0deb259797c830a41b8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.h#L27">Original source, line 27</a>

Enclosing declaration: [Random::randomInt](Random.h.md#s-a801e34d16f06d96ecb3bb5e)

```cpp
int high
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef RANDOM_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int"
}
```

<a id="s-052fa9d4f733fbd82f804bb8"></a>

## state

**field** · `s-052fa9d4f733fbd82f804bb8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Random.h#L30">Original source, line 30</a>

Enclosing declaration: [Random](Random.h.md#s-f47c3b46aff25c861810ea78)

```cpp
int state;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef RANDOM_H_",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "int"
}
```
