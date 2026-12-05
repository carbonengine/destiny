# src/Vector3d.h

Source SHA-256: `7d74c8349232c6b31f01f3bbac0f5de2a0fc387c98dfa8449fc71b6035b96238`

[Catalog](../../index.md)

<a id="s-71bdb77a5bfb671ad52ba28a"></a>

## once

**directive** · `s-71bdb77a5bfb671ad52ba28a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L3">Original source, line 3</a>

```cpp
#pragma once
```

```text
// Copyright © 2014 CCP ehf.
```

<a id="s-06899893058f885482aa47c1"></a>

## Vector3d\_H

**macro\_definition** · `s-06899893058f885482aa47c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L5">Original source, line 5</a>

```cpp
#define Vector3d_H
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ]
}
```

<a id="s-f54ab936f65fb5d4778fc8a8"></a>

## BLUE\_OVERRIDE\_VECTOR\_TYPES

**macro\_definition** · `s-f54ab936f65fb5d4778fc8a8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L7">Original source, line 7</a>

```cpp
#define BLUE_OVERRIDE_VECTOR_TYPES 1
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "replacement": "1"
}
```

<a id="s-cf793ccf40df3cc28a1d968c"></a>

## Vector3d

**struct** · `s-cf793ccf40df3cc28a1d968c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L9">Original source, line 9</a>

```cpp
struct Vector3d
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "struct_specifier"
}
```

<a id="s-655dcfbda10a45b8f1b65a6a"></a>

## Vector3d

**constructor** · `s-655dcfbda10a45b8f1b65a6a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L12">Original source, line 12</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d() : x(0.0),y(0.0),z(0.0)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition"
}
```

<a id="s-0826e8e4ae6b74c7a5a81425"></a>

## Vector3d

**constructor** · `s-0826e8e4ae6b74c7a5a81425`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L13">Original source, line 13</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d( const double * c)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "c",
      "spelling": "const double * c",
      "type": "const double *"
    }
  ],
  "role": "definition"
}
```

<a id="s-b28fc2ff07af7889798a7e3d"></a>

## c

**parameter** · `s-b28fc2ff07af7889798a7e3d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L13">Original source, line 13</a>

Enclosing declaration: [Vector3d::Vector3d](Vector3d.h.md#s-0826e8e4ae6b74c7a5a81425)

```cpp
const double * c
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-f2a21f04650167337106a474"></a>

## Vector3d

**constructor** · `s-f2a21f04650167337106a474`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L14">Original source, line 14</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d( const Vector3d& v )
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "v",
      "spelling": "const Vector3d& v",
      "type": "const Vector3d&"
    }
  ],
  "role": "definition"
}
```

<a id="s-f2496960e6636b8b788a5f29"></a>

## v

**parameter** · `s-f2496960e6636b8b788a5f29`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L14">Original source, line 14</a>

Enclosing declaration: [Vector3d::Vector3d](Vector3d.h.md#s-f2a21f04650167337106a474)

```cpp
const Vector3d& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-66252df2371f6b8e135ae3e2"></a>

## Vector3d

**constructor** · `s-66252df2371f6b8e135ae3e2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L15">Original source, line 15</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d( const Vector3& v )
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "v",
      "spelling": "const Vector3& v",
      "type": "const Vector3&"
    }
  ],
  "role": "definition"
}
```

<a id="s-f021cffc638ededa1772281e"></a>

## v

**parameter** · `s-f021cffc638ededa1772281e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L15">Original source, line 15</a>

