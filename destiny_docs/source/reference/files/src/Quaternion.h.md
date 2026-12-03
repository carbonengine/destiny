# src/Quaternion.h

Source SHA-256: `a0311a2fbef3d973f6675fcebe718c7be6978aa0a15927a51fc4cf0aa40c64dc`

[Catalog](../../index.md)

<a id="s-c1762ca2119014204eacc5cd"></a>

## DESTINY\_QUATERNION

**macro\_definition** · `s-c1762ca2119014204eacc5cd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L4">Original source, line 4</a>

```cpp
#define DESTINY_QUATERNION
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-bc6222305d13dc25ef68c69c"></a>

## QuaternionD

**struct** · `s-bc6222305d13dc25ef68c69c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L6">Original source, line 6</a>

```cpp
struct QuaternionD
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "struct_specifier"
}
```

<a id="s-d0e60bdbf9fad7d0eee2941c"></a>

## QuaternionD

**constructor** · `s-d0e60bdbf9fad7d0eee2941c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L9">Original source, line 9</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
QuaternionD() : w(1.0)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition"
}
```

<a id="s-690f4b86656100de4cfc158b"></a>

## QuaternionD

**constructor** · `s-690f4b86656100de4cfc158b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L10">Original source, line 10</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
QuaternionD( double _w, double _x, double _y, double _z )
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "_w",
      "spelling": "double _w",
      "type": "double"
    },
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

<a id="s-3692241742cb7ddc14f081c3"></a>

## \_w

**parameter** · `s-3692241742cb7ddc14f081c3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L10">Original source, line 10</a>

Enclosing declaration: [QuaternionD::QuaternionD](Quaternion.h.md#s-690f4b86656100de4cfc158b)

```cpp
double _w
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-383726571e1b2c0426e464f8"></a>

## \_x

**parameter** · `s-383726571e1b2c0426e464f8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L10">Original source, line 10</a>

Enclosing declaration: [QuaternionD::QuaternionD](Quaternion.h.md#s-690f4b86656100de4cfc158b)

```cpp
double _x
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-90accbdb4b71c3c214cbde9b"></a>

## \_y

**parameter** · `s-90accbdb4b71c3c214cbde9b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L10">Original source, line 10</a>

Enclosing declaration: [QuaternionD::QuaternionD](Quaternion.h.md#s-690f4b86656100de4cfc158b)

```cpp
double _y
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-61bb50e49f2dc2610f0a0fdf"></a>

## \_z

**parameter** · `s-61bb50e49f2dc2610f0a0fdf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L10">Original source, line 10</a>

Enclosing declaration: [QuaternionD::QuaternionD](Quaternion.h.md#s-690f4b86656100de4cfc158b)

```cpp
double _z
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-245da2693e9b85cd55f88712"></a>

## QuaternionD

**constructor** · `s-245da2693e9b85cd55f88712`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L11">Original source, line 11</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
QuaternionD(  Vector3d axis, double angle)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "axis",
      "spelling": "Vector3d axis",
      "type": "Vector3d"
    },
    {
      "default": "",
      "name": "angle",
      "spelling": "double angle",
      "type": "double"
    }
  ],
  "role": "definition"
}
```

<a id="s-df37520da4478cd21a70eab2"></a>

## axis

**parameter** · `s-df37520da4478cd21a70eab2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L11">Original source, line 11</a>

Enclosing declaration: [QuaternionD::QuaternionD](Quaternion.h.md#s-245da2693e9b85cd55f88712)

```cpp
Vector3d axis
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-710830f851043c2ffbcaf679"></a>

## angle

**parameter** · `s-710830f851043c2ffbcaf679`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L11">Original source, line 11</a>

Enclosing declaration: [QuaternionD::QuaternionD](Quaternion.h.md#s-245da2693e9b85cd55f88712)

```cpp
double angle
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-6b41fbd4d9ee9a7b43cf4460"></a>

## QuaternionD

**constructor** · `s-6b41fbd4d9ee9a7b43cf4460`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L16">Original source, line 16</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
QuaternionD(  double _w, const Vector3d& _v)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "_w",
      "spelling": "double _w",
      "type": "double"
    },
    {
      "default": "",
      "name": "_v",
      "spelling": "const Vector3d& _v",
      "type": "const Vector3d&"
    }
  ],
  "role": "definition"
}
```

<a id="s-cdb4eee4470e703a0af6e203"></a>

## \_w

**parameter** · `s-cdb4eee4470e703a0af6e203`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L16">Original source, line 16</a>

Enclosing declaration: [QuaternionD::QuaternionD](Quaternion.h.md#s-6b41fbd4d9ee9a7b43cf4460)

```cpp
double _w
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-10ab6ad277b390edb54e05a4"></a>

