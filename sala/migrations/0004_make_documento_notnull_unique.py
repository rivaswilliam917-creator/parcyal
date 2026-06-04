from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('sala', '0003_perfil_and_more'),
    ]

    operations = [
        migrations.AlterField(
            model_name='usuariosala',
            name='documento',
            field=models.CharField(max_length=20, unique=True),
        ),
        migrations.AlterField(
            model_name='usuariosala',
            name='nombre_completo',
            field=models.CharField(max_length=100),
        ),
    ]