Enclosing declaration: [Vector3d::Vector3d](Vector3d.h.md#s-66252df2371f6b8e135ae3e2)

```cpp
const Vector3& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3"
}
```

<a id="s-7b81647d7e099e06479abd7d"></a>

## Vector3d

**constructor** · `s-7b81647d7e099e06479abd7d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L16">Original source, line 16</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d( double _x, double _y, double _z )
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "_x",
      "spelling": "double _x",
      "type": "double"
    },
    {
      "default": "",
      "name": "_y",
      "spelling": "double _y",
      "type": "double"
    },
    {
      "default": "",
      "name": "_z",
      "spelling": "double _z",
      "type": "double"
    }
  ],
  "role": "definition"
}
```

<a id="s-2425a8b176e1192797cf2dfe"></a>

## \_x

**parameter** · `s-2425a8b176e1192797cf2dfe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L16">Original source, line 16</a>

Enclosing declaration: [Vector3d::Vector3d](Vector3d.h.md#s-7b81647d7e099e06479abd7d)

```cpp
double _x
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-ac7bca5dff88b31f4a5fd05f"></a>

## \_y

**parameter** · `s-ac7bca5dff88b31f4a5fd05f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L16">Original source, line 16</a>

Enclosing declaration: [Vector3d::Vector3d](Vector3d.h.md#s-7b81647d7e099e06479abd7d)

```cpp
double _y
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-e81453bbe21fb77d59ddd292"></a>

## \_z

**parameter** · `s-e81453bbe21fb77d59ddd292`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L16">Original source, line 16</a>

Enclosing declaration: [Vector3d::Vector3d](Vector3d.h.md#s-7b81647d7e099e06479abd7d)

```cpp
double _z
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-dc5e28ea65a551d79e67099a"></a>

## Vector3d

**constructor** · `s-dc5e28ea65a551d79e67099a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L17">Original source, line 17</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d( const float* v )
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "v",
      "spelling": "const float* v",
      "type": "const float*"
    }
  ],
  "role": "definition"
}
```

<a id="s-03c1844dc16d7f11f3d5d0b6"></a>

## v

**parameter** · `s-03c1844dc16d7f11f3d5d0b6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L17">Original source, line 17</a>

Enclosing declaration: [Vector3d::Vector3d](Vector3d.h.md#s-dc5e28ea65a551d79e67099a)

```cpp
const float* v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "float"
}
```

<a id="s-3e620f6e21e5d84c1f6a54d7"></a>

## operator double\*

**operator** · `s-3e620f6e21e5d84c1f6a54d7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L20">Original source, line 20</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
operator double* ()
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition"
}
```

```text
// Casting
```

<a id="s-804035c672d7410c3c1f97f1"></a>

## operator const double\*

**operator** · `s-804035c672d7410c3c1f97f1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L21">Original source, line 21</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
operator const double* () const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition"
}
```

<a id="s-ba01a3dbdc95088507cf4c13"></a>

## AsVector3

**method** · `s-ba01a3dbdc95088507cf4c13`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L22">Original source, line 22</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
const Vector3 AsVector3() const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "const",
    "const"
  ],
  "role": "definition",
  "type": "Vector3"
}
```

<a id="s-dc9cfe8449e0b99e3201011d"></a>

## operator +=

**operator** · `s-dc9cfe8449e0b99e3201011d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L25">Original source, line 25</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d& operator += ( const Vector3d& v )
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

```text
// Vector3d Assignment operators
```

<a id="s-ae2eacc3dc7677f36351a591"></a>

## v

**parameter** · `s-ae2eacc3dc7677f36351a591`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L25">Original source, line 25</a>

