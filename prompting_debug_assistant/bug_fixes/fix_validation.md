# Fix Validation – bug_fixes

Originals in `bug_snippets/` were not modified. Each fixed file contains the AI's suggested fix and `assert` tests that run when the file is executed.

## Bug 1 – bug1_fixed.py
```diff
- **Input**: [1,2,3,4,5], n=3
- **Expected Output**: [3,4,5]
- **Actual Output**: [3,4,5] ✅
- **Input**: [1,2,3,4,5], n=2
- **Expected Output**: [4,5]
- **Actual Output**: [4,5] ✅
- **Input**: [1,2,3,4,5], n=0
- **Expected Output**: []
- **Actual Output**: [] ✅
- **Input**: [1,2,3,4,5], n=5
- **Expected Output**: [1,2,3,4,5]
- **Actual Output**: [1,2,3,4,5] ✅
- **Input**: [], n=0
- **Expected Output**: []
- **Actual Output**: [] ✅
- **Run**: `bug1_fixed: all tests passed` ✅
- **Limitation**: n greater than len(items) is not tested; the fix does not handle it.
```

## Bug 2 – bug2_fixed.py
```diff
- **Input**: [3,-1,4,-5,6]
- **Expected Output**: 4.333333333333333 (13/3)
- **Actual Output**: 4.333333333333333 ✅
- **Input**: [-1,-2]
- **Expected Output**: 0
- **Actual Output**: 0 ✅
- **Input**: []
- **Expected Output**: 0
- **Actual Output**: 0 ✅
- **Input**: [5]
- **Expected Output**: 5
- **Actual Output**: 5 ✅
- **Run**: `bug2_fixed: all tests passed` ✅
- **Manual tweak**: none. The two syntax errors were fixed exactly as suggested.
```

## Bug 3 – bug3_fixed.js
```diff
- **Input**: 1900 → Expected false → Actual false ✅
- **Input**: 2000 → Expected true → Actual true ✅
- **Input**: 2023 → Expected false → Actual false ✅
- **Input**: 2024 → Expected true → Actual true ✅
- **Input**: 2100 → Expected false → Actual false ✅
- **Input**: 2400 → Expected true → Actual true ✅
- **Run**: `bug3_fixed: all tests passed` ✅
- **Manual tweak**: none. Tests use `assert.strictEqual`, so the result must be a boolean, not a number.
```

## Bug 4 – bug4_fixed.js
```diff
- **Input**: {name: 'Ana', address: {city: 'san juan'}}
- **Expected Output**: SAN JUAN
- **Actual Output**: SAN JUAN ✅
- **Input**: {name: 'Luis'}
- **Expected Output**: UNKNOWN
- **Actual Output**: UNKNOWN ✅
- **Input**: {name: 'Marta', address: {city: 'ponce'}}
- **Expected Output**: PONCE
- **Actual Output**: PONCE ✅
- **Run**: `bug4_fixed: all tests passed` ✅
- **Limitation**: an address without a city (`address: {}`) still throws a TypeError. Not in the intended behavior, so not fixed.
- **Manual tweak**: the ternary form was used. The `?.`/`??` alternative was not used, because it depends on the Node version.
```

## Bug 5 – bug5_fixed.py
```diff
- **Input**: build_report('Sales')['tags']
- **Expected Output**: ['report']
- **Actual Output**: ['report'] ✅
- **Input**: build_report('Support')['tags']
- **Expected Output**: ['report'] (separate list from the first report)
- **Actual Output**: ['report'], different object ✅
- **Input**: add_tag('urgent')
- **Expected Output**: ['urgent']
- **Actual Output**: ['urgent'] ✅
- **Input**: add_tag('b', ['a'])
- **Expected Output**: ['a', 'b'] (a list passed in is still updated, as in the original)
- **Actual Output**: ['a', 'b'] ✅
- **Run**: `bug5_fixed: all tests passed` ✅
- **Manual tweak**: none. The `tags=None` version was used rather than the copy version, so a list passed in still changes.
```

## Bug 6 – bug6_fixed.c
**Command**: `gcc -Wall -Wextra -fsanitize=address -g bug6_fixed.c -o bug6_check && ./bug6_check`
```diff
- **Input**: print_squares(0), printed under the header "n=0 (expect no output):"
- **Expected Output**: no lines after the header
- **Actual Output**: no lines after the header ✅
- **Input**: print_squares(5), printed under the header "n=5 (expect 0 1 4 9 16):"
- **Expected Output**: 0, 1, 4, 9, 16 (one per line)
- **Actual Output**: 0, 1, 4, 9, 16 ✅
- **AddressSanitizer**: no errors, exit code 0 ✅
- **Manual tweak**: `main` now calls `print_squares(0)` before `print_squares(5)`, so the executable itself tests both cases. The loop condition `i < n` was used, and the array size stays 5.
```
