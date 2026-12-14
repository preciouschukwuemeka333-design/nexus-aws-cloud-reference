"""Deterministic fictional customer migration; standard library only."""
import argparse, hashlib, json, sqlite3, time
from contextlib import closing
from pathlib import Path

N=10000
WAVE=2000
SCHEMA='CREATE TABLE IF NOT EXISTS customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL, region TEXT NOT NULL, tier TEXT NOT NULL, balance_cents INTEGER NOT NULL)'
def customer(i):
    return (i, f'Demo Customer {i:05d}', ['East','Central','West','South'][i%4], ['Basic','Plus','Enterprise'][i%3], (i*137)%500000)
def digest(rows):
    return hashlib.sha256(json.dumps(list(rows),separators=(',',':'),ensure_ascii=True).encode()).hexdigest()
def migrate(directory, inject=False):
    directory=Path(directory); directory.mkdir(parents=True,exist_ok=True)
    started=time.perf_counter(); waves=[]
    with closing(sqlite3.connect(directory/'legacy.db')) as src, closing(sqlite3.connect(directory/'target.db')) as dst:
        for db in (src,dst): db.execute(SCHEMA)
        src.execute('DELETE FROM customers'); src.executemany('INSERT INTO customers VALUES (?,?,?,?,?)',(customer(i) for i in range(1,N+1))); src.commit()
        dst.execute('DELETE FROM customers'); dst.commit()
        for lo in range(1,N+1,WAVE):
            rows=src.execute('SELECT * FROM customers WHERE id BETWEEN ? AND ? ORDER BY id',(lo,lo+WAVE-1)).fetchall()
            attempts=1
            try:
                with dst:
                    dst.executemany('INSERT INTO customers VALUES (?,?,?,?,?)',rows)
                    if inject and lo==4001: raise RuntimeError('Injected failure before commit')
            except RuntimeError:
                assert dst.execute('SELECT COUNT(*) FROM customers WHERE id BETWEEN ? AND ?',(lo,lo+WAVE-1)).fetchone()[0]==0
                attempts+=1
                with dst: dst.executemany('INSERT INTO customers VALUES (?,?,?,?,?)',rows)
            actual=dst.execute('SELECT * FROM customers WHERE id BETWEEN ? AND ? ORDER BY id',(lo,lo+WAVE-1)).fetchall()
            assert rows==actual
            waves.append({'wave':len(waves)+1,'records':len(actual),'attempts':attempts,'sha256':digest(actual)})
        a=src.execute('SELECT * FROM customers ORDER BY id').fetchall(); b=dst.execute('SELECT * FROM customers ORDER BY id').fetchall()
        report={'mode':'local SQLite reference','source':len(a),'target':len(b),'matched':sum(x==y for x,y in zip(a,b)),'source_sha256':digest(a),'target_sha256':digest(b),'waves':waves,'elapsed_seconds':round(time.perf_counter()-started,4),'verified':a==b and len(b)==N,'injected_failure':inject}
        (directory/'customers.jsonl').write_text(''.join(json.dumps(dict(zip(['id','name','region','tier','balance_cents'],r)))+'\n' for r in a))
    (directory/'report.json').write_text(json.dumps(report,indent=2)); return report
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--out',default='output'); p.add_argument('--inject-failure',action='store_true'); a=p.parse_args(); r=migrate(a.out,a.inject_failure); print(json.dumps(r,indent=2)); raise SystemExit(0 if r['verified'] else 1)