Enclosing declaration: [Vector3d::operator +=](Vector3d.h.md#s-dc9cfe8449e0b99e3201011d)

```cpp
const Vector3d& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-3d4c8494983b02952791bdfe"></a>

## operator -=

**operator** · `s-3d4c8494983b02952791bdfe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L26">Original source, line 26</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d& operator -= ( const Vector3d& v )
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-ed0f031a440372e14965b6dd"></a>

## v

**parameter** · `s-ed0f031a440372e14965b6dd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L26">Original source, line 26</a>

Enclosing declaration: [Vector3d::operator -=](Vector3d.h.md#s-3d4c8494983b02952791bdfe)

```cpp
const Vector3d& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-85932cfbea978d1fb22e0367"></a>

## operator \*=

**operator** · `s-85932cfbea978d1fb22e0367`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L27">Original source, line 27</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d& operator *= ( double c )
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-d8f64ba3b0077837e626c5c1"></a>

## c

**parameter** · `s-d8f64ba3b0077837e626c5c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L27">Original source, line 27</a>

Enclosing declaration: [Vector3d::operator \*=](Vector3d.h.md#s-85932cfbea978d1fb22e0367)

```cpp
double c
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-115b51b72898971e98bba30a"></a>

## operator /=

**operator** · `s-115b51b72898971e98bba30a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L28">Original source, line 28</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d& operator /= ( double c )
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-31d95686d1598e05c5a8038d"></a>

## c

**parameter** · `s-31d95686d1598e05c5a8038d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L28">Original source, line 28</a>

Enclosing declaration: [Vector3d::operator /=](Vector3d.h.md#s-115b51b72898971e98bba30a)

```cpp
double c
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-f1e5ce1483725eb6474a689e"></a>

## operator +=

**operator** · `s-f1e5ce1483725eb6474a689e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L30">Original source, line 30</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d& operator += ( const Vector3& v )
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

```text
// Vector3 Assignment operators
```

<a id="s-a19330f3b2b011ffe33f0637"></a>

## v

**parameter** · `s-a19330f3b2b011ffe33f0637`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L30">Original source, line 30</a>

Enclosing declaration: [Vector3d::operator +=](Vector3d.h.md#s-f1e5ce1483725eb6474a689e)

```cpp
const Vector3& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3"
}
```

<a id="s-fbb533e7c0d18792e239dd32"></a>

## operator -=

**operator** · `s-fbb533e7c0d18792e239dd32`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L31">Original source, line 31</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d& operator -= ( const Vector3& v )
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-cb965148bccb30846b9a4a92"></a>

## v

**parameter** · `s-cb965148bccb30846b9a4a92`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L31">Original source, line 31</a>

Enclosing declaration: [Vector3d::operator -=](Vector3d.h.md#s-fbb533e7c0d18792e239dd32)

```cpp
const Vector3& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3"
}
```

<a id="s-c0d02b281c55d6808aa4c73b"></a>

## operator +

**operator** · `s-c0d02b281c55d6808aa4c73b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L34">Original source, line 34</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d operator + () const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

```text
// Unary operators
```

<a id="s-48f50e6f745ca61fef1a8165"></a>

## operator -

**operator** · `s-48f50e6f745ca61fef1a8165`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L35">Original source, line 35</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d operator - () const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-e47dda75b37b9fa994e2b84a"></a>

## operator +

**operator** · `s-e47dda75b37b9fa994e2b84a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L38">Original source, line 38</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
const Vector3d operator + ( const Vector3d& v ) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "v",
      "spelling": "const Vector3d& v",
      "type": "const Vector3d&"
    }
  ],
  "qualifiers": [
    "const",
    "const"
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

```text
// Binary operators
```

<a id="s-91cfafba07e4188235b616ba"></a>

## v

**parameter** · `s-91cfafba07e4188235b616ba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L38">Original source, line 38</a>

Enclosing declaration: [Vector3d::operator +](Vector3d.h.md#s-e47dda75b37b9fa994e2b84a)

```cpp
const Vector3d& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-2c8e3e0737fa7eabac652d8c"></a>

## operator -

**operator** · `s-2c8e3e0737fa7eabac652d8c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L39">Original source, line 39</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
const Vector3d operator - ( const Vector3d& v ) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "v",
      "spelling": "const Vector3d& v",
      "type": "const Vector3d&"
    }
  ],
  "qualifiers": [
    "const",
    "const"
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-c841c4b79ad5857b6c22d7fd"></a>

## v

**parameter** · `s-c841c4b79ad5857b6c22d7fd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L39">Original source, line 39</a>

Enclosing declaration: [Vector3d::operator -](Vector3d.h.md#s-2c8e3e0737fa7eabac652d8c)

```cpp
const Vector3d& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-f49eb16922161f75e8bd4469"></a>

## operator +

**operator** · `s-f49eb16922161f75e8bd4469`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L42">Original source, line 42</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
const Vector3d operator + ( const Vector3& v ) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "v",
      "spelling": "const Vector3& v",
      "type": "const Vector3&"
    }
  ],
  "qualifiers": [
    "const",
    "const"
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

```text
// Vector3 binary operators
```

<a id="s-21cc6ae2ac8aff930b62bd19"></a>

## v

**parameter** · `s-21cc6ae2ac8aff930b62bd19`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L42">Original source, line 42</a>

Enclosing declaration: [Vector3d::operator +](Vector3d.h.md#s-f49eb16922161f75e8bd4469)

```cpp
const Vector3& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3"
}
```

<a id="s-4d5f50c71e2fa595157e145d"></a>

## operator -

**operator** · `s-4d5f50c71e2fa595157e145d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L43">Original source, line 43</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
const Vector3d operator - ( const Vector3& v ) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "v",
      "spelling": "const Vector3& v",
      "type": "const Vector3&"
    }
  ],
  "qualifiers": [
    "const",
    "const"
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-65e879b88e8edff2c830af2c"></a>

## v

**parameter** · `s-65e879b88e8edff2c830af2c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L43">Original source, line 43</a>

Enclosing declaration: [Vector3d::operator -](Vector3d.h.md#s-4d5f50c71e2fa595157e145d)

```cpp
const Vector3& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3"
}
```

<a id="s-46f46ef98c7910721d2279e8"></a>

## operator \*

**operator** · `s-46f46ef98c7910721d2279e8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L45">Original source, line 45</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
const Vector3d operator * ( double c ) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "c",
      "spelling": "double c",
      "type": "double"
    }
  ],
  "qualifiers": [
    "const",
    "const"
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-3e79daf02a3e064c1060fc03"></a>

## c

**parameter** · `s-3e79daf02a3e064c1060fc03`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L45">Original source, line 45</a>

Enclosing declaration: [Vector3d::operator \*](Vector3d.h.md#s-46f46ef98c7910721d2279e8)

```cpp
double c
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-15240720205da655acbb99f5"></a>

## operator /

**operator** · `s-15240720205da655acbb99f5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L46">Original source, line 46</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
const Vector3d operator / ( double c ) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "c",
      "spelling": "double c",
      "type": "double"
    }
  ],
  "qualifiers": [
    "const",
    "const"
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-06d437c052385d5863bd0cf1"></a>

## c

**parameter** · `s-06d437c052385d5863bd0cf1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L46">Original source, line 46</a>

Enclosing declaration: [Vector3d::operator /](Vector3d.h.md#s-15240720205da655acbb99f5)

```cpp
double c
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-de405d2fa87066433551500f"></a>

## operator \*

**operator** · `s-de405d2fa87066433551500f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L49">Original source, line 49</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
const double operator * ( const Vector3d& v ) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "v",
      "spelling": "const Vector3d& v",
      "type": "const Vector3d&"
    }
  ],
  "qualifiers": [
    "const",
    "const"
  ],
  "role": "definition",
  "type": "double"
}
```

```text
// Dot product as multiplication
```

<a id="s-b16645d64b6aab188ba12e23"></a>

## v

**parameter** · `s-b16645d64b6aab188ba12e23`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L49">Original source, line 49</a>

Enclosing declaration: [Vector3d::operator \*](Vector3d.h.md#s-de405d2fa87066433551500f)

```cpp
const Vector3d& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-4ac8c791c5b326d6f4478ca4"></a>

## operator \*

**friend** · `s-4ac8c791c5b326d6f4478ca4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L52">Original source, line 52</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
friend const Vector3d operator * ( double c, const struct Vector3d& v) { return v*c; }
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ]
}
```

```text
// This allows the order of operations to be the other way around without these classes knowing about Vector3d
```

<a id="s-e0aee349c4800dd2c435b409"></a>

## operator \*

**operator** · `s-e0aee349c4800dd2c435b409`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L52">Original source, line 52</a>

Enclosing declaration: [Vector3d::operator \*](Vector3d.h.md#s-4ac8c791c5b326d6f4478ca4)

```cpp
const Vector3d operator * ( double c, const struct Vector3d& v)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "c",
      "spelling": "double c",
      "type": "double"
    },
    {
      "default": "",
      "name": "v",
      "spelling": "const struct Vector3d& v",
      "type": "const struct Vector3d&"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-033dd49a41db3d686e2a3eba"></a>

## c

**parameter** · `s-033dd49a41db3d686e2a3eba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L52">Original source, line 52</a>

Enclosing declaration: [Vector3d::operator \*](Vector3d.h.md#s-e0aee349c4800dd2c435b409)

```cpp
double c
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-1499e5ab3dc1eb134d075d15"></a>

## v

**parameter** · `s-1499e5ab3dc1eb134d075d15`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L52">Original source, line 52</a>

Enclosing declaration: [Vector3d::operator \*](Vector3d.h.md#s-e0aee349c4800dd2c435b409)

```cpp
const struct Vector3d& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "struct Vector3d"
}
```

<a id="s-bdeba0f04a78cd97ce4132b1"></a>

## Vector3d

**struct** · `s-bdeba0f04a78cd97ce4132b1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L52">Original source, line 52</a>

Enclosing declaration: [Vector3d::operator \*::v](Vector3d.h.md#s-1499e5ab3dc1eb134d075d15)

```cpp
struct Vector3d
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "forward_or_elaborated",
  "source_form": "struct_specifier"
}
```

<a id="s-f3a7db576f3a75504aed202e"></a>

## operator +

**friend** · `s-f3a7db576f3a75504aed202e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L53">Original source, line 53</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
friend const Vector3d operator + ( const Vector3& v, const Vector3d& vd ) { return Vector3d( v.x + vd.x, v.y + vd.y, v.z + vd.z ); }
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ]
}
```

<a id="s-e76fbee2a42b95e77b7acd0c"></a>

## operator +

**operator** · `s-e76fbee2a42b95e77b7acd0c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L53">Original source, line 53</a>

