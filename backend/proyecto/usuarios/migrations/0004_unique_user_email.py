from django.db import migrations, models


def convert_blank_emails_to_null(apps, schema_editor):
    UsuarioPersonalizado = apps.get_model('usuarios', 'UsuarioPersonalizado')
    UsuarioPersonalizado.objects.using(schema_editor.connection.alias).filter(
        email=''
    ).update(email=None)


def convert_null_emails_to_blank(apps, schema_editor):
    UsuarioPersonalizado = apps.get_model('usuarios', 'UsuarioPersonalizado')
    UsuarioPersonalizado.objects.using(schema_editor.connection.alias).filter(
        email__isnull=True
    ).update(email='')


class Migration(migrations.Migration):

    dependencies = [
        ('usuarios', '0003_auditorialog_controlcaja'),
    ]

    operations = [
        migrations.AlterField(
            model_name='usuariopersonalizado',
            name='email',
            field=models.EmailField(blank=True, max_length=254, null=True, verbose_name='email address'),
        ),
        migrations.RunPython(
            convert_blank_emails_to_null,
            convert_null_emails_to_blank,
        ),
        migrations.SeparateDatabaseAndState(
            database_operations=[],
            state_operations=[
                migrations.AlterField(
                    model_name='usuariopersonalizado',
                    name='email',
                    field=models.EmailField(blank=True, max_length=254, null=True, unique=True, verbose_name='email address'),
                ),
            ],
        ),
    ]
