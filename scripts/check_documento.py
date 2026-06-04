import sqlite3
con=sqlite3.connect('db.sqlite3')
cur=con.cursor()
cur.execute("SELECT COUNT(*) FROM usuarios WHERE documento IS NULL OR documento = ''")
print('null_or_empty:', cur.fetchone()[0])
cur.execute("SELECT documento, COUNT(*) FROM usuarios GROUP BY documento HAVING COUNT(*)>1")
print('duplicates:')
for r in cur.fetchall():
    print(r)
con.close()