Enclosing declaration: [Vector3d::operator +](Vector3d.h.md#s-f3a7db576f3a75504aed202e)

```cpp
const Vector3d operator + ( const Vector3& v, const Vector3d& vd )
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "v",
      "spelling": "const Vector3& v",
      "type": "const Vector3&"
    },
    {
      "default": "",
      "name": "vd",
      "spelling": "const Vector3d& vd",
      "type": "const Vector3d&"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-33aa94dbddb1fcffc0cc8ef5"></a>

## v

**parameter** · `s-33aa94dbddb1fcffc0cc8ef5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L53">Original source, line 53</a>

Enclosing declaration: [Vector3d::operator +](Vector3d.h.md#s-e76fbee2a42b95e77b7acd0c)

```cpp
const Vector3& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3"
}
```

<a id="s-3c0d3810ca016c8098ccd8ab"></a>

## vd

**parameter** · `s-3c0d3810ca016c8098ccd8ab`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L53">Original source, line 53</a>

Enclosing declaration: [Vector3d::operator +](Vector3d.h.md#s-e76fbee2a42b95e77b7acd0c)

```cpp
const Vector3d& vd
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-f9cf82883d4911092c1788d3"></a>

## operator -

**friend** · `s-f9cf82883d4911092c1788d3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L54">Original source, line 54</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
friend const Vector3d operator - ( const Vector3& v, const Vector3d& vd ) { return Vector3d( v.x - vd.x, v.y - vd.y, v.z - vd.z ); }
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ]
}
```

<a id="s-d0b7d3e928bc83e28cff7beb"></a>

## operator -

**operator** · `s-d0b7d3e928bc83e28cff7beb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L54">Original source, line 54</a>

Enclosing declaration: [Vector3d::operator -](Vector3d.h.md#s-f9cf82883d4911092c1788d3)

```cpp
const Vector3d operator - ( const Vector3& v, const Vector3d& vd )
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "v",
      "spelling": "const Vector3& v",
      "type": "const Vector3&"
    },
    {
      "default": "",
      "name": "vd",
      "spelling": "const Vector3d& vd",
      "type": "const Vector3d&"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-e56e8c62990da3eb928349eb"></a>

## v

**parameter** · `s-e56e8c62990da3eb928349eb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L54">Original source, line 54</a>

Enclosing declaration: [Vector3d::operator -](Vector3d.h.md#s-d0b7d3e928bc83e28cff7beb)

```cpp
const Vector3& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3"
}
```

<a id="s-534d185e94bcadf3d85a4d15"></a>

## vd

**parameter** · `s-534d185e94bcadf3d85a4d15`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L54">Original source, line 54</a>

Enclosing declaration: [Vector3d::operator -](Vector3d.h.md#s-d0b7d3e928bc83e28cff7beb)

```cpp
const Vector3d& vd
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-6b985f6da9ed4954d47f479a"></a>

## operator ==

**operator** · `s-6b985f6da9ed4954d47f479a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L56">Original source, line 56</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
bool operator == ( const Vector3d& v ) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "v",
      "spelling": "const Vector3d& v",
      "type": "const Vector3d&"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-306a786e1a888309fd8ded97"></a>

## v

**parameter** · `s-306a786e1a888309fd8ded97`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L56">Original source, line 56</a>

Enclosing declaration: [Vector3d::operator ==](Vector3d.h.md#s-6b985f6da9ed4954d47f479a)

```cpp
const Vector3d& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-3fb2e0c257841ef8bc956d47"></a>

## operator \!=

**operator** · `s-3fb2e0c257841ef8bc956d47`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L57">Original source, line 57</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
bool operator != ( const Vector3d& v ) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "v",
      "spelling": "const Vector3d& v",
      "type": "const Vector3d&"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-f6c18052ed232282c9f1cdbe"></a>

## v

**parameter** · `s-f6c18052ed232282c9f1cdbe`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L57">Original source, line 57</a>

Enclosing declaration: [Vector3d::operator \!=](Vector3d.h.md#s-3fb2e0c257841ef8bc956d47)

```cpp
const Vector3d& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-9e85331caa0e1437e0f50161"></a>

## Length

**method** · `s-9e85331caa0e1437e0f50161`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L59">Original source, line 59</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
double Length() const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "double"
}
```

<a id="s-7f42878dd7bc80ac9c81596b"></a>

## LengthSq

**method** · `s-7f42878dd7bc80ac9c81596b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L60">Original source, line 60</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
double LengthSq() const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "double"
}
```

<a id="s-ac0d4d7684f61e17e0909e48"></a>

## Normalize

**method** · `s-ac0d4d7684f61e17e0909e48`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L62">Original source, line 62</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d& Normalize()
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-f9472cec7b7955dee2408c32"></a>

## norm

**local** · `s-f9472cec7b7955dee2408c32`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L64">Original source, line 64</a>

Enclosing declaration: [Vector3d::Normalize](Vector3d.h.md#s-ac0d4d7684f61e17e0909e48)

```cpp
double norm = Length();
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "initializer": "Length()",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-79274d49fdfe3838946492b8"></a>

## Cross

**method** · `s-79274d49fdfe3838946492b8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L74">Original source, line 74</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
Vector3d& Cross(const Vector3d& v)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-32cb19a88274b1b18b4a9890"></a>

## v

**parameter** · `s-32cb19a88274b1b18b4a9890`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L74">Original source, line 74</a>

Enclosing declaration: [Vector3d::Cross](Vector3d.h.md#s-79274d49fdfe3838946492b8)

```cpp
const Vector3d& v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-c3df65598d72767d22e07082"></a>

## xt

**local** · `s-c3df65598d72767d22e07082`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L76">Original source, line 76</a>

Enclosing declaration: [Vector3d::Cross](Vector3d.h.md#s-79274d49fdfe3838946492b8)

```cpp
double xt,yt,zt;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4f67c784d4c506c419f7f10d"></a>

## yt

**local** · `s-4f67c784d4c506c419f7f10d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L76">Original source, line 76</a>

Enclosing declaration: [Vector3d::Cross](Vector3d.h.md#s-79274d49fdfe3838946492b8)

```cpp
double xt,yt,zt;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-df9e6a6a14cd687f88c080fb"></a>

## zt

**local** · `s-df9e6a6a14cd687f88c080fb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L76">Original source, line 76</a>

Enclosing declaration: [Vector3d::Cross](Vector3d.h.md#s-79274d49fdfe3838946492b8)

```cpp
double xt,yt,zt;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-85297bcb13a79ebeef9fe730"></a>

## x

**field** · `s-85297bcb13a79ebeef9fe730`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L86">Original source, line 86</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
double x,y,z;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-0a8bbaa3b4b642d60bea3e62"></a>

## y

**field** · `s-0a8bbaa3b4b642d60bea3e62`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L86">Original source, line 86</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
double x,y,z;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4b78b4d998578589df892a85"></a>

## z

**field** · `s-4b78b4d998578589df892a85`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Vector3d.h#L86">Original source, line 86</a>

Enclosing declaration: [Vector3d](Vector3d.h.md#s-cf793ccf40df3cc28a1d968c)

```cpp
double x,y,z;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef Vector3d_H",
      "line": 4,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```