## \_v

**parameter** · `s-10ab6ad277b390edb54e05a4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L16">Original source, line 16</a>

Enclosing declaration: [QuaternionD::QuaternionD](Quaternion.h.md#s-6b41fbd4d9ee9a7b43cf4460)

```cpp
const Vector3d& _v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-49ff9d5c5f4183703ee453ae"></a>

## operator +=

**operator** · `s-49ff9d5c5f4183703ee453ae`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L19">Original source, line 19</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
QuaternionD& operator += ( const QuaternionD& q)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "type": "QuaternionD"
}
```

```text
// assignment operators
```

<a id="s-b5507ff3ed422ac695bc9063"></a>

## q

**parameter** · `s-b5507ff3ed422ac695bc9063`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L19">Original source, line 19</a>

Enclosing declaration: [QuaternionD::operator +=](Quaternion.h.md#s-49ff9d5c5f4183703ee453ae)

```cpp
const QuaternionD& q
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "QuaternionD"
}
```

<a id="s-ced9e664d5efe8474828110e"></a>

## operator -=

**operator** · `s-ced9e664d5efe8474828110e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L20">Original source, line 20</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
QuaternionD& operator -= ( const QuaternionD& q)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "type": "QuaternionD"
}
```

<a id="s-5a94f02800c2be5612d80729"></a>

## q

**parameter** · `s-5a94f02800c2be5612d80729`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L20">Original source, line 20</a>

Enclosing declaration: [QuaternionD::operator -=](Quaternion.h.md#s-ced9e664d5efe8474828110e)

```cpp
const QuaternionD& q
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "QuaternionD"
}
```

<a id="s-bde19fa395c381d7a397680d"></a>

## operator -

**operator** · `s-bde19fa395c381d7a397680d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L23">Original source, line 23</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
QuaternionD operator - () const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "QuaternionD"
}
```

```text
// inverse operator
```

<a id="s-8ab7ff9a7b61b8442bfc9ec9"></a>

## operator /

**operator** · `s-8ab7ff9a7b61b8442bfc9ec9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L27">Original source, line 27</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
QuaternionD operator / (double c) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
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
    "const"
  ],
  "role": "definition",
  "type": "QuaternionD"
}
```

<a id="s-9e34ca374fa0f4085feb978b"></a>

## c

**parameter** · `s-9e34ca374fa0f4085feb978b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L27">Original source, line 27</a>

Enclosing declaration: [QuaternionD::operator /](Quaternion.h.md#s-8ab7ff9a7b61b8442bfc9ec9)

```cpp
double c
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "double"
}
```

<a id="s-a2dae0a10021dad281c8a4aa"></a>

## operator \*

**operator** · `s-a2dae0a10021dad281c8a4aa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L33">Original source, line 33</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
QuaternionD operator * (const QuaternionD& q) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "q",
      "spelling": "const QuaternionD& q",
      "type": "const QuaternionD&"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "QuaternionD"
}
```

```text
// multiplication operators
```

<a id="s-3f1c300203fe75794a82566c"></a>

## q

**parameter** · `s-3f1c300203fe75794a82566c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L33">Original source, line 33</a>

Enclosing declaration: [QuaternionD::operator \*](Quaternion.h.md#s-a2dae0a10021dad281c8a4aa)

```cpp
const QuaternionD& q
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "QuaternionD"
}
```

<a id="s-80dfa5910135c893f1aeeedb"></a>

## operator +

**operator** · `s-80dfa5910135c893f1aeeedb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L42">Original source, line 42</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
QuaternionD operator + ( const QuaternionD& q) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "q",
      "spelling": "const QuaternionD& q",
      "type": "const QuaternionD&"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "QuaternionD"
}
```

<a id="s-7c911f65a9eb5f6dd3064c2e"></a>

## q

**parameter** · `s-7c911f65a9eb5f6dd3064c2e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L42">Original source, line 42</a>

Enclosing declaration: [QuaternionD::operator +](Quaternion.h.md#s-80dfa5910135c893f1aeeedb)

```cpp
const QuaternionD& q
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "QuaternionD"
}
```

<a id="s-b72bec50640f919773a6a30f"></a>

## operator -

**operator** · `s-b72bec50640f919773a6a30f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L43">Original source, line 43</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
QuaternionD operator - ( const QuaternionD& q) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "q",
      "spelling": "const QuaternionD& q",
      "type": "const QuaternionD&"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "QuaternionD"
}
```

<a id="s-31f09ea3b8815df6f75e9de1"></a>

## q

**parameter** · `s-31f09ea3b8815df6f75e9de1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L43">Original source, line 43</a>

Enclosing declaration: [QuaternionD::operator -](Quaternion.h.md#s-b72bec50640f919773a6a30f)

```cpp
const QuaternionD& q
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "QuaternionD"
}
```

<a id="s-4b25917050b1ae8f69ef1c3e"></a>

## operator ==

**operator** · `s-4b25917050b1ae8f69ef1c3e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L45">Original source, line 45</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
bool operator == ( const QuaternionD& q) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "q",
      "spelling": "const QuaternionD& q",
      "type": "const QuaternionD&"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-f2d4df48eb38feef3b48207a"></a>

