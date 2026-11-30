from django.db import migrations


def repair_missing_tables(apps, schema_editor):
    connection = schema_editor.connection
    existing_tables = set(connection.introspection.table_names())
    model_names = (
        "ResolucionFacturacion",
        "FacturaElectronica",
        "DetalleFacturaElectronica",
        "ImpuestoFactura",
        "EventoDian",
    )

    for model_name in model_names:
        model = apps.get_model("facturacion", model_name)
        table_name = model._meta.db_table
        if table_name not in existing_tables:
            schema_editor.create_model(model)
            existing_tables.add(table_name)


class Migration(migrations.Migration):

    atomic = False

    dependencies = [
        ("facturacion", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(repair_missing_tables),
    ]
