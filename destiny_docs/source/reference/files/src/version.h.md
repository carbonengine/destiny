# src/version.h

Source SHA-256: `c3f96d0c1bb042d8b962d55de3b36aaa15e5af7e9d008417ea72122cf1de3b60`

[Catalog](../../index.md)

<a id="s-fe5df01472c6abb06f34d739"></a>

## "windows.h"

**include** · `s-fe5df01472c6abb06f34d739`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/version.h#L3">Original source, line 3</a>

```cpp
#include "windows.h"
```

```text
// Copyright © 2014 CCP ehf.
```

<a id="s-96b13b28f9762f25a4a750ba"></a>

## EVEFILEDESC

**macro\_definition** · `s-96b13b28f9762f25a4a750ba`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/version.h#L5">Original source, line 5</a>

```cpp
#define EVEFILEDESC "CCP Destiny Library\0"
```

```json
{
  "replacement": "\"CCP Destiny Library\\0\""
}
```

<a id="s-f7e2aaacc8608a41d895683d"></a>

## EVEINTFILENAME

**macro\_definition** · `s-f7e2aaacc8608a41d895683d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/version.h#L7">Original source, line 7</a>

```cpp
#define EVEINTFILENAME "destiny\0"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _DEBUG",
      "line": 6,
      "previous_branches": []
    }
  ],
  "replacement": "\"destiny\\0\""
}
```

<a id="s-d003965736c69a55815e6e07"></a>

## EVEFILENAME

**macro\_definition** · `s-d003965736c69a55815e6e07`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/version.h#L8">Original source, line 8</a>

```cpp
#define EVEFILENAME "destiny.dll\0"
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef _DEBUG",
      "line": 6,
      "previous_branches": []
    }
  ],
  "replacement": "\"destiny.dll\\0\""
}
```

<a id="s-9e26db3b95cfd752aee15b50"></a>

## EVEINTFILENAME

**macro\_definition** · `s-9e26db3b95cfd752aee15b50`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/version.h#L10">Original source, line 10</a>

```cpp
#define EVEINTFILENAME "destiny_d\0"
```

```json
{
  "conditions": [
    {
      "directive": "#else",
      "line": 9,
      "previous_branches": [
        "#ifndef _DEBUG"
      ]
    }
  ],
  "replacement": "\"destiny_d\\0\""
}
```

<a id="s-b117c544d22a6b667bf2712a"></a>

## EVEFILENAME

**macro\_definition** · `s-b117c544d22a6b667bf2712a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/version.h#L11">Original source, line 11</a>

```cpp
#define EVEFILENAME "destiny_d.dll\0"
```

```json
{
  "conditions": [
    {
      "directive": "#else",
      "line": 9,
      "previous_branches": [
        "#ifndef _DEBUG"
      ]
    }
  ],
  "replacement": "\"destiny_d.dll\\0\""
}
```

<a id="s-ab8d686d193b148043be0b19"></a>

## EVEFILETYPE

**macro\_definition** · `s-ab8d686d193b148043be0b19`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/version.h#L13">Original source, line 13</a>

```cpp
#define EVEFILETYPE VFT_DLL
```

```json
{
  "replacement": "VFT_DLL"
}
```

<a id="s-5f86a3efe4e5998a91938c90"></a>

## "autoversion.h"

**include** · `s-5f86a3efe4e5998a91938c90`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/version.h#L15">Original source, line 15</a>

```cpp
#include "autoversion.h"
```

```text
//standard file version thing
```

<a id="s-35e927b2dc22b37be98e346e"></a>

## \<../version/evebuildver.h\>

**include** · `s-35e927b2dc22b37be98e346e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/version.h#L17">Original source, line 17</a>

```cpp
#include <../version/evebuildver.h>
```

```text
//standard file version thing
```