## q

**parameter** · `s-f2d4df48eb38feef3b48207a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L45">Original source, line 45</a>

Enclosing declaration: [QuaternionD::operator ==](Quaternion.h.md#s-4b25917050b1ae8f69ef1c3e)

```cpp
const QuaternionD& q
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "QuaternionD"
}
```

<a id="s-c79d6532b9264030370a7e0e"></a>

## operator \!=

**operator** · `s-c79d6532b9264030370a7e0e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L46">Original source, line 46</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
bool operator != ( const QuaternionD& q) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "q",
      "spelling": "const QuaternionD& q",
      "type": "const QuaternionD&"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-b1887520ff541aca21c8693c"></a>

## q

**parameter** · `s-b1887520ff541aca21c8693c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L46">Original source, line 46</a>

Enclosing declaration: [QuaternionD::operator \!=](Quaternion.h.md#s-c79d6532b9264030370a7e0e)

```cpp
const QuaternionD& q
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "QuaternionD"
}
```

<a id="s-1e4ab08153d5c77ad4275a4f"></a>

## LengthSq

**method** · `s-1e4ab08153d5c77ad4275a4f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L48">Original source, line 48</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
double LengthSq() const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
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

<a id="s-30d076055b774bfe94d34700"></a>

## RotateVector

**method** · `s-30d076055b774bfe94d34700`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L50">Original source, line 50</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
Vector3d RotateVector(const Vector3d &v) const
```

```json
{
  "access": "public",
  "callable_suffix": "const",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "v",
      "spelling": "const Vector3d &v",
      "type": "const Vector3d &"
    }
  ],
  "qualifiers": [
    "const"
  ],
  "role": "definition",
  "type": "Vector3d"
}
```

<a id="s-3e950ee870a0b0738a9c77d3"></a>

## v

**parameter** · `s-3e950ee870a0b0738a9c77d3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L50">Original source, line 50</a>

Enclosing declaration: [QuaternionD::RotateVector](Quaternion.h.md#s-30d076055b774bfe94d34700)

```cpp
const Vector3d &v
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "Vector3d"
}
```

<a id="s-09dfb4b04c296f3a8d7c00e1"></a>

## q

**local** · `s-09dfb4b04c296f3a8d7c00e1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L51">Original source, line 51</a>

Enclosing declaration: [QuaternionD::RotateVector](Quaternion.h.md#s-30d076055b774bfe94d34700)

```cpp
QuaternionD q = (*this)*QuaternionD(0.0,v)*(-*this);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "(*this)*QuaternionD(0.0,v)*(-*this)",
  "role": "declaration",
  "type": "QuaternionD"
}
```

<a id="s-091c20107788c064f062c27d"></a>

## w

**field** · `s-091c20107788c064f062c27d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L55">Original source, line 55</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
double w;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "double"
}
```

<a id="s-5ac9c600ecb3993ff0ff19d7"></a>

## v

**field** · `s-5ac9c600ecb3993ff0ff19d7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L56">Original source, line 56</a>

