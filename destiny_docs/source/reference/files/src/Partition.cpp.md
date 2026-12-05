# src/Partition.cpp

Source SHA-256: `ed46c5caaf1e2fd926ddb63b3021a4c5034c6a2b67f67ab2ec2a391798a44677`

[Catalog](../../index.md)

<a id="s-09c6d519a010852f639e5e6c"></a>

## "StdAfx.h"

**include** · `s-09c6d519a010852f639e5e6c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L3">Original source, line 3</a>

```cpp
#include "StdAfx.h"
```

```text
// Copyright © 2014 CCP ehf.
```

<a id="s-89999a67ed36b258b80a47de"></a>

## "Partition.h"

**include** · `s-89999a67ed36b258b80a47de`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L4">Original source, line 4</a>

```cpp
#include "Partition.h"
```

<a id="s-c5ab98efdc324e6a82e2583d"></a>

## "Box.h"

**include** · `s-c5ab98efdc324e6a82e2583d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L5">Original source, line 5</a>

```cpp
#include "Box.h"
```

<a id="s-07b54128f2f8126c69848cc5"></a>

## "Ball.h"

**include** · `s-07b54128f2f8126c69848cc5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L6">Original source, line 6</a>

```cpp
#include "Ball.h"
```

<a id="s-4017ac33895d441f64dbef18"></a>

## "Ballpark.h"

**include** · `s-4017ac33895d441f64dbef18`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L7">Original source, line 7</a>

```cpp
#include "Ballpark.h"
```

<a id="s-583110809d91e5197b10192c"></a>

## s\_chPart

**variable** · `s-583110809d91e5197b10192c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L9">Original source, line 9</a>

```cpp
static CcpLogChannel_t s_chPart = CCP_LOG_DEFINE_CHANNEL( "Partition" );
```

```json
{
  "initializer": "CCP_LOG_DEFINE_CHANNEL( \"Partition\" )",
  "qualifiers": [
    "static"
  ],
  "role": "declaration",
  "type": "CcpLogChannel_t"
}
```

<a id="s-4cb0fac89eff865a57641311"></a>

## CCP\_LOG\_DEFINE\_CHANNEL

**macro\_use** · `s-4cb0fac89eff865a57641311`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L9">Original source, line 9</a>

