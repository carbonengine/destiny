# src/StdAfx.h

Source SHA-256: `899ba5bbf4bcf11d57e577cd15e8a92bd8963464dc41591628e95286f0ea02d7`

[Catalog](../../index.md)

<a id="s-a1f047536d99bf5272b4e19d"></a>

## AFX\_STDAFX\_H\_\_A66F166E\_1592\_4E0F\_8679\_63123BFECD49\_\_INCLUDED\_

**macro\_definition** · `s-a1f047536d99bf5272b4e19d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L9">Original source, line 9</a>

```cpp
#define AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    }
  ]
}
```

<a id="s-23167d6055b6a5d675f96a29"></a>

## once

**directive** · `s-23167d6055b6a5d675f96a29`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L12">Original source, line 12</a>

```cpp
#pragma once
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    },
    {
      "directive": "#if _MSC_VER > 1000",
      "line": 11,
      "previous_branches": []
    }
  ]
}
```

<a id="s-fd6e62db78e6db931e506d32"></a>

## NOMINMAX

**macro\_definition** · `s-fd6e62db78e6db931e506d32`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L15">Original source, line 15</a>

```cpp
#define NOMINMAX
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    }
  ]
}
```

<a id="s-821f5c7cab87637fff9958e2"></a>

## VC\_EXTRALEAN

**macro\_definition** · `s-821f5c7cab87637fff9958e2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L18">Original source, line 18</a>

```cpp
#define VC_EXTRALEAN		// Exclude rarely-used stuff from Windows headers
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    }
  ]
}
```

```text
// Insert your headers here
```

<a id="s-938c23ff01e18deae6229475"></a>

## \_HAS\_EXCEPTIONS

**macro\_definition** · `s-938c23ff01e18deae6229475`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L22">Original source, line 22</a>

```cpp
#define _HAS_EXCEPTIONS 0
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    },
    {
      "directive": "#if (_MSC_VER < 1400 && !_DLL) && (_MSC_VER >= 1400 && _DLL)",
      "line": 20,
      "previous_branches": []
    }
  ],
  "replacement": "0"
}
```

```text
// Not using c++ exceptions
```

<a id="s-c82cf84dee6628d15667b8b2"></a>

## \<exception\>

**include** · `s-c82cf84dee6628d15667b8b2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L24">Original source, line 24</a>

```cpp
#include <exception>
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    },
    {
      "directive": "#if (_MSC_VER < 1400 && !_DLL) && (_MSC_VER >= 1400 && _DLL)",
      "line": 20,
      "previous_branches": []
    }
  ]
}
```

<a id="s-13f7d4b44d8376982073aada"></a>

## std::exception

**using** · `s-13f7d4b44d8376982073aada`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L25">Original source, line 25</a>

```cpp
using std::exception;
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    },
    {
      "directive": "#if (_MSC_VER < 1400 && !_DLL) && (_MSC_VER >= 1400 && _DLL)",
      "line": 20,
      "previous_branches": []
    }
  ]
}
```

<a id="s-3c904240c79f246458d48610"></a>

## \_HAS\_EXCEPTIONS

**macro\_definition** · `s-3c904240c79f246458d48610`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L27">Original source, line 27</a>

```cpp
#define _HAS_EXCEPTIONS 1
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    },
    {
      "directive": "#else",
      "line": 26,
      "previous_branches": [
        "#if (_MSC_VER < 1400 && !_DLL) && (_MSC_VER >= 1400 && _DLL)"
      ]
    }
  ],
  "replacement": "1"
}
```

<a id="s-b1b2068f6480c7e119975a70"></a>

## \<CcpMath.h\>

**include** · `s-b1b2068f6480c7e119975a70`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L30">Original source, line 30</a>

```cpp
#include <CcpMath.h>
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    }
  ]
}
```

<a id="s-148e89072330779d097c8594"></a>

## BLUE\_OVERRIDE\_VECTOR\_TYPES

**macro\_definition** · `s-148e89072330779d097c8594`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L32">Original source, line 32</a>

```cpp
#define BLUE_OVERRIDE_VECTOR_TYPES 1
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    }
  ],
  "replacement": "1"
}
```

<a id="s-368c226ed38832525dccc7d0"></a>

## \<BlueExposure.h\>

**include** · `s-368c226ed38832525dccc7d0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L33">Original source, line 33</a>

```cpp
#include <BlueExposure.h>
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    }
  ]
}
```

<a id="s-7a89ca3908647fac9015e412"></a>

## \<Blue.h\>

**include** · `s-7a89ca3908647fac9015e412`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L34">Original source, line 34</a>

```cpp
#include <Blue.h>
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    }
  ]
}
```

<a id="s-b805103a507ea11f7073db9d"></a>

## "destinyId.h"

**include** · `s-b805103a507ea11f7073db9d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L36">Original source, line 36</a>

```cpp
#include "destinyId.h"
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    }
  ]
}
```

<a id="s-d4eee3785227ae508ce78131"></a>

## \<IBluePython.h\>

**include** · `s-d4eee3785227ae508ce78131`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L37">Original source, line 37</a>

```cpp
#include <IBluePython.h>
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    }
  ]
}
```

<a id="s-8db9bef676985fe62f856c6f"></a>

## \<IBlueOS.h\>

**include** · `s-8db9bef676985fe62f856c6f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L38">Original source, line 38</a>

```cpp
#include <IBlueOS.h>
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    }
  ]
}
```

<a id="s-138b211ee9abf3223448d7e4"></a>

## "IBluePersist.h"

**include** · `s-138b211ee9abf3223448d7e4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L39">Original source, line 39</a>

```cpp
#include "IBluePersist.h"
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    }
  ]
}
```

<a id="s-469c0325505850e55f18d004"></a>

## "BlueStatistics.h"

**include** · `s-469c0325505850e55f18d004`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/StdAfx.h#L41">Original source, line 41</a>

```cpp
#include "BlueStatistics.h"
```

```json
{
  "conditions": [
    {
      "directive": "#if !defined(AFX_STDAFX_H__A66F166E_1592_4E0F_8679_63123BFECD49__INCLUDED_)",
      "line": 8,
      "previous_branches": []
    }
  ]
}
```
