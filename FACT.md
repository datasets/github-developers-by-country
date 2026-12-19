# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
d=list(csv.DictReader(open('data/github-developers.csv')))
g=lambda c,q: int(next(x['developers'] for x in d if x['iso2']==c and x['quarter']==q))
for c in ('US','IN','NG','BD','PK'): print(c, g(c,'2020-Q1'), g(c,'2025-Q2'), g(c,'2026-Q2'), round(g(c,'2026-Q2')/g(c,'2020-Q1'),1))
L=list(csv.DictReader(open('data/github-languages.csv')))
print([(x['iso2'], x['quarter'], x['language'], x['developers_pushing']) for x in L if x['iso2'] in ('US','IN') and x['language'] in ('Python','JavaScript') and x['quarter'] in ('2020-Q1','2026-Q2')])
print(len({x['iso2'] for x in d if x['iso2']!='EU'}))
PY
```

Expected: US 9.76m -> 35.06m (3.6x), added 7.95m in year to 2026-Q2; IN 4.19m -> 29.01m (6.9x), added 8.48m; NG 174k -> 1.96m (11.3x); BD 9.4x; PK 8.8x. Python pushers 2026-Q2: IN 908,338, US 746,215; 2020-Q1: IN 66,832, US 210,968 (3.2x). JavaScript 2026-Q2: IN 1,221,906, US 831,629. 231 economies plus EU.
