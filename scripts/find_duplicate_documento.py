import sqlite3
import sys

DB = 'db.sqlite3'

con = sqlite3.connect(DB)
cur = con.cursor()

cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = [r[0] for r in cur.fetchall()]
print('Tablas en la DB:', tables)

for t in tables:
    try:
        cur.execute(f"PRAGMA table_info('{t}')")
        cols = [r[1] for r in cur.fetchall()]
        if 'documento' in cols:
            print('\nTabla con columna documento:', t)
            cur.execute(f"SELECT documento, COUNT(*) FROM '{t}' GROUP BY documento HAVING COUNT(*)>1")
            rows = cur.fetchall()
            if rows:
                print('Duplicados encontrados en', t)
                for doc, cnt in rows:
                    print(f"  {doc!r} -> {cnt}")
            else:
                print('No hay duplicados en', t)
    except Exception as e:
        print('Error revisando tabla', t, e)

con.close()
