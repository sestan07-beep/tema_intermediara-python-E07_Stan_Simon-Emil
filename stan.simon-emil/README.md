# Tema intermediară – Python

Stan Simon-Emil · Grupa 421E · Echipa E07 (Stan Simon-Emil, Comșa Andrei-Silviu)

X = 10 („Simon-Emil”), Y = 4 („Stan”), X % 6 = 4.

| Folder | Conținut |
| --- | --- |
| `problema1/` | `manager.py` (clasa Manager), `test_manager.py` (6 teste pytest), `employee.py` (primit) |
| `problema2/` | `interfata.py` (3 grafice într-o interfață tkinter), `data.xlsx` (primit) |
| `documentatie.pdf` | Prerequisites & run, explicația linie cu linie, referințe |

## Rulare rapidă (Windows, cmd)

```
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt

cd problema1
python manager.py
python -m pytest -v

cd ..\problema2
python interfata.py
```

Pașii detaliați și varianta pentru macOS/Linux sunt în `documentatie.pdf`, secțiunea 2.
