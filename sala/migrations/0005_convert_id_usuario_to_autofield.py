from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('sala', '0004_make_documento_notnull_unique'),
    ]

    operations = [
        migrations.RunSQL(
            sql="""
CREATE TABLE usuarios_new (
  id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
  documento varchar(20) NOT NULL UNIQUE,
  nombre_completo varchar(100) NOT NULL,
  perfil_id integer NOT NULL
);
INSERT INTO usuarios_new (documento, nombre_completo, perfil_id)
  SELECT documento, nombre_completo, perfil_id FROM usuarios;
CREATE TEMP TABLE mapping(old_id TEXT, new_id INTEGER);
INSERT INTO mapping(old_id, new_id)
  SELECT u.id_usuario, un.id_usuario FROM usuarios u JOIN usuarios_new un ON u.documento = un.documento;
UPDATE accesos SET usuario_id = (SELECT new_id FROM mapping WHERE mapping.old_id = accesos.usuario_id) WHERE usuario_id IN (SELECT old_id FROM mapping);
DROP TABLE usuarios;
ALTER TABLE usuarios_new RENAME TO usuarios;
DROP TABLE IF EXISTS mapping;
""",
            reverse_sql="""
-- Reverse operation is not supported automatically.
""",
        ),
    ]