Enclosing declaration: [s\_chPart](Partition.cpp.md#s-583110809d91e5197b10192c)

```cpp
CCP_LOG_DEFINE_CHANNEL( "Partition" )
```

```json
{
  "arguments": [
    "\"Partition\""
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-33b78590e6cb51320fc4550e"></a>

## collisionCase1

**variable** · `s-33b78590e6cb51320fc4550e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L14">Original source, line 14</a>

```cpp
Partition::NearbyCriteria collisionCase1(1), collisionCase3(3);
```

```json
{
  "initializer": "(1)",
  "role": "declaration",
  "type": "Partition::NearbyCriteria"
}
```

```text
// constant filter objects for getting nearby balls corresponding to the two static collision cases:
```

```text
//  1) exclude cloaked balls only, and 3) exclude cloaked and missile balls. See GetCollisionCandidates
```

<a id="s-975270e00b396e48bcc52b03"></a>

## collisionCase3

**variable** · `s-975270e00b396e48bcc52b03`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L14">Original source, line 14</a>

```cpp
Partition::NearbyCriteria collisionCase1(1), collisionCase3(3);
```

```json
{
  "initializer": "(3)",
  "role": "declaration",
  "type": "Partition::NearbyCriteria"
}
```

```text
// constant filter objects for getting nearby balls corresponding to the two static collision cases:
```

```text
//  1) exclude cloaked balls only, and 3) exclude cloaked and missile balls. See GetCollisionCandidates
```

<a id="s-52a394c6a1446e337729b17f"></a>

## Partition::Partition

**constructor** · `s-52a394c6a1446e337729b17f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L19">Original source, line 19</a>

```cpp
Partition::Partition():
    mNumberOfLevels(8),
    mGridUnit(480.0) // base unit of small-scale partition
```

```json
{
  "role": "definition"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Partition constructor
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-c6e8e832cff8dc91fe9aba54"></a>

## bigbox

**local** · `s-c6e8e832cff8dc91fe9aba54`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L26">Original source, line 26</a>

Enclosing declaration: [Partition::Partition](Partition.cpp.md#s-52a394c6a1446e337729b17f)

```cpp
double bigbox = (1 << (2*mNumberOfLevels))*mGridUnit*0.25;
```

```json
{
  "initializer": "(1 << (2*mNumberOfLevels))*mGridUnit*0.25",
  "role": "declaration",
  "type": "double"
}
```

```text
// create as many grids as there are scales in the partition
```

```text
// Initialize lookup vectors
```

<a id="s-36c26eabc7a9ce484b3642a1"></a>

## width

**local** · `s-36c26eabc7a9ce484b3642a1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L27">Original source, line 27</a>

Enclosing declaration: [Partition::Partition](Partition.cpp.md#s-52a394c6a1446e337729b17f)

```cpp
double width;
```

```json
{
  "role": "declaration",
  "type": "double"
}
```

<a id="s-42c64ffd88b37572bd38e7af"></a>

## grid

**local** · `s-42c64ffd88b37572bd38e7af`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L28">Original source, line 28</a>

Enclosing declaration: [Partition::Partition](Partition.cpp.md#s-52a394c6a1446e337729b17f)

```cpp
int64_t grid;
```

```json
{
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-d7248ca46bc25cd40c8029d6"></a>

## i

**local** · `s-d7248ca46bc25cd40c8029d6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L29">Original source, line 29</a>

Enclosing declaration: [Partition::Partition](Partition.cpp.md#s-52a394c6a1446e337729b17f)

```cpp
int i=0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-43e4e501239c96a30ca201aa"></a>

## Partition::GetBoxKey

**method** · `s-43e4e501239c96a30ca201aa`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L42">Original source, line 42</a>

```cpp
void Partition::GetBoxKey(const Vector3d& pos, long level, int64_t& ix, int64_t& iy, int64_t& iz)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "pos",
      "spelling": "const Vector3d& pos",
      "type": "const Vector3d&"
    },
    {
      "default": "",
      "name": "level",
      "spelling": "long level",
      "type": "long"
    },
    {
      "default": "",
      "name": "ix",
      "spelling": "int64_t& ix",
      "type": "int64_t&"
    },
    {
      "default": "",
      "name": "iy",
      "spelling": "int64_t& iy",
      "type": "int64_t&"
    },
    {
      "default": "",
      "name": "iz",
      "spelling": "int64_t& iz",
      "type": "int64_t&"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-89c759069c19de820084927d"></a>

## pos

**parameter** · `s-89c759069c19de820084927d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L42">Original source, line 42</a>

Enclosing declaration: [Partition::GetBoxKey](Partition.cpp.md#s-43e4e501239c96a30ca201aa)

```cpp
const Vector3d& pos
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-26b2ba694bd5616de12b3061"></a>

## level

**parameter** · `s-26b2ba694bd5616de12b3061`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L42">Original source, line 42</a>

Enclosing declaration: [Partition::GetBoxKey](Partition.cpp.md#s-43e4e501239c96a30ca201aa)

```cpp
long level
```

```json
{
  "type": "long"
}
```

<a id="s-c67486ca7fe50a5f29470b37"></a>

## ix

**parameter** · `s-c67486ca7fe50a5f29470b37`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L42">Original source, line 42</a>

Enclosing declaration: [Partition::GetBoxKey](Partition.cpp.md#s-43e4e501239c96a30ca201aa)

```cpp
int64_t& ix
```

```json
{
  "type": "int64_t"
}
```

<a id="s-261eab9a7b38f2a94bdbe4c9"></a>

## iy

**parameter** · `s-261eab9a7b38f2a94bdbe4c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L42">Original source, line 42</a>

Enclosing declaration: [Partition::GetBoxKey](Partition.cpp.md#s-43e4e501239c96a30ca201aa)

```cpp
int64_t& iy
```

```json
{
  "type": "int64_t"
}
```

<a id="s-4e3a9ce13293618fe4b47071"></a>

## iz

**parameter** · `s-4e3a9ce13293618fe4b47071`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L42">Original source, line 42</a>

Enclosing declaration: [Partition::GetBoxKey](Partition.cpp.md#s-43e4e501239c96a30ca201aa)

```cpp
int64_t& iz
```

```json
{
  "type": "int64_t"
}
```

<a id="s-740c07df0c38b22699916dd6"></a>

## boxWidth

**local** · `s-740c07df0c38b22699916dd6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L52">Original source, line 52</a>

Enclosing declaration: [Partition::GetBoxKey](Partition.cpp.md#s-43e4e501239c96a30ca201aa)

```cpp
double boxWidth = mLevelWidth[level];
```

```json
{
  "initializer": "mLevelWidth[level]",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-554524abdb9bad8398955b42"></a>

## fac

**local** · `s-554524abdb9bad8398955b42`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L53">Original source, line 53</a>

Enclosing declaration: [Partition::GetBoxKey](Partition.cpp.md#s-43e4e501239c96a30ca201aa)

```cpp
double fac = 1.0 / boxWidth;
```

```json
{
  "initializer": "1.0 / boxWidth",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-70d573b7e9d2bf45cacefc0b"></a>

## n

**local** · `s-70d573b7e9d2bf45cacefc0b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L54">Original source, line 54</a>

Enclosing declaration: [Partition::GetBoxKey](Partition.cpp.md#s-43e4e501239c96a30ca201aa)

```cpp
int64_t n = mLevelGrid[level];
```

```json
{
  "initializer": "mLevelGrid[level]",
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-e3385d113adc64cb817b8cf9"></a>

## Partition::GetBox

**method** · `s-e3385d113adc64cb817b8cf9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L64">Original source, line 64</a>

```cpp
Box* Partition::GetBox(int64_t ix, int64_t iy, int64_t iz,  long level)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "ix",
      "spelling": "int64_t ix",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "iy",
      "spelling": "int64_t iy",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "iz",
      "spelling": "int64_t iz",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "level",
      "spelling": "long level",
      "type": "long"
    }
  ],
  "role": "definition",
  "type": "Box"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Box Factory numero uno
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-eba4fc2bf3bf878db74a3809"></a>

## ix

**parameter** · `s-eba4fc2bf3bf878db74a3809`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L64">Original source, line 64</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e3385d113adc64cb817b8cf9)

```cpp
int64_t ix
```

```json
{
  "type": "int64_t"
}
```

<a id="s-13d268b80313794cec66f613"></a>

## iy

**parameter** · `s-13d268b80313794cec66f613`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L64">Original source, line 64</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e3385d113adc64cb817b8cf9)

```cpp
int64_t iy
```

```json
{
  "type": "int64_t"
}
```

<a id="s-5e4c825d989b03a66ddea1cc"></a>

## iz

**parameter** · `s-5e4c825d989b03a66ddea1cc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L64">Original source, line 64</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e3385d113adc64cb817b8cf9)

```cpp
int64_t iz
```

```json
{
  "type": "int64_t"
}
```

<a id="s-1c2c9293eac65f850189de08"></a>

## level

**parameter** · `s-1c2c9293eac65f850189de08`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L64">Original source, line 64</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e3385d113adc64cb817b8cf9)

```cpp
long level
```

```json
{
  "type": "long"
}
```

<a id="s-859edb32207faac2f39a7d98"></a>

## box

**local** · `s-859edb32207faac2f39a7d98`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L66">Original source, line 66</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e3385d113adc64cb817b8cf9)

```cpp
Box *box;
```

```json
{
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-bc46b089153976f2cf10a9a8"></a>

## n

**local** · `s-bc46b089153976f2cf10a9a8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L73">Original source, line 73</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e3385d113adc64cb817b8cf9)

```cpp
int64_t n = mLevelGrid[level];
```

```json
{
  "initializer": "mLevelGrid[level]",
  "role": "declaration",
  "type": "int64_t"
}
```

```text
// Find the number of grid divisions for this level
```

```text
// Basically mGridBase elevated to the power of levels
```

<a id="s-11b7b24979e12b1d666b1925"></a>

## Partition::CheckBox

**method** · `s-11b7b24979e12b1d666b1925`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L87">Original source, line 87</a>

```cpp
Box* Partition::CheckBox(int64_t ix, int64_t iy, int64_t iz,  long level)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "ix",
      "spelling": "int64_t ix",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "iy",
      "spelling": "int64_t iy",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "iz",
      "spelling": "int64_t iz",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "level",
      "spelling": "long level",
      "type": "long"
    }
  ],
  "role": "definition",
  "type": "Box"
}
```

<a id="s-0c2fa4673c40d3ca8d61f857"></a>

## ix

**parameter** · `s-0c2fa4673c40d3ca8d61f857`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L87">Original source, line 87</a>

Enclosing declaration: [Partition::CheckBox](Partition.cpp.md#s-11b7b24979e12b1d666b1925)

```cpp
int64_t ix
```

```json
{
  "type": "int64_t"
}
```

<a id="s-ab222235cda5213050332b8f"></a>

## iy

**parameter** · `s-ab222235cda5213050332b8f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L87">Original source, line 87</a>

Enclosing declaration: [Partition::CheckBox](Partition.cpp.md#s-11b7b24979e12b1d666b1925)

```cpp
int64_t iy
```

```json
{
  "type": "int64_t"
}
```

<a id="s-f3b4232fe2e9cbec5010e1e9"></a>

## iz

**parameter** · `s-f3b4232fe2e9cbec5010e1e9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L87">Original source, line 87</a>

Enclosing declaration: [Partition::CheckBox](Partition.cpp.md#s-11b7b24979e12b1d666b1925)

```cpp
int64_t iz
```

```json
{
  "type": "int64_t"
}
```

<a id="s-e119091ba87974832747fc54"></a>

## level

**parameter** · `s-e119091ba87974832747fc54`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L87">Original source, line 87</a>

Enclosing declaration: [Partition::CheckBox](Partition.cpp.md#s-11b7b24979e12b1d666b1925)

```cpp
long level
```

```json
{
  "type": "long"
}
```

<a id="s-2e15dabbda3e1d7cef899362"></a>

## n

**local** · `s-2e15dabbda3e1d7cef899362`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L94">Original source, line 94</a>

Enclosing declaration: [Partition::CheckBox](Partition.cpp.md#s-11b7b24979e12b1d666b1925)

```cpp
int64_t n = mLevelGrid[level];
```

```json
{
  "initializer": "mLevelGrid[level]",
  "role": "declaration",
  "type": "int64_t"
}
```

```text
// Find the number of grid divisions for this level
```

```text
// Basically mGridBase elevated to the power of levels
```

<a id="s-0869864921055a888e3f08c0"></a>

## srcIt

**local** · `s-0869864921055a888e3f08c0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L96">Original source, line 96</a>

Enclosing declaration: [Partition::CheckBox](Partition.cpp.md#s-11b7b24979e12b1d666b1925)

```cpp
MapOfBoxes::iterator srcIt = mLevels[level].find(Key(ix,iy,iz,n));
```

```json
{
  "initializer": "mLevels[level].find(Key(ix,iy,iz,n))",
  "role": "declaration",
  "type": "MapOfBoxes::iterator"
}
```

<a id="s-e4b326b6d66507e7c8cd6a64"></a>

## Partition::GetBox

**method** · `s-e4b326b6d66507e7c8cd6a64`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L108">Original source, line 108</a>

```cpp
Box* Partition::GetBox(double radius, const Vector3d& pos, bool create)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "radius",
      "spelling": "double radius",
      "type": "double"
    },
    {
      "default": "",
      "name": "pos",
      "spelling": "const Vector3d& pos",
      "type": "const Vector3d&"
    },
    {
      "default": "",
      "name": "create",
      "spelling": "bool create",
      "type": "bool"
    }
  ],
  "role": "definition",
  "type": "Box"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Box Factory numero dos
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-d0f9af9d1f89a184690e908b"></a>

## radius

**parameter** · `s-d0f9af9d1f89a184690e908b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L108">Original source, line 108</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e4b326b6d66507e7c8cd6a64)

```cpp
double radius
```

```json
{
  "type": "double"
}
```

<a id="s-41e398da01bac18975cf1062"></a>

## pos

**parameter** · `s-41e398da01bac18975cf1062`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L108">Original source, line 108</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e4b326b6d66507e7c8cd6a64)

```cpp
const Vector3d& pos
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-8a03176959acddaf81f81a06"></a>

## create

**parameter** · `s-8a03176959acddaf81f81a06`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L108">Original source, line 108</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e4b326b6d66507e7c8cd6a64)

```cpp
bool create
```

```json
{
  "type": "bool"
}
```

<a id="s-abb755420028ee16c1bcc884"></a>

## level

**local** · `s-abb755420028ee16c1bcc884`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L111">Original source, line 111</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e4b326b6d66507e7c8cd6a64)

```cpp
int level = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

```text
// Find myself a level
```

<a id="s-589d7b89083ab9929a0a9455"></a>

## i

**local** · `s-589d7b89083ab9929a0a9455`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L113">Original source, line 113</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e4b326b6d66507e7c8cd6a64)

```cpp
int i=0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-41e87da8733292eb43f184e9"></a>

## boxWidth

**local** · `s-41e87da8733292eb43f184e9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L121">Original source, line 121</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e4b326b6d66507e7c8cd6a64)

```cpp
double boxWidth = mLevelWidth[level];
```

```json
{
  "initializer": "mLevelWidth[level]",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-4d50a4ab8018fac3235aaeb3"></a>

## fac

**local** · `s-4d50a4ab8018fac3235aaeb3`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L122">Original source, line 122</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e4b326b6d66507e7c8cd6a64)

```cpp
double fac = 1.0/boxWidth;
```

```json
{
  "initializer": "1.0/boxWidth",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-6fd157ad29442c6abcb24d01"></a>

## n

**local** · `s-6fd157ad29442c6abcb24d01`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L123">Original source, line 123</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e4b326b6d66507e7c8cd6a64)

```cpp
int64_t n = mLevelGrid[level];
```

```json
{
  "initializer": "mLevelGrid[level]",
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-1853cab80c2a754d548870b0"></a>

## ix

**local** · `s-1853cab80c2a754d548870b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L126">Original source, line 126</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e4b326b6d66507e7c8cd6a64)

```cpp
int64_t ix = int64_t((pos.x+0.5*boxWidth*n)*fac);
```

```json
{
  "initializer": "int64_t((pos.x+0.5*boxWidth*n)*fac)",
  "role": "declaration",
  "type": "int64_t"
}
```

```text
// Given that level, lets find where we are positioned
```

<a id="s-6441f1e65be323aba7d12061"></a>

## iy

**local** · `s-6441f1e65be323aba7d12061`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L127">Original source, line 127</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e4b326b6d66507e7c8cd6a64)

```cpp
int64_t iy = int64_t((pos.y+0.5*boxWidth*n)*fac);
```

```json
{
  "initializer": "int64_t((pos.y+0.5*boxWidth*n)*fac)",
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-2fbb2ada11a66f104ae2262a"></a>

## iz

**local** · `s-2fbb2ada11a66f104ae2262a`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L128">Original source, line 128</a>

Enclosing declaration: [Partition::GetBox](Partition.cpp.md#s-e4b326b6d66507e7c8cd6a64)

```cpp
int64_t iz = int64_t((pos.z+0.5*boxWidth*n)*fac);
```

```json
{
  "initializer": "int64_t((pos.z+0.5*boxWidth*n)*fac)",
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-bade3979d678f54d7e84b5be"></a>

## Partition::GetExistingTopBox

**method** · `s-bade3979d678f54d7e84b5be`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L143">Original source, line 143</a>

```cpp
Box* Partition::GetExistingTopBox(const Vector3d& pos)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "pos",
      "spelling": "const Vector3d& pos",
      "type": "const Vector3d&"
    }
  ],
  "role": "definition",
  "type": "Box"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// GetExistingTopBox returns the top partition box for the coordinate, if it exists
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-35e1be5e83282e650ccf4593"></a>

## pos

**parameter** · `s-35e1be5e83282e650ccf4593`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L143">Original source, line 143</a>

Enclosing declaration: [Partition::GetExistingTopBox](Partition.cpp.md#s-bade3979d678f54d7e84b5be)

```cpp
const Vector3d& pos
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-c67b870aaaa6ccdc8b9a718e"></a>

## Partition::GetBoxCenter

**method** · `s-c67b870aaaa6ccdc8b9a718e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L152">Original source, line 152</a>

```cpp
void Partition::GetBoxCenter(int level,  Vector3d& pos)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "level",
      "spelling": "int level",
      "type": "int"
    },
    {
      "default": "",
      "name": "pos",
      "spelling": "Vector3d& pos",
      "type": "Vector3d&"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// Returns the center of the box corresponding to given coordinate for given level
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-709e8012cabcd74c7d53b6a8"></a>

## level

**parameter** · `s-709e8012cabcd74c7d53b6a8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L152">Original source, line 152</a>

Enclosing declaration: [Partition::GetBoxCenter](Partition.cpp.md#s-c67b870aaaa6ccdc8b9a718e)

```cpp
int level
```

```json
{
  "type": "int"
}
```

<a id="s-4c200f58731b7a61b548937b"></a>

## pos

**parameter** · `s-4c200f58731b7a61b548937b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L152">Original source, line 152</a>

Enclosing declaration: [Partition::GetBoxCenter](Partition.cpp.md#s-c67b870aaaa6ccdc8b9a718e)

```cpp
Vector3d& pos
```

```json
{
  "type": "Vector3d"
}
```

<a id="s-c8f60c7832edc8f1089e08e4"></a>

## boxWidth

**local** · `s-c8f60c7832edc8f1089e08e4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L154">Original source, line 154</a>

Enclosing declaration: [Partition::GetBoxCenter](Partition.cpp.md#s-c67b870aaaa6ccdc8b9a718e)

```cpp
double boxWidth = mLevelWidth[level];
```

```json
{
  "initializer": "mLevelWidth[level]",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-18c0ff4dc776aced30f5ce12"></a>

## fac

**local** · `s-18c0ff4dc776aced30f5ce12`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L155">Original source, line 155</a>

Enclosing declaration: [Partition::GetBoxCenter](Partition.cpp.md#s-c67b870aaaa6ccdc8b9a718e)

```cpp
double fac = 1.0/boxWidth;
```

```json
{
  "initializer": "1.0/boxWidth",
  "role": "declaration",
  "type": "double"
}
```

<a id="s-454938ec2f025edf97b1308c"></a>

## n

**local** · `s-454938ec2f025edf97b1308c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L156">Original source, line 156</a>

Enclosing declaration: [Partition::GetBoxCenter](Partition.cpp.md#s-c67b870aaaa6ccdc8b9a718e)

```cpp
int64_t n = mLevelGrid[level];
```

```json
{
  "initializer": "mLevelGrid[level]",
  "role": "declaration",
  "type": "int64_t"
}
```

<a id="s-b449e031ec9b5e82be3cbd1f"></a>

## Partition::GetSize

**method** · `s-b449e031ec9b5e82be3cbd1f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L168">Original source, line 168</a>

```cpp
int Partition::GetSize()
```

```json
{
  "role": "definition",
  "type": "int"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// GetSize returns the total number of active boxes at all levels
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-ad2e8292e800bf743df01e25"></a>

## sum

**local** · `s-ad2e8292e800bf743df01e25`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L170">Original source, line 170</a>

Enclosing declaration: [Partition::GetSize](Partition.cpp.md#s-b449e031ec9b5e82be3cbd1f)

```cpp
size_t sum = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "size_t"
}
```

<a id="s-7d4d9eed62f7c0ae00762983"></a>

## i

**local** · `s-7d4d9eed62f7c0ae00762983`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L171">Original source, line 171</a>

Enclosing declaration: [Partition::GetSize](Partition.cpp.md#s-b449e031ec9b5e82be3cbd1f)

```cpp
unsigned i = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "unsigned"
}
```

<a id="s-bc45d63151e0924f2f4adf1e"></a>

## Partition::GetTopmost

**method** · `s-bc45d63151e0924f2f4adf1e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L183">Original source, line 183</a>

```cpp
Box* Partition::GetTopmost(Box *box)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "box",
      "spelling": "Box *box",
      "type": "Box *"
    }
  ],
  "role": "definition",
  "type": "Box"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// GetTopmost returns the topmost box containing the given box
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-2bf4b9186240d26afd18f1c1"></a>

## box

**parameter** · `s-2bf4b9186240d26afd18f1c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L183">Original source, line 183</a>

Enclosing declaration: [Partition::GetTopmost](Partition.cpp.md#s-bc45d63151e0924f2f4adf1e)

```cpp
Box *box
```

```json
{
  "type": "Box"
}
```

<a id="s-32e9bb281053aca95d01b0a4"></a>

## Partition::GetOffsetBox

**method** · `s-32e9bb281053aca95d01b0a4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L200">Original source, line 200</a>

```cpp
Box* Partition::GetOffsetBox(Box *box,int64_t i,int64_t j,int64_t k)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "box",
      "spelling": "Box *box",
      "type": "Box *"
    },
    {
      "default": "",
      "name": "i",
      "spelling": "int64_t i",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "j",
      "spelling": "int64_t j",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "k",
      "spelling": "int64_t k",
      "type": "int64_t"
    }
  ],
  "role": "definition",
  "type": "Box"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// GetOffsetBox returns a box that is at the offset from the given box
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-4fadc2a8441c0451d2dc8b93"></a>

## box

**parameter** · `s-4fadc2a8441c0451d2dc8b93`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L200">Original source, line 200</a>

Enclosing declaration: [Partition::GetOffsetBox](Partition.cpp.md#s-32e9bb281053aca95d01b0a4)

```cpp
Box *box
```

```json
{
  "type": "Box"
}
```

<a id="s-c4cf957ff0852da097046e74"></a>

## i

**parameter** · `s-c4cf957ff0852da097046e74`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L200">Original source, line 200</a>

Enclosing declaration: [Partition::GetOffsetBox](Partition.cpp.md#s-32e9bb281053aca95d01b0a4)

```cpp
int64_t i
```

```json
{
  "type": "int64_t"
}
```

<a id="s-89c6d4063465dc401113e95b"></a>

## j

**parameter** · `s-89c6d4063465dc401113e95b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L200">Original source, line 200</a>

Enclosing declaration: [Partition::GetOffsetBox](Partition.cpp.md#s-32e9bb281053aca95d01b0a4)

```cpp
int64_t j
```

```json
{
  "type": "int64_t"
}
```

<a id="s-6237d3a94d66a4a346638ac5"></a>

## k

**parameter** · `s-6237d3a94d66a4a346638ac5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L200">Original source, line 200</a>

Enclosing declaration: [Partition::GetOffsetBox](Partition.cpp.md#s-32e9bb281053aca95d01b0a4)

```cpp
int64_t k
```

```json
{
  "type": "int64_t"
}
```

<a id="s-2765687395e5a3c0a5cbc193"></a>

## Partition::CheckOffsetBox

**method** · `s-2765687395e5a3c0a5cbc193`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L212">Original source, line 212</a>

```cpp
Box* Partition::CheckOffsetBox(Box *box,int64_t i,int64_t j,int64_t k)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "box",
      "spelling": "Box *box",
      "type": "Box *"
    },
    {
      "default": "",
      "name": "i",
      "spelling": "int64_t i",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "j",
      "spelling": "int64_t j",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "k",
      "spelling": "int64_t k",
      "type": "int64_t"
    }
  ],
  "role": "definition",
  "type": "Box"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// CheckOffsetBox returns the box at the offset from the given box iff it already exists
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-acadca05700da2af96408912"></a>

## box

**parameter** · `s-acadca05700da2af96408912`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L212">Original source, line 212</a>

Enclosing declaration: [Partition::CheckOffsetBox](Partition.cpp.md#s-2765687395e5a3c0a5cbc193)

```cpp
Box *box
```

```json
{
  "type": "Box"
}
```

<a id="s-3895ff164304957d764eaaf2"></a>

## i

**parameter** · `s-3895ff164304957d764eaaf2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L212">Original source, line 212</a>

Enclosing declaration: [Partition::CheckOffsetBox](Partition.cpp.md#s-2765687395e5a3c0a5cbc193)

```cpp
int64_t i
```

```json
{
  "type": "int64_t"
}
```

<a id="s-0df814382e58bffa30be2db2"></a>

## j

**parameter** · `s-0df814382e58bffa30be2db2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L212">Original source, line 212</a>

Enclosing declaration: [Partition::CheckOffsetBox](Partition.cpp.md#s-2765687395e5a3c0a5cbc193)

```cpp
int64_t j
```

```json
{
  "type": "int64_t"
}
```

<a id="s-44edf50525ca8c2836efd0b8"></a>

## k

**parameter** · `s-44edf50525ca8c2836efd0b8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L212">Original source, line 212</a>

Enclosing declaration: [Partition::CheckOffsetBox](Partition.cpp.md#s-2765687395e5a3c0a5cbc193)

```cpp
int64_t k
```

```json
{
  "type": "int64_t"
}
```

<a id="s-56a9e76771d62c4d0508ded2"></a>

## Partition::ClearTraversalFlag

**method** · `s-56a9e76771d62c4d0508ded2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L224">Original source, line 224</a>

```cpp
void Partition::ClearTraversalFlag()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// ClearTraversalFlag clears the bubble flag of all topmost boxes
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-99bf2eef4d1b2798075c996f"></a>

## boxIt

**local** · `s-99bf2eef4d1b2798075c996f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L226">Original source, line 226</a>

Enclosing declaration: [Partition::ClearTraversalFlag](Partition.cpp.md#s-56a9e76771d62c4d0508ded2)

```cpp
MapOfBoxes::iterator boxIt;
```

```json
{
  "role": "declaration",
  "type": "MapOfBoxes::iterator"
}
```

<a id="s-5d2cbe57afe3cb16cbf3786e"></a>

## Partition::DumpPartition

**method** · `s-5d2cbe57afe3cb16cbf3786e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L239">Original source, line 239</a>

```cpp
void Partition::DumpPartition()
```

```json
{
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// DumpPartition debug logs the content of all partitions
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-567469f8224d0183b1bb198f"></a>

## i

**local** · `s-567469f8224d0183b1bb198f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L241">Original source, line 241</a>

Enclosing declaration: [Partition::DumpPartition](Partition.cpp.md#s-5d2cbe57afe3cb16cbf3786e)

```cpp
int i=0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "int"
}
```

<a id="s-3eee34b0232d8b577b8cab9c"></a>

## it

**local** · `s-3eee34b0232d8b577b8cab9c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L243">Original source, line 243</a>

Enclosing declaration: [Partition::DumpPartition](Partition.cpp.md#s-5d2cbe57afe3cb16cbf3786e)

```cpp
MapOfBoxes::iterator it;
```

```json
{
  "role": "declaration",
  "type": "MapOfBoxes::iterator"
}
```

<a id="s-35d1e56265eb155a4c8f5725"></a>

## box

**local** · `s-35d1e56265eb155a4c8f5725`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L246">Original source, line 246</a>

Enclosing declaration: [Partition::DumpPartition](Partition.cpp.md#s-5d2cbe57afe3cb16cbf3786e)

```cpp
Box *box = it->second;
```

```json
{
  "initializer": "it->second",
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-013cc1403ad6941c21a4be46"></a>

## CCP\_LOG\_CH

**macro\_use** · `s-013cc1403ad6941c21a4be46`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L247">Original source, line 247</a>

Enclosing declaration: [Partition::DumpPartition](Partition.cpp.md#s-5d2cbe57afe3cb16cbf3786e)

```cpp
CCP_LOG_CH( s_chPart,"Level %d: %d balls and %d children in Box [%I64d,%I64d,%I64d]\n",i,box->balls.size(),box->mChildren.size(),box->mKey.ix,box->mKey.iy,box->mKey.iz)
```

```json
{
  "arguments": [
    "s_chPart",
    "\"Level %d: %d balls and %d children in Box [%I64d,%I64d,%I64d]\\n\"",
    "i",
    "box->balls.size()",
    "box->mChildren.size()",
    "box->mKey.ix",
    "box->mKey.iy",
    "box->mKey.iz"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-418c8b178a0f2adff33f6de2"></a>

## isNotMissile

**function** · `s-418c8b178a0f2adff33f6de2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L252">Original source, line 252</a>

```cpp
bool isNotMissile(Ball* ball)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "ball",
      "spelling": "Ball* ball",
      "type": "Ball*"
    }
  ],
  "role": "definition",
  "type": "bool"
}
```

<a id="s-2f69000533063478df83c05b"></a>

## ball

**parameter** · `s-2f69000533063478df83c05b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L252">Original source, line 252</a>

Enclosing declaration: [isNotMissile](Partition.cpp.md#s-418c8b178a0f2adff33f6de2)

```cpp
Ball* ball
```

```json
{
  "type": "Ball"
}
```

<a id="s-38fa24f13aa43ad71cc0d7f5"></a>

## Partition::ExplodeChildren

**method** · `s-38fa24f13aa43ad71cc0d7f5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L262">Original source, line 262</a>

```cpp
void Partition::ExplodeChildren(SortedSetOfBoxes &children, BoxVectorInsertor &ins)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "children",
      "spelling": "SortedSetOfBoxes &children",
      "type": "SortedSetOfBoxes &"
    },
    {
      "default": "",
      "name": "ins",
      "spelling": "BoxVectorInsertor &ins",
      "type": "BoxVectorInsertor &"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

```text
//---------------------------------------------------------------------------------------
```

```text
// ExplodeChildren recursively traverses a box's children list, accumuluting boxes on the way.
```

```text
//---------------------------------------------------------------------------------------
```

<a id="s-87dae88deed669dfc0a8c2a2"></a>

## children

**parameter** · `s-87dae88deed669dfc0a8c2a2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L262">Original source, line 262</a>

Enclosing declaration: [Partition::ExplodeChildren](Partition.cpp.md#s-38fa24f13aa43ad71cc0d7f5)

```cpp
SortedSetOfBoxes &children
```

```json
{
  "type": "SortedSetOfBoxes"
}
```

<a id="s-2a70fbf543c739c365584e79"></a>

## ins

**parameter** · `s-2a70fbf543c739c365584e79`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L262">Original source, line 262</a>

Enclosing declaration: [Partition::ExplodeChildren](Partition.cpp.md#s-38fa24f13aa43ad71cc0d7f5)

```cpp
BoxVectorInsertor &ins
```

```json
{
  "type": "BoxVectorInsertor"
}
```

<a id="s-f859517eef0d67fca2a70894"></a>

## it

**local** · `s-f859517eef0d67fca2a70894`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L264">Original source, line 264</a>

Enclosing declaration: [Partition::ExplodeChildren](Partition.cpp.md#s-38fa24f13aa43ad71cc0d7f5)

```cpp
SortedSetOfBoxes::iterator it;
```

```json
{
  "role": "declaration",
  "type": "SortedSetOfBoxes::iterator"
}
```

<a id="s-f0d7e3878820937019a3f97d"></a>

## box

**local** · `s-f0d7e3878820937019a3f97d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L265">Original source, line 265</a>

Enclosing declaration: [Partition::ExplodeChildren](Partition.cpp.md#s-38fa24f13aa43ad71cc0d7f5)

```cpp
Box *box;
```

```json
{
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-1323c75581f85860a2462e5d"></a>

## Partition::GetProximityCandidates

**method** · `s-1323c75581f85860a2462e5d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L283">Original source, line 283</a>

```cpp
void Partition::GetProximityCandidates(Ball* ball, VectorOfBalls& uni, VectorOfStaticCollidables& uniStat, bool isMaster)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "ball",
      "spelling": "Ball* ball",
      "type": "Ball*"
    },
    {
      "default": "",
      "name": "uni",
      "spelling": "VectorOfBalls& uni",
      "type": "VectorOfBalls&"
    },
    {
      "default": "",
      "name": "uniStat",
      "spelling": "VectorOfStaticCollidables& uniStat",
      "type": "VectorOfStaticCollidables&"
    },
    {
      "default": "",
      "name": "isMaster",
      "spelling": "bool isMaster",
      "type": "bool"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

```text
/*
    Wraps GetNearbyBalls for the context of proximity sensors
*/
```

<a id="s-33feada1188fe5d3cca53268"></a>

## ball

**parameter** · `s-33feada1188fe5d3cca53268`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L283">Original source, line 283</a>

Enclosing declaration: [Partition::GetProximityCandidates](Partition.cpp.md#s-1323c75581f85860a2462e5d)

```cpp
Ball* ball
```

```json
{
  "type": "Ball"
}
```

<a id="s-e99dce0c052199b9fed5d541"></a>

## uni

**parameter** · `s-e99dce0c052199b9fed5d541`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L283">Original source, line 283</a>

Enclosing declaration: [Partition::GetProximityCandidates](Partition.cpp.md#s-1323c75581f85860a2462e5d)

```cpp
VectorOfBalls& uni
```

```json
{
  "type": "VectorOfBalls"
}
```

<a id="s-b148a33304cb9c51e5854b4b"></a>

## uniStat

**parameter** · `s-b148a33304cb9c51e5854b4b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L283">Original source, line 283</a>

Enclosing declaration: [Partition::GetProximityCandidates](Partition.cpp.md#s-1323c75581f85860a2462e5d)

```cpp
VectorOfStaticCollidables& uniStat
```

```json
{
  "type": "VectorOfStaticCollidables"
}
```

<a id="s-c505c472dac88cbb31d5d886"></a>

## isMaster

**parameter** · `s-c505c472dac88cbb31d5d886`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L283">Original source, line 283</a>

Enclosing declaration: [Partition::GetProximityCandidates](Partition.cpp.md#s-1323c75581f85860a2462e5d)

```cpp
bool isMaster
```

```json
{
  "type": "bool"
}
```

<a id="s-95984b161973d8cc93688a54"></a>

## filter

**local** · `s-95984b161973d8cc93688a54`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L288">Original source, line 288</a>

Enclosing declaration: [Partition::GetProximityCandidates](Partition.cpp.md#s-1323c75581f85860a2462e5d)

```cpp
NearbyCriteria filter;
```

```json
{
  "role": "declaration",
  "type": "NearbyCriteria"
}
```

```text
// Find all free balls that are 'close' to the proximity sensor, including missiles
```

```text
// Note that if ball is cloaked we want fixed balls, otherwise not. Notice also that for
```

```text
// the purpose of proximity events, we want to include cloaked balls and disregard harmonics.
```

<a id="s-0e9c4efe14593e14cd034a4e"></a>

## Partition::GetCollisionCandidates

**method** · `s-0e9c4efe14593e14cd034a4e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L302">Original source, line 302</a>

```cpp
void Partition::GetCollisionCandidates(Ball* ball, VectorOfBalls& uni, VectorOfStaticCollidables& uniStat, bool isMaster)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "ball",
      "spelling": "Ball* ball",
      "type": "Ball*"
    },
    {
      "default": "",
      "name": "uni",
      "spelling": "VectorOfBalls& uni",
      "type": "VectorOfBalls&"
    },
    {
      "default": "",
      "name": "uniStat",
      "spelling": "VectorOfStaticCollidables& uniStat",
      "type": "VectorOfStaticCollidables&"
    },
    {
      "default": "",
      "name": "isMaster",
      "spelling": "bool isMaster",
      "type": "bool"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

```text
/*
    Wraps GetNearbyBalls for the context of collision detection
*/
```

<a id="s-4b5ce337b87e964af9b44ded"></a>

## ball

**parameter** · `s-4b5ce337b87e964af9b44ded`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L302">Original source, line 302</a>

Enclosing declaration: [Partition::GetCollisionCandidates](Partition.cpp.md#s-0e9c4efe14593e14cd034a4e)

```cpp
Ball* ball
```

```json
{
  "type": "Ball"
}
```

<a id="s-5d5a45e36bf66057d6eac72b"></a>

## uni

**parameter** · `s-5d5a45e36bf66057d6eac72b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L302">Original source, line 302</a>

Enclosing declaration: [Partition::GetCollisionCandidates](Partition.cpp.md#s-0e9c4efe14593e14cd034a4e)

```cpp
VectorOfBalls& uni
```

```json
{
  "type": "VectorOfBalls"
}
```

<a id="s-ea220844888759a02f78f9b0"></a>

## uniStat

**parameter** · `s-ea220844888759a02f78f9b0`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L302">Original source, line 302</a>

Enclosing declaration: [Partition::GetCollisionCandidates](Partition.cpp.md#s-0e9c4efe14593e14cd034a4e)

```cpp
VectorOfStaticCollidables& uniStat
```

```json
{
  "type": "VectorOfStaticCollidables"
}
```

<a id="s-0bf2d874beab8eaeb1ffa5eb"></a>

## isMaster

**parameter** · `s-0bf2d874beab8eaeb1ffa5eb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L302">Original source, line 302</a>

Enclosing declaration: [Partition::GetCollisionCandidates](Partition.cpp.md#s-0e9c4efe14593e14cd034a4e)

```cpp
bool isMaster
```

```json
{
  "type": "bool"
}
```

<a id="s-6b2594360bc6e4d306a4c8bf"></a>

## Partition::GetNearbyBalls

**method** · `s-6b2594360bc6e4d306a4c8bf`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L344">Original source, line 344</a>

```cpp
void Partition::GetNearbyBalls(Ball* ball, VectorOfBalls& uni, VectorOfStaticCollidables& uniStat, bool isMaster, NearbyCriteria filter)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "ball",
      "spelling": "Ball* ball",
      "type": "Ball*"
    },
    {
      "default": "",
      "name": "uni",
      "spelling": "VectorOfBalls& uni",
      "type": "VectorOfBalls&"
    },
    {
      "default": "",
      "name": "uniStat",
      "spelling": "VectorOfStaticCollidables& uniStat",
      "type": "VectorOfStaticCollidables&"
    },
    {
      "default": "",
      "name": "isMaster",
      "spelling": "bool isMaster",
      "type": "bool"
    },
    {
      "default": "",
      "name": "filter",
      "spelling": "NearbyCriteria filter",
      "type": "NearbyCriteria"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

```text
/*---------------------------------------------------------------------------------------
        GetNearbyBalls:

        - For each box that the ball is in:
            - recursively includes all its parent boxes iff there are ball in them
            - recursively includes all its children boxes iff there are balls in them
            - include the box itself iff there are more balls than the ball itself

        - For each box in this list of boxes:
            - Cycle over all balls in the box and include those that:
                - are not the ball itself
                - are in the same bubble and not global (iff isMaster)
                - do not have the same harmonic as the ball itself (unless EXCLUDE_HARMONICS is specified)
                - aren't excluded by a flag in 'filter'

        - Given that list of balls it is sorted and duplicate balls removed
---------------------------------------------------------------------------------------*/
```

<a id="s-483611ccc96ffb295333e2bd"></a>

## ball

**parameter** · `s-483611ccc96ffb295333e2bd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L344">Original source, line 344</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
Ball* ball
```

```json
{
  "type": "Ball"
}
```

<a id="s-5cba6a11f3ca7ca2d804b61e"></a>

## uni

**parameter** · `s-5cba6a11f3ca7ca2d804b61e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L344">Original source, line 344</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
VectorOfBalls& uni
```

```json
{
  "type": "VectorOfBalls"
}
```

<a id="s-29607e1cd9bebbe206f53412"></a>

## uniStat

**parameter** · `s-29607e1cd9bebbe206f53412`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L344">Original source, line 344</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
VectorOfStaticCollidables& uniStat
```

```json
{
  "type": "VectorOfStaticCollidables"
}
```

<a id="s-2099fe9c12b06f32aa7dbebd"></a>

## isMaster

**parameter** · `s-2099fe9c12b06f32aa7dbebd`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L344">Original source, line 344</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
bool isMaster
```

```json
{
  "type": "bool"
}
```

<a id="s-6cbb1adbe217d0a460a7e1f7"></a>

## filter

**parameter** · `s-6cbb1adbe217d0a460a7e1f7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L344">Original source, line 344</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
NearbyCriteria filter
```

```json
{
  "type": "NearbyCriteria"
}
```

<a id="s-d0ee773d31d3eec55eeb9a01"></a>

## it

**local** · `s-d0ee773d31d3eec55eeb9a01`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L346">Original source, line 346</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
SortedSetOfBoxes::iterator it;
```

```json
{
  "role": "declaration",
  "type": "SortedSetOfBoxes::iterator"
}
```

<a id="s-fe26ef355a0ec9be6d6b5920"></a>

## lt

**local** · `s-fe26ef355a0ec9be6d6b5920`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L347">Original source, line 347</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
VectorOfBoxes::iterator lt;
```

```json
{
  "role": "declaration",
  "type": "VectorOfBoxes::iterator"
}
```

<a id="s-9efefa918ceba00ee37abbca"></a>

## jt

**local** · `s-9efefa918ceba00ee37abbca`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L348">Original source, line 348</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
SortedSetOfBalls::iterator jt;
```

```json
{
  "role": "declaration",
  "type": "SortedSetOfBalls::iterator"
}
```

<a id="s-8d12ac1bf088971c94b651c4"></a>

## box

**local** · `s-8d12ac1bf088971c94b651c4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L349">Original source, line 349</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
Box *box,*save;
```

```json
{
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-fcf57e4ee3d9fcc4a36b09c1"></a>

## save

**local** · `s-fcf57e4ee3d9fcc4a36b09c1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L349">Original source, line 349</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
Box *box,*save;
```

```json
{
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-77a37c9c1ff0c442c8950dd2"></a>

## s\_boxes

**local** · `s-77a37c9c1ff0c442c8950dd2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L368">Original source, line 368</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
static VectorOfBoxes s_boxes;
```

```json
{
  "qualifiers": [
    "static"
  ],
  "role": "declaration",
  "type": "VectorOfBoxes"
}
```

```text
// Keep a static vector for accumulating boxes and clear it after we're done.
```

```text
// This vector will grow to the largest set of boxes ever needed, which should
```

```text
// happen fairly quickly. After that, there won't be any memory allocations needed
```

```text
// and that is a worthwhile optimization.
```

<a id="s-2035b713820fcb59ea2da7b2"></a>

## ON\_BLOCK\_EXIT

**macro\_use** · `s-2035b713820fcb59ea2da7b2`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L369">Original source, line 369</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
ON_BLOCK_EXIT( [=] { s_boxes.clear(); } )
```

```json
{
  "arguments": [
    "[=] { s_boxes.clear(); }"
  ],
  "resolution": "recognized_source_form"
}
```

<a id="s-739b86d7cf0d46bd333f6552"></a>

## \<lambda@369:17\>

**lambda** · `s-739b86d7cf0d46bd333f6552`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L369">Original source, line 369</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
[=]
```

<a id="s-a02ea8c0041a9d01f97b4611"></a>

## ins

**local** · `s-a02ea8c0041a9d01f97b4611`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L371">Original source, line 371</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
BoxVectorInsertor ins(s_boxes);
```

```json
{
  "classification": "direct_initializer_with_visible_value_argument",
  "initializer": "(s_boxes)",
  "parenthesized_spelling": "(s_boxes)",
  "role": "declaration",
  "type": "BoxVectorInsertor",
  "value_declaration_evidence": [
    "s-77a37c9c1ff0c442c8950dd2"
  ]
}
```

<a id="s-ee9a5631e5bfbfb48d11df78"></a>

## otherBall

**local** · `s-ee9a5631e5bfbfb48d11df78`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L410">Original source, line 410</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
Ball *otherBall;
```

```json
{
  "role": "declaration",
  "type": "Ball"
}
```

```text
// Now go over all these boxes and pick out the balls
```

<a id="s-c7fbe3f77369b84b5c0d914e"></a>

## sit

**local** · `s-c7fbe3f77369b84b5c0d914e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L461">Original source, line 461</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
SortedSetOfStaticCollidables::iterator sit;
```

```json
{
  "role": "declaration",
  "type": "SortedSetOfStaticCollidables::iterator"
}
```

<a id="s-b84f7cd4800efc5446b39b7b"></a>

## collidable

**local** · `s-b84f7cd4800efc5446b39b7b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L465">Original source, line 465</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
StaticCollidable *collidable;
```

```json
{
  "role": "declaration",
  "type": "StaticCollidable"
}
```

<a id="s-e1183e9a64904a80a9c650fb"></a>

## i

**local** · `s-e1183e9a64904a80a9c650fb`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L482">Original source, line 482</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
ssize_t i = uni.size()-1;
```

```json
{
  "initializer": "uni.size()-1",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-d08e344f568ba854f8cbd9b6"></a>

## i

**local** · `s-d08e344f568ba854f8cbd9b6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L485">Original source, line 485</a>

Enclosing declaration: [Partition::GetNearbyBalls](Partition.cpp.md#s-6b2594360bc6e4d306a4c8bf)

```cpp
ssize_t i = uniStat.size() - 1;
```

```json
{
  "initializer": "uniStat.size() - 1",
  "role": "declaration",
  "type": "ssize_t"
}
```

<a id="s-5ae8b464e29493e466eef7e1"></a>

## Partition::GetActiveBoxes

**method** · `s-5ae8b464e29493e466eef7e1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L490">Original source, line 490</a>

```cpp
PyObject * Partition::GetActiveBoxes(int level)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "level",
      "spelling": "int level",
      "type": "int"
    }
  ],
  "role": "definition",
  "type": "PyObject"
}
```

<a id="s-b6f96773cd17d9214eff181b"></a>

## level

**parameter** · `s-b6f96773cd17d9214eff181b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L490">Original source, line 490</a>

Enclosing declaration: [Partition::GetActiveBoxes](Partition.cpp.md#s-5ae8b464e29493e466eef7e1)

```cpp
int level
```

```json
{
  "type": "int"
}
```

<a id="s-8c9d9f6502eaee6b025841c9"></a>

## numberOfBoxes

**local** · `s-8c9d9f6502eaee6b025841c9`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L495">Original source, line 495</a>

Enclosing declaration: [Partition::GetActiveBoxes](Partition.cpp.md#s-5ae8b464e29493e466eef7e1)

```cpp
unsigned numberOfBoxes = (unsigned)mLevels[level].size();
```

```json
{
  "initializer": "(unsigned)mLevels[level].size()",
  "role": "declaration",
  "type": "unsigned"
}
```

<a id="s-66682edc55da58bc3d54f2b5"></a>

## boxIt

**local** · `s-66682edc55da58bc3d54f2b5`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L499">Original source, line 499</a>

Enclosing declaration: [Partition::GetActiveBoxes](Partition.cpp.md#s-5ae8b464e29493e466eef7e1)

```cpp
MapOfBoxes::iterator boxIt;
```

```json
{
  "role": "declaration",
  "type": "MapOfBoxes::iterator"
}
```

<a id="s-41c635247bd7ec60cfed5411"></a>

## boxes

**local** · `s-41c635247bd7ec60cfed5411`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L501">Original source, line 501</a>

Enclosing declaration: [Partition::GetActiveBoxes](Partition.cpp.md#s-5ae8b464e29493e466eef7e1)

```cpp
PyObject* boxes = PyList_New(numberOfBoxes);
```

```json
{
  "initializer": "PyList_New(numberOfBoxes)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-1b5f7003a103d6a18c2c0e88"></a>

## i

**local** · `s-1b5f7003a103d6a18c2c0e88`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L503">Original source, line 503</a>

Enclosing declaration: [Partition::GetActiveBoxes](Partition.cpp.md#s-5ae8b464e29493e466eef7e1)

```cpp
unsigned i = 0;
```

```json
{
  "initializer": "0",
  "role": "declaration",
  "type": "unsigned"
}
```

<a id="s-8a594d394566d4f1eee6c5ab"></a>

## box

**local** · `s-8a594d394566d4f1eee6c5ab`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L507">Original source, line 507</a>

Enclosing declaration: [Partition::GetActiveBoxes](Partition.cpp.md#s-5ae8b464e29493e466eef7e1)

```cpp
Box *box = boxIt->second;
```

```json
{
  "initializer": "boxIt->second",
  "role": "declaration",
  "type": "Box"
}
```

<a id="s-5a15df6225281bd53ea4251e"></a>

## ret

**local** · `s-5a15df6225281bd53ea4251e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L508">Original source, line 508</a>

Enclosing declaration: [Partition::GetActiveBoxes](Partition.cpp.md#s-5ae8b464e29493e466eef7e1)

```cpp
PyObject *ret =  Py_BuildValue("fff", box->lo[0], box->lo[1], box->lo[2]);
```

```json
{
  "initializer": "Py_BuildValue(\"fff\", box->lo[0], box->lo[1], box->lo[2])",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-d56212e8568e76e604439b1f"></a>

## PyList\_SET\_ITEM

**macro\_use** · `s-d56212e8568e76e604439b1f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L509">Original source, line 509</a>

Enclosing declaration: [Partition::GetActiveBoxes](Partition.cpp.md#s-5ae8b464e29493e466eef7e1)

```cpp
PyList_SET_ITEM(boxes, i, ret)
```

```json
{
  "arguments": [
    "boxes",
    "i",
    "ret"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-be585ff56fd29f56805d2573"></a>

## ret

**local** · `s-be585ff56fd29f56805d2573`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L513">Original source, line 513</a>

Enclosing declaration: [Partition::GetActiveBoxes](Partition.cpp.md#s-5ae8b464e29493e466eef7e1)

```cpp
PyObject *ret = Py_BuildValue("fO",mLevelWidth[level],boxes);
```

```json
{
  "initializer": "Py_BuildValue(\"fO\",mLevelWidth[level],boxes)",
  "role": "declaration",
  "type": "PyObject"
}
```

<a id="s-f8799739ee10fd8a778dc84e"></a>

## Py\_DECREF

**macro\_use** · `s-f8799739ee10fd8a778dc84e`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L514">Original source, line 514</a>

Enclosing declaration: [Partition::GetActiveBoxes](Partition.cpp.md#s-5ae8b464e29493e466eef7e1)

```cpp
Py_DECREF(boxes)
```

```json
{
  "arguments": [
    "boxes"
  ],
  "resolution": "external_candidate"
}
```

<a id="s-2c88fd4d398ce361dc635006"></a>

## BoxAllocator::BoxAllocator

**constructor** · `s-2c88fd4d398ce361dc635006`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L520">Original source, line 520</a>

```cpp
BoxAllocator::BoxAllocator(): chunkSize(256)
```

```json
{
  "role": "definition"
}
```

<a id="s-3d9f9f4c4fa8de798bec2587"></a>

## BoxAllocator::~BoxAllocator

**destructor** · `s-3d9f9f4c4fa8de798bec2587`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L523">Original source, line 523</a>

```cpp
BoxAllocator::~BoxAllocator()
```

```json
{
  "role": "definition"
}
```

<a id="s-32dbfe6e4ec22d0a4cbdfb3f"></a>

## BoxAllocator::GetNewBox

**method** · `s-32dbfe6e4ec22d0a4cbdfb3f`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L532">Original source, line 532</a>

```cpp
Box * BoxAllocator::GetNewBox(int64_t i,  int64_t j,  int64_t k, long level,Partition *p)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "i",
      "spelling": "int64_t i",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "j",
      "spelling": "int64_t j",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "k",
      "spelling": "int64_t k",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "level",
      "spelling": "long level",
      "type": "long"
    },
    {
      "default": "",
      "name": "p",
      "spelling": "Partition *p",
      "type": "Partition *"
    }
  ],
  "role": "definition",
  "type": "Box"
}
```

<a id="s-f1eb6098c483e5f7f3b25171"></a>

## i

**parameter** · `s-f1eb6098c483e5f7f3b25171`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L532">Original source, line 532</a>

Enclosing declaration: [BoxAllocator::GetNewBox](Partition.cpp.md#s-32dbfe6e4ec22d0a4cbdfb3f)

```cpp
int64_t i
```

```json
{
  "type": "int64_t"
}
```

<a id="s-2363bcd8049cfeae4a174873"></a>

## j

**parameter** · `s-2363bcd8049cfeae4a174873`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L532">Original source, line 532</a>

Enclosing declaration: [BoxAllocator::GetNewBox](Partition.cpp.md#s-32dbfe6e4ec22d0a4cbdfb3f)

```cpp
int64_t j
```

```json
{
  "type": "int64_t"
}
```

<a id="s-b17438c2668fdb396d37033c"></a>

## k

**parameter** · `s-b17438c2668fdb396d37033c`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L532">Original source, line 532</a>

Enclosing declaration: [BoxAllocator::GetNewBox](Partition.cpp.md#s-32dbfe6e4ec22d0a4cbdfb3f)

```cpp
int64_t k
```

```json
{
  "type": "int64_t"
}
```

<a id="s-480b07b6d38b75cf2cf0e0a8"></a>

## level

**parameter** · `s-480b07b6d38b75cf2cf0e0a8`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L532">Original source, line 532</a>

Enclosing declaration: [BoxAllocator::GetNewBox](Partition.cpp.md#s-32dbfe6e4ec22d0a4cbdfb3f)

```cpp
long level
```

```json
{
  "type": "long"
}
```

<a id="s-17dd89a809bcf8b6e9510dcc"></a>

## p

**parameter** · `s-17dd89a809bcf8b6e9510dcc`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L532">Original source, line 532</a>

Enclosing declaration: [BoxAllocator::GetNewBox](Partition.cpp.md#s-32dbfe6e4ec22d0a4cbdfb3f)

```cpp
Partition *p
```

```json
{
  "type": "Partition"
}
```

<a id="s-1045e0dc5f737bd4b7e27141"></a>

## mem

**local** · `s-1045e0dc5f737bd4b7e27141`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L535">Original source, line 535</a>

Enclosing declaration: [BoxAllocator::GetNewBox](Partition.cpp.md#s-32dbfe6e4ec22d0a4cbdfb3f)

```cpp
void *mem;
```

```json
{
  "role": "declaration",
  "type": "void"
}
```

```text
//Allocate.  Either get memory from the vector, or from operator new
```

<a id="s-149c7f93addab13698e066ec"></a>

## BoxAllocator::ReleaseBox

**method** · `s-149c7f93addab13698e066ec`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L546">Original source, line 546</a>

```cpp
void BoxAllocator::ReleaseBox(Box *box)
```

```json
{
  "parameters": [
    {
      "default": "",
      "name": "box",
      "spelling": "Box *box",
      "type": "Box *"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

<a id="s-2c5a5e9e0bfc978bb474bee1"></a>

## box

**parameter** · `s-2c5a5e9e0bfc978bb474bee1`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/Partition.cpp#L546">Original source, line 546</a>

Enclosing declaration: [BoxAllocator::ReleaseBox](Partition.cpp.md#s-149c7f93addab13698e066ec)

```cpp
Box *box
```

```json
{
  "type": "Box"
}
```
