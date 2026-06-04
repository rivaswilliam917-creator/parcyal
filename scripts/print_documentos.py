import sqlite3
con=sqlite3.connect('db.sqlite3')
cur=con.cursor()
cur.execute("SELECT id_usuario, documento, nombre FROM sala_usuariosala ORDER BY documento LIMIT 200")
rows=cur.fetchall()
for r in rows:
    print(r)
con.close()
