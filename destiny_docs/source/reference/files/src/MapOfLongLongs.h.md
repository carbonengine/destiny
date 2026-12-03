# src/MapOfLongLongs.h

Source SHA-256: `dcdb36c2741f6b11dddb7b7fcd6c263b00c351c12fb33fdbfe339db208efc085`

[Catalog](../../index.md)

<a id="s-91b4127eb13acea0ada37eea"></a>

## DST\_MAPOFLONGLONGS

**macro\_definition** · `s-91b4127eb13acea0ada37eea`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfLongLongs.h#L4">Original source, line 4</a>

```cpp
#define DST_MAPOFLONGLONGS
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFLONGLONGS",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-c6a9c49ae947df4b68b7c632"></a>

## \<unordered\_map\>

**include** · `s-c6a9c49ae947df4b68b7c632`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfLongLongs.h#L6">Original source, line 6</a>

```cpp
#include <unordered_map>
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFLONGLONGS",
      "line": 3,
      "previous_branches": []
    }
  ]
}
```

<a id="s-5f576b6fa34ed9a9a61b63b6"></a>

## MapOfLongLongs

**class** · `s-5f576b6fa34ed9a9a61b63b6`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfLongLongs.h#L7">Original source, line 7</a>

```cpp
class MapOfLongLongs : public std::unordered_map<int64_t, int64_t>
```

```json
{
  "bases": [
    ": public std::unordered_map<int64_t, int64_t>"
  ],
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFLONGLONGS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "definition",
  "source_form": "class_specifier"
}
```

<a id="s-0c0b28437609c5647b9dcf52"></a>

## parent\_t

**typedef** · `s-0c0b28437609c5647b9dcf52`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfLongLongs.h#L9">Original source, line 9</a>

Enclosing declaration: [MapOfLongLongs](MapOfLongLongs.h.md#s-5f576b6fa34ed9a9a61b63b6)

```cpp
typedef std::unordered_map<int64_t, int64_t> parent_t;
```

```json
{
  "access": "private",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFLONGLONGS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "role": "declaration",
  "type": "std::unordered_map<int64_t, int64_t>"
}
```

<a id="s-7ce70ec4ae1507df324e7950"></a>

## insert

**method** · `s-7ce70ec4ae1507df324e7950`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfLongLongs.h#L13">Original source, line 13</a>

Enclosing declaration: [MapOfLongLongs](MapOfLongLongs.h.md#s-5f576b6fa34ed9a9a61b63b6)

```cpp
void insert(int64_t key, int64_t val)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFLONGLONGS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "key",
      "spelling": "int64_t key",
      "type": "int64_t"
    },
    {
      "default": "",
      "name": "val",
      "spelling": "int64_t val",
      "type": "int64_t"
    }
  ],
  "role": "definition",
  "type": "void"
}
```

```text
//insert into the map.  If already present, change the old value.
```

<a id="s-cea03b09fd261de609bd0c3b"></a>

## key

**parameter** · `s-cea03b09fd261de609bd0c3b`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfLongLongs.h#L13">Original source, line 13</a>

Enclosing declaration: [MapOfLongLongs::insert](MapOfLongLongs.h.md#s-7ce70ec4ae1507df324e7950)

```cpp
int64_t key
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFLONGLONGS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-1ec7468892ab2e34c3c6aae7"></a>

## val

**parameter** · `s-1ec7468892ab2e34c3c6aae7`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfLongLongs.h#L13">Original source, line 13</a>

Enclosing declaration: [MapOfLongLongs::insert](MapOfLongLongs.h.md#s-7ce70ec4ae1507df324e7950)

```cpp
int64_t val
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFLONGLONGS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-adcfbc1c7fadd6cd8ca4c2df"></a>

## operator \[\]

**operator** · `s-adcfbc1c7fadd6cd8ca4c2df`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfLongLongs.h#L18">Original source, line 18</a>

Enclosing declaration: [MapOfLongLongs](MapOfLongLongs.h.md#s-5f576b6fa34ed9a9a61b63b6)

```cpp
int64_t operator [] (int64_t id)
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFLONGLONGS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "parameters": [
    {
      "default": "",
      "name": "id",
      "spelling": "int64_t id",
      "type": "int64_t"
    }
  ],
  "role": "definition",
  "type": "int64_t"
}
```

```text
//special operator semantics, for retrieval, returns 0 if not found.
```

<a id="s-1c8ad3ed22c0903c9be2cfc4"></a>

## id

**parameter** · `s-1c8ad3ed22c0903c9be2cfc4`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfLongLongs.h#L18">Original source, line 18</a>

Enclosing declaration: [MapOfLongLongs::operator \[\]](MapOfLongLongs.h.md#s-adcfbc1c7fadd6cd8ca4c2df)

```cpp
int64_t id
```

```json
{
  "access": "public",
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFLONGLONGS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "type": "int64_t"
}
```

<a id="s-34fbcf7994659a94a0ec059d"></a>

## i

**local** · `s-34fbcf7994659a94a0ec059d`

<a href="https://github.com/QuasarRay/destiny/blob/114e89fa584f0e1a81eb0a679aabf41af8870072/src/MapOfLongLongs.h#L19">Original source, line 19</a>

Enclosing declaration: [MapOfLongLongs::operator \[\]](MapOfLongLongs.h.md#s-adcfbc1c7fadd6cd8ca4c2df)

```cpp
parent_t::iterator i = find(id);
```

```json
{
  "conditions": [
    {
      "directive": "#ifndef DST_MAPOFLONGLONGS",
      "line": 3,
      "previous_branches": []
    }
  ],
  "initializer": "find(id)",
  "role": "declaration",
  "type": "parent_t::iterator"
}
```
