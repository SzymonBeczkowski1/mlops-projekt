## Ćwiczenie samodzielne 2

Próba commita z nieużywanym importem os w src/data.py została odrzucona przez hook ruff-check:

```
> git commit -m "test pre-commit"
ruff check...............................................................Failed
- hook id: ruff-check
- exit code: 1

I001 [*] Import block is un-sorted or un-formatted
 --> src\data.py:1:1

F401 [*] `os` imported but unused
 --> src\data.py:1:8

Found 2 errors.
[*] 2 fixable with the `--fix` option.

ruff format..............................................................Passed
```
