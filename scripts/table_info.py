import sqlite3
con=sqlite3.connect('db.sqlite3')
cur=con.cursor()
cur.execute("PRAGMA table_info('sala_usuariosala')")
cols=cur.fetchall()
print('PRAGMA table_info for sala_usuariosala:')
for c in cols:
    print(c)
con.close()
