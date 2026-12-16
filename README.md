# ipt2-gradecalc

A small grade calculator for IT 316 – Integrative Programming and Technologies 2.
It computes a final grade (30% prelim, 30% midterm, 40% finals) and a PASSED/FAILED remark.

<!-- Activity 3: paste your CI status badge on the next line -->
[![CI](https://github.com/lovelyMartinez08/ipt2-gradecalc/actions/workflows/ci.yml/badge.svg)](https://github.com/lovelyMartinez08/ipt2-gradecalc/actions/workflows/ci.yml)


## Team

Team description: We collaborate to develop a reliable Python grade calculator and ensure accurate grade calculations through automated testing.

| Role      | Name | GitHub username |
|-----------|------|-----------------|
| Partner A | Lovely R. Martinez | lovelyMartinez08 |
| Partner B | Darlyn Lovely Mae O. Calamba | calambadarlyn30-ship-it |

## How to run the tests

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -v --cov=grades --cov-report=term-missing
```
