from pathlib import Path
for pattern,n in [('tables/*.csv',6),('figures/*.png',4),('executed/*.ipynb',9),('report.md',1)]:
    files = list(Path('outputs').glob(pattern))
    assert len(files)==n and all(f.stat().st_size for f in files), pattern
    print(pattern,n)
