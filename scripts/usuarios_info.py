import sqlite3
con=sqlite3.connect('db.sqlite3')
cur=con.cursor()
print('PRAGMA table_info(usuarios):')
cur.execute("PRAGMA table_info('usuarios')")
for r in cur.fetchall():
    print(r)
print('\nPRAGMA index_list(usuarios):')
cur.execute("PRAGMA index_list('usuarios')")
for r in cur.fetchall():
    print(r)
print('\nPRAGMA index_info for each index:')
cur.execute("PRAGMA index_list('usuarios')")
for idx in cur.fetchall():
    name = idx[1]
    print('\nIndex', name)
    cur.execute(f"PRAGMA index_info('{name}')")
    for r in cur.fetchall():
        print(r)
con.close()
