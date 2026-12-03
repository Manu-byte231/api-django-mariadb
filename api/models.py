# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class CarCarro(models.Model):
    car_id = models.AutoField(primary_key=True, db_comment='Id')
    car_nombre = models.CharField(max_length=255, db_comment='Nombre')
    car_precio = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Precio')
    car_fkcolor = models.ForeignKey('CarColor', models.DO_NOTHING, db_column='car_fkcolor', db_comment='Color')
    car_fkmarca = models.ForeignKey('CarMarca', models.DO_NOTHING, db_column='car_fkmarca', db_comment='Marca')
    car_descripcion = models.CharField(max_length=255, db_comment='Descripci�n')
    car_fkmodelo = models.ForeignKey('CarModelo', models.DO_NOTHING, db_column='car_fkmodelo', db_comment='Modelo')
    car_estadomotor = models.CharField(db_column='car_estadoMotor', max_length=255, db_comment='EstadoMotor')  # Field name made lowercase.
    car_fechaingreso = models.DateField(db_column='car_fechaIngreso', db_comment='Fechaingreso')  # Field name made lowercase.
    car_fkcombustible = models.ForeignKey('CarCombustible', models.DO_NOTHING, db_column='car_fkcombustible', db_comment='Combustible')
    car_fktransmision = models.ForeignKey('CarTransmision', models.DO_NOTHING, db_column='car_fktransmision', db_comment='Transmision')
    car_disponible = models.IntegerField(db_comment='Disponible')

    class Meta:
        managed = False
        db_table = 'car_carro'


class CarCategoria(models.Model):
    cat_id = models.AutoField(primary_key=True, db_comment='Id')
    cat_nombre = models.CharField(max_length=255, db_comment='Nombre')
    cat_descripcion = models.CharField(max_length=255, db_comment='Descripci�n')

    class Meta:
        managed = False
        db_table = 'car_categoria'


class CarCliente(models.Model):
    cli_id = models.AutoField(primary_key=True, db_comment='Id')
    cli_nombre = models.CharField(max_length=255, db_comment='Nombre')
    cli_apellidomaterno = models.CharField(db_column='cli_apellidoMaterno', max_length=255, db_comment='ApellidoMaterno')  # Field name made lowercase.
    cli_apellidopaterno = models.CharField(db_column='cli_apellidoPaterno', max_length=255, db_comment='ApellidoPaterno')  # Field name made lowercase.
    cli_telefono = models.CharField(max_length=255, db_comment='Tel�fono')
    cli_correo = models.CharField(max_length=255, db_comment='Correo')

    class Meta:
        managed = False
        db_table = 'car_cliente'


class CarColor(models.Model):
    col_id = models.AutoField(primary_key=True, db_comment='Id')
    col_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'car_color'


class CarCombustible(models.Model):
    com_id = models.AutoField(primary_key=True, db_comment='Id')
    com_nombre = models.CharField(max_length=255, db_comment='Nombre')
    com_descripcion = models.CharField(max_length=255, db_comment='Descripci�n')

    class Meta:
        managed = False
        db_table = 'car_combustible'


class CarDetalleVenta(models.Model):
    detven_id = models.AutoField(primary_key=True, db_comment='Id')
    detven_cantidad = models.IntegerField(db_comment='Cantidad')
    detven_preciounitario = models.DecimalField(db_column='detven_precioUnitario', max_digits=12, decimal_places=2, db_comment='Preciounitario')  # Field name made lowercase.
    detven_subtotal = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Subtotal')
    detven_fkcarro = models.ForeignKey(CarCarro, models.DO_NOTHING, db_column='detven_fkcarro', db_comment='Carro')
    detven_fkventa = models.ForeignKey('CarVenta', models.DO_NOTHING, db_column='detven_fkventa', db_comment='Venta')
    detven_descripcion = models.CharField(max_length=255, db_comment='Descripci�n')

    class Meta:
        managed = False
        db_table = 'car_detalle_venta'


class CarEmpleado(models.Model):
    emp_id = models.AutoField(primary_key=True, db_comment='Id')
    emp_nombre = models.CharField(max_length=255, db_comment='Nombre')
    emp_apellidopaterno = models.CharField(db_column='emp_apellidoPaterno', max_length=255, db_comment='ApellidoPaterno')  # Field name made lowercase.
    emp_apellidomaterno = models.CharField(db_column='emp_apellidoMaterno', max_length=255, db_comment='ApellidoMaterno')  # Field name made lowercase.
    emp_telefono = models.CharField(max_length=255, db_comment='Tel�fono')
    emp_fkpuesto = models.ForeignKey('CarPuesto', models.DO_NOTHING, db_column='emp_fkpuesto', db_comment='Puesto')
    emp_correo = models.CharField(max_length=255, db_comment='Correo')
    emp_fechaingreso = models.DateField(db_column='emp_fechaIngreso', db_comment='Fechaingreso')  # Field name made lowercase.
    emp_activo = models.IntegerField(db_comment='Activo')

    class Meta:
        managed = False
        db_table = 'car_empleado'


