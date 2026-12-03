# src/StdAfx.cpp

Source SHA-256: `d41b2f5a079a76ee0a878f727b0e6df521f4bef8d85b185d9e9acdac7281fced`

[Catalog](../../index.md)

<a id="s-a343d2f59225c7463cff2e15"></a>

## "StdAfx.h"

**include** · `s-a343d2f59225c7463cff2e15`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.cpp#L7">Original source, line 7</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2014 CCP ehf.
```

```text
// stdafx.cpp : source file that includes just the standard includes
```

```text
//	destiny.pch will be the pre-compiled header
```

```text
//	stdafx.obj will contain the pre-compiled type information
```

<a id="s-b184334dd0b7ede6e57e31c9"></a>

## \<exception\>

**include** · `s-b184334dd0b7ede6e57e31c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.cpp#L14">Original source, line 14</a>

```cpp
#include <exception>
```

```json
{
  "conditions": [
    {
      "directive": "#if !_HAS_EXCEPTIONS",
      "line": 12,
      "previous_branches": []
    }
  ]
}
```

```text
// throw -- terminate on thrown exception REPLACEABLE
```

<a id="s-e55fa6e997b3c11b1261440c"></a>

## \_STD\_BEGIN

**macro\_use** · `s-e55fa6e997b3c11b1261440c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.cpp#L15">Original source, line 15</a>

```cpp
_STD_BEGIN
```

```json
{
  "conditions": [
    {
      "directive": "#if !_HAS_EXCEPTIONS",
      "line": 12,
      "previous_branches": []
    }
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-38fd6bd2d1eb45d9ec491076"></a>

## \_CRTIMP2

**macro\_use** · `s-38fd6bd2d1eb45d9ec491076`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.cpp#L17">Original source, line 17</a>

```cpp
_CRTIMP2
```

```json
{
  "conditions": [
    {
      "directive": "#if !_HAS_EXCEPTIONS",
      "line": 12,
      "previous_branches": []
    }
  ],
  "opaque_scope": "_STD_BEGIN (unexpanded)",
  "resolution": "recognized_source_form"
}
```

<a id="s-d49f4065ac87194db9d58612"></a>

## \_Raise\_handler

**variable** · `s-d49f4065ac87194db9d58612`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.cpp#L17">Original source, line 17</a>

```cpp
_Prhand _Raise_handler = 0;
```

```json
{
  "conditions": [
    {
      "directive": "#if !_HAS_EXCEPTIONS",
      "line": 12,
      "previous_branches": []
    }
  ],
  "initializer": "0",
  "opaque_scope": "_STD_BEGIN (unexpanded)",
  "role": "declaration",
  "type": "_Prhand"
}
```

```text
// define raise handler pointer as null
```

<a id="s-9eedee47ee961fad42609a87"></a>

## \_CRTIMP2

**macro\_use** · `s-9eedee47ee961fad42609a87`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.cpp#L19">Original source, line 19</a>

```cpp
_CRTIMP2
```

```json
{
  "conditions": [
    {
      "directive": "#if !_HAS_EXCEPTIONS",
      "line": 12,
      "previous_branches": []
    }
  ],
  "opaque_scope": "_STD_BEGIN (unexpanded)",
  "resolution": "recognized_source_form"
}
```

<a id="s-38b860537aec02af192dece0"></a>

## \_Throw

**function** · `s-38b860537aec02af192dece0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.cpp#L19">Original source, line 19</a>

```cpp
void __cdecl _Throw(const exception& ex)
```

```json
{
  "conditions": [
    {
      "directive": "#if !_HAS_EXCEPTIONS",
      "line": 12,
      "previous_branches": []
    }
  ],
  "opaque_scope": "_STD_BEGIN (unexpanded)",
  "parameters": [
    {
      "default": "",
      "name": "ex",
      "spelling": "const exception& ex",
      "type": "const exception&"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-7076ea2f50a1891d35307c42"></a>

## \_\_cdecl

**macro\_use** · `s-7076ea2f50a1891d35307c42`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.cpp#L19">Original source, line 19</a>

Enclosing declaration: [\_Throw](StdAfx.cpp.md#s-38b860537aec02af192dece0)

```cpp
__cdecl
```

```json
{
  "conditions": [
    {
      "directive": "#if !_HAS_EXCEPTIONS",
      "line": 12,
      "previous_branches": []
    }
  ],
  "opaque_scope": "_STD_BEGIN (unexpanded)",
  "resolution": "recognized_source_form"
}
```

<a id="s-fbf1046f2d02270f4778f364"></a>

## ex

**parameter** · `s-fbf1046f2d02270f4778f364`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.cpp#L19">Original source, line 19</a>

Enclosing declaration: [\_Throw](StdAfx.cpp.md#s-38b860537aec02af192dece0)

```cpp
const exception& ex
```

```json
{
  "conditions": [
    {
      "directive": "#if !_HAS_EXCEPTIONS",
      "line": 12,
      "previous_branches": []
    }
  ],
  "opaque_scope": "_STD_BEGIN (unexpanded)",
  "type": "exception"
}
```

<a id="s-d92bd30ef58c788a9dde929d"></a>

## CCP\_ASSERT

**macro\_use** · `s-d92bd30ef58c788a9dde929d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.cpp#L21">Original source, line 21</a>

Enclosing declaration: [\_Throw](StdAfx.cpp.md#s-38b860537aec02af192dece0)

```cpp
CCP_ASSERT(0)
```

```json
{
  "arguments": [
    "0"
  ],
  "conditions": [
    {
      "directive": "#if !_HAS_EXCEPTIONS",
      "line": 12,
      "previous_branches": []
    }
  ],
  "opaque_scope": "_STD_BEGIN (unexpanded)",
  "resolution": "recognized_source_form"
}
```

<a id="s-139c70441c202bb91ecc4fd2"></a>

## \_STD\_END

**macro\_use** · `s-139c70441c202bb91ecc4fd2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.cpp#L23">Original source, line 23</a>

```cpp
_STD_END
```

```json
{
  "conditions": [
    {
      "directive": "#if !_HAS_EXCEPTIONS",
      "line": 12,
      "previous_branches": []
    }
  ],
  "opaque_scope": "_STD_BEGIN (unexpanded)",
  "resolution": "recognized_source_form"
}
```