Enclosing declaration: [QuaternionD](Quaternion.h.md#s-bc6222305d13dc25ef68c69c)

```cpp
Vector3d v;
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "Vector3d"
}
```

<a id="s-471d5e16e221dd5eec75a39f"></a>

## QuaternionD

**typedef** · `s-471d5e16e221dd5eec75a39f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Quaternion.h#L57">Original source, line 57</a>

```cpp
typedef struct QuaternionD
{
public:
    QuaternionD() : w(1.0) {};
    QuaternionD( double _w, double _x, double _y, double _z ) {w = _w; v.x = _x; v.y = _y; v.z = _z;};
	QuaternionD(  Vector3d axis, double angle) { 
		if(axis.LengthSq()!=1.0)
			axis.Normalize();
		w = cos(angle*0.5);
		v = sin(angle*0.5)*axis; };
	QuaternionD(  double _w, const Vector3d& _v) { w = _w; v = _v; };

    // assignment operators
    QuaternionD& operator += ( const QuaternionD& q) { w+=q.w; v+=q.v; return *this;};
    QuaternionD& operator -= ( const QuaternionD& q) { w-=q.w; v-=q.v; return *this;};

    // inverse operator
    QuaternionD operator - () const { 
				return QuaternionD(w,-v)/LengthSq();
			};

	QuaternionD operator / (double c) const {
				c = 1.0/c;
				return QuaternionD(w*c, v*c);
				};

    // multiplication operators
	QuaternionD operator * (const QuaternionD& q) const {
		return QuaternionD(
             w * q.w - v.x * q.v.x - v.y * q.v.y - v.z * q.v.z,
             w * q.v.x + v.x * q.w + v.y * q.v.z - v.z * q.v.y,
             w * q.v.y + v.y * q.w + v.z * q.v.x - v.x * q.v.z,
             w * q.v.z + v.z * q.w + v.x * q.v.y - v.y * q.v.x
			 );
	};

    QuaternionD operator + ( const QuaternionD& q) const { return QuaternionD(w+q.w, v+q.v);};
    QuaternionD operator - ( const QuaternionD& q) const { return QuaternionD(w-q.w, v-q.v);};

    bool operator == ( const QuaternionD& q) const  { return w==q.w && v==q.v;};
    bool operator != ( const QuaternionD& q) const {return w!=q.w || v!=q.v;};

	double LengthSq() const { return w*w + v.LengthSq();};

	Vector3d RotateVector(const Vector3d &v) const {
					QuaternionD q = (*this)*QuaternionD(0.0,v)*(-*this);
					return q.v;
					};

	double w;
	Vector3d v;
} QuaternionD;
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DESTINY_QUATERNION",
      "line": 3,
      "previous_branches": []
    }
  ],
  "qualifiers": [
    "const",
    "const",
    "const",
    "const",
    "const",
    "const",
    "const",
    "const",
    "const",
    "const",
    "const",
    "const",
    "const",
    "const",
    "const",
    "const",
    "const",
    "const"
  ],
  "role": "declaration",
  "type": "struct QuaternionD\n{\npublic:\n    QuaternionD() : w(1.0) {};\n    QuaternionD( double _w, double _x, double _y, double _z ) {w = _w; v.x = _x; v.y = _y; v.z = _z;};\n\tQuaternionD(  Vector3d axis, double angle) { \n\t\tif(axis.LengthSq()!=1.0)\n\t\t\taxis.Normalize();\n\t\tw = cos(angle*0.5);\n\t\tv = sin(angle*0.5)*axis; };\n\tQuaternionD(  double _w, const Vector3d& _v) { w = _w; v = _v; };\n\n    // assignment operators\n    QuaternionD& operator += ( const QuaternionD& q) { w+=q.w; v+=q.v; return *this;};\n    QuaternionD& operator -= ( const QuaternionD& q) { w-=q.w; v-=q.v; return *this;};\n\n    // inverse operator\n    QuaternionD operator - () const { \n\t\t\t\treturn QuaternionD(w,-v)/LengthSq();\n\t\t\t};\n\n\tQuaternionD operator / (double c) const {\n\t\t\t\tc = 1.0/c;\n\t\t\t\treturn QuaternionD(w*c, v*c);\n\t\t\t\t};\n\n    // multiplication operators\n\tQuaternionD operator * (const QuaternionD& q) const {\n\t\treturn QuaternionD(\n             w * q.w - v.x * q.v.x - v.y * q.v.y - v.z * q.v.z,\n             w * q.v.x + v.x * q.w + v.y * q.v.z - v.z * q.v.y,\n             w * q.v.y + v.y * q.w + v.z * q.v.x - v.x * q.v.z,\n             w * q.v.z + v.z * q.w + v.x * q.v.y - v.y * q.v.x\n\t\t\t );\n\t};\n\n    QuaternionD operator + ( const QuaternionD& q) const { return QuaternionD(w+q.w, v+q.v);};\n    QuaternionD operator - ( const QuaternionD& q) const { return QuaternionD(w-q.w, v-q.v);};\n\n    bool operator == ( const QuaternionD& q) const  { return w==q.w && v==q.v;};\n    bool operator != ( const QuaternionD& q) const {return w!=q.w || v!=q.v;};\n\n\tdouble LengthSq() const { return w*w + v.LengthSq();};\n\n\tVector3d RotateVector(const Vector3d &v) const {\n\t\t\t\t\tQuaternionD q = (*this)*QuaternionD(0.0,v)*(-*this);\n\t\t\t\t\treturn q.v;\n\t\t\t\t\t};\n\n\tdouble w;\n\tVector3d v;\n}"
}
```