class CarMarca(models.Model):
    mar_id = models.AutoField(primary_key=True, db_comment='Id')
    mar_nombre = models.CharField(max_length=255, db_comment='Nombre')
    mar_paisorigen = models.CharField(db_column='mar_paisOrigen', max_length=255, db_comment='PaisOrigen')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'car_marca'


class CarMetodoPago(models.Model):
    metpag_id = models.AutoField(primary_key=True, db_comment='Id')
    metpag_nombre = models.CharField(max_length=255, db_comment='Nombre')
    metpag_descripcion = models.CharField(max_length=255, db_comment='Descripci�n')
    metpag_fecharegistro = models.DateField(db_column='metpag_fechaRegistro', db_comment='FechaRegistro')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'car_metodo_pago'


class CarModelo(models.Model):
    mod_id = models.AutoField(primary_key=True, db_comment='Id')
    mod_nombre = models.CharField(max_length=255, db_comment='Nombre')
    mod_fkmarca = models.ForeignKey(CarMarca, models.DO_NOTHING, db_column='mod_fkmarca', db_comment='Marca')

    class Meta:
        managed = False
        db_table = 'car_modelo'


class CarMotor(models.Model):
    mot_id = models.AutoField(primary_key=True, db_comment='Id')
    mot_nombre = models.CharField(max_length=255, db_comment='Nombre')
    mot_cilindraje = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Cilindraje')
    mot_caballopotencia = models.DecimalField(db_column='mot_caballoPotencia', max_digits=12, decimal_places=2, db_comment='CaballoPotencia')  # Field name made lowercase.
    mot_tipoaceite = models.CharField(db_column='mot_tipoAceite', max_length=255, db_comment='TipoAceite')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'car_motor'


class CarProducto(models.Model):
    pro_id = models.AutoField(primary_key=True, db_comment='Id')
    pro_nombre = models.CharField(max_length=255, db_comment='Nombre')
    pro_fkmarca = models.ForeignKey(CarMarca, models.DO_NOTHING, db_column='pro_fkmarca', db_comment='Marca')
    pro_impuesto = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Impuesto')
    pro_activo = models.IntegerField(db_comment='Activo')
    pro_preciocompra = models.DecimalField(db_column='pro_precioCompra', max_digits=12, decimal_places=2, db_comment='PrecioCompra')  # Field name made lowercase.
    pro_descuento = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Descuento')
    pro_fkcategoria = models.ForeignKey(CarCategoria, models.DO_NOTHING, db_column='pro_fkcategoria', db_comment='Categoria')

    class Meta:
        managed = False
        db_table = 'car_producto'


class CarPuesto(models.Model):
    pue_id = models.AutoField(primary_key=True, db_comment='Id')
    pue_nombre = models.CharField(max_length=255, db_comment='Nombre')
    pue_salariobase = models.DecimalField(db_column='pue_salarioBase', max_digits=12, decimal_places=2, db_comment='SalarioBase')  # Field name made lowercase.
    pue_descripcion = models.CharField(max_length=255, db_comment='Descripci�n')
    pue_horario = models.CharField(max_length=255, db_comment='Horario')
    pue_activo = models.IntegerField(db_comment='Activo')

    class Meta:
        managed = False
        db_table = 'car_puesto'


class CarTransmision(models.Model):
    tra_id = models.AutoField(primary_key=True, db_comment='Id')
    tra_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'car_transmision'


class CarVenta(models.Model):
    ven_id = models.AutoField(primary_key=True, db_comment='Id')
    ven_folio = models.CharField(max_length=255, db_comment='Folio')
    ven_fecha = models.DateField(db_comment='Fecha')
    ven_total = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Total')
    ven_fkempleado = models.ForeignKey(CarEmpleado, models.DO_NOTHING, db_column='ven_fkempleado', db_comment='Empleado')
    ven_fkcliente = models.ForeignKey(CarCliente, models.DO_NOTHING, db_column='ven_fkcliente', db_comment='Cliente')
    ven_fkmetodopago = models.ForeignKey(CarMetodoPago, models.DO_NOTHING, db_column='ven_fkmetodoPago', db_comment='MetodoPago')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'car_venta'