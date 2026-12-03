# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class BasCalle(models.Model):
    cal_id = models.AutoField(primary_key=True, db_comment='Id')
    cal_nombre = models.CharField(max_length=255, db_comment='Nombre')
    cal_fkcolonia = models.ForeignKey('BasColonia', models.DO_NOTHING, db_column='cal_fkcolonia', db_comment='Colonia')
    cal_limitevelocidad = models.IntegerField(db_column='cal_limiteVelocidad', db_comment='LimiteVelocidad')  # Field name made lowercase.
    cal_cantidadsemaforo = models.IntegerField(db_column='cal_cantidadSemaforo', db_comment='CantidadSemaforo')  # Field name made lowercase.
    cal_fktipovia = models.ForeignKey('BasTipoVa', models.DO_NOTHING, db_column='cal_fktipoVia', db_comment='TipoVia')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'bas_calle'


class BasColonia(models.Model):
    col_id = models.AutoField(primary_key=True, db_comment='Id')
    col_nombre = models.CharField(max_length=255, db_comment='Nombre')
    col_codigopostal = models.CharField(db_column='col_codigoPostal', max_length=255, db_comment='CodigoPostal')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'bas_colonia'


class BasLugarDestino(models.Model):
    lugdes_id = models.AutoField(primary_key=True, db_comment='Id')
    lugdes_nombre = models.CharField(max_length=255, db_comment='Nombre')
    lugdes_fkcalle = models.ForeignKey(BasCalle, models.DO_NOTHING, db_column='lugdes_fkcalle', db_comment='Calle')
    lugdes_direccionexacta = models.CharField(db_column='lugdes_direccionExacta', max_length=255, db_comment='DireccionExacta')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'bas_lugar_destino'


class BasMarcaVehculo(models.Model):
    marveh_id = models.AutoField(primary_key=True, db_comment='Id')
    marveh_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'bas_marca_vehículo'


class BasModeloVehculo(models.Model):
    modveh_id = models.AutoField(primary_key=True, db_comment='Id')
    modveh_nombre = models.CharField(max_length=255, db_comment='Nombre')
    modveh_anio = models.IntegerField(db_comment='Año')
    modveh_fkmarca = models.ForeignKey(BasMarcaVehculo, models.DO_NOTHING, db_column='modveh_fkmarca', db_comment='Marca')

    class Meta:
        managed = False
        db_table = 'bas_modelo_vehículo'


class BasNivelTrfico(models.Model):
    nivtrá_id = models.AutoField(primary_key=True, db_comment='Id')
    nivtrá_nombre = models.CharField(max_length=255, db_comment='Nombre')
    nivtrá_descripcion = models.CharField(max_length=255, db_comment='Descripción')

    class Meta:
        managed = False
        db_table = 'bas_nivel_tráfico'


class BasPersona(models.Model):
    per_id = models.AutoField(primary_key=True, db_comment='Id')
    per_nombre = models.CharField(max_length=255, db_comment='Nombre')
    per_apellidopaterno = models.CharField(db_column='per_apellidoPaterno', max_length=255, db_comment='ApellidoPaterno')  # Field name made lowercase.
    per_apellidomaterno = models.CharField(db_column='per_apellidoMaterno', max_length=255, db_comment='ApellidoMaterno')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'bas_persona'


class BasRegistroTrfico(models.Model):
    regtrá_id = models.AutoField(primary_key=True, db_comment='Id')
    regtrá_fkruta = models.ForeignKey('BasRuta', models.DO_NOTHING, db_column='regtrá_fkruta', db_comment='Ruta')
    regtrá_fkniveltrafico = models.ForeignKey(BasNivelTrfico, models.DO_NOTHING, db_column='regtrá_fknivelTrafico', db_comment='NivelTrafico')  # Field name made lowercase.
    regtrá_fechahora = models.DateTimeField(db_column='regtrá_fechaHora', db_comment='FechaHora')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'bas_registro_tráfico'


class BasRuta(models.Model):
    rut_id = models.AutoField(primary_key=True, db_comment='Id')
    rut_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'bas_ruta'


class BasRutaCalle(models.Model):
    rutcal_id = models.AutoField(primary_key=True, db_comment='Id')
    rutcal_fkruta = models.ForeignKey(BasRuta, models.DO_NOTHING, db_column='rutcal_fkruta', db_comment='Ruta')
    rutcal_fkcalle = models.ForeignKey(BasCalle, models.DO_NOTHING, db_column='rutcal_fkcalle', db_comment='Calle')
    rutcal_orden = models.IntegerField(db_comment='Orden')
    rutcal_distanciametro = models.IntegerField(db_column='rutcal_distanciaMetro', db_comment='DistanciaMetro')  # Field name made lowercase.
    rutcal_cantidadsemaforo = models.IntegerField(db_column='rutcal_cantidadSemaforo', db_comment='CantidadSemaforo')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'bas_ruta_calle'


class BasTipoVehculo(models.Model):
    tipveh_id = models.AutoField(primary_key=True, db_comment='Id')
    tipveh_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'bas_tipo_vehículo'


class BasTipoVa(models.Model):
    tipvía_id = models.AutoField(primary_key=True, db_comment='Id')
    tipvía_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'bas_tipo_vía'


class BasUsuario(models.Model):
    usu_id = models.AutoField(primary_key=True, db_comment='Id')
    usu_nombreusuario = models.CharField(db_column='usu_nombreUsuario', max_length=255, db_comment='NombreUsuario')  # Field name made lowercase.
    usu_tiempopreparacionminuto = models.IntegerField(db_column='usu_tiempoPreparacionMinuto', db_comment='TiempoPreparacionMinuto')  # Field name made lowercase.
    usu_fkpersona = models.ForeignKey(BasPersona, models.DO_NOTHING, db_column='usu_fkpersona', db_comment='Persona')

    class Meta:
        managed = False
        db_table = 'bas_usuario'


class BasVehculo(models.Model):
    veh_id = models.AutoField(primary_key=True, db_comment='Id')
    veh_nombre = models.CharField(max_length=255, db_comment='Nombre')
    veh_fkmodelovehiculo = models.ForeignKey(BasModeloVehculo, models.DO_NOTHING, db_column='veh_fkmodeloVehiculo', db_comment='ModeloVehiculo')  # Field name made lowercase.
    veh_fktipovehiculo = models.ForeignKey(BasTipoVehculo, models.DO_NOTHING, db_column='veh_fktipoVehiculo', db_comment='TipoVehiculo')  # Field name made lowercase.
    veh_velocidadpromediokmhora = models.IntegerField(db_column='veh_velocidadPromedioKmHora', db_comment='VelocidadPromedioKmHora')  # Field name made lowercase.
    veh_rendimientocombustiblekmlitro = models.DecimalField(db_column='veh_rendimientoCombustibleKmLitro', max_digits=12, decimal_places=2, db_comment='RendimientoCombustibleKmLitro')  # Field name made lowercase.
    veh_fkusuario = models.ForeignKey(BasUsuario, models.DO_NOTHING, db_column='veh_fkusuario', db_comment='Usuario')

    class Meta:
        managed = False
        db_table = 'bas_vehículo'


class BasViaje(models.Model):
    via_id = models.AutoField(primary_key=True, db_comment='Id')
    via_tiempoviajecalculadominuto = models.IntegerField(db_column='via_tiempoViajeCalculadoMinuto', db_comment='TiempoViajeCalculadoMinuto')  # Field name made lowercase.
    via_horalimitesalida = models.DateTimeField(db_column='via_horaLimiteSalida', db_comment='HoraLimiteSalida')  # Field name made lowercase.
    via_horasalida = models.DateTimeField(db_column='via_horaSalida', db_comment='HoraSalida')  # Field name made lowercase.
    via_horalimitellegada = models.DateTimeField(db_column='via_horaLimiteLlegada', db_comment='HoraLimiteLlegada')  # Field name made lowercase.
    via_distanciarecorridakm = models.DecimalField(db_column='via_distanciaRecorridaKm', max_digits=12, decimal_places=2, db_comment='DistanciaRecorridaKm')  # Field name made lowercase.
    via_fecha = models.DateField(db_comment='Fecha')
    via_fkusuario = models.ForeignKey(BasUsuario, models.DO_NOTHING, db_column='via_fkusuario', db_comment='Usuario')
    via_fkvehiculo = models.ForeignKey(BasVehculo, models.DO_NOTHING, db_column='via_fkvehiculo', db_comment='Vehiculo')
    via_fkruta = models.ForeignKey(BasRuta, models.DO_NOTHING, db_column='via_fkruta', db_comment='Ruta')
    via_fklugardestino = models.ForeignKey(BasLugarDestino, models.DO_NOTHING, db_column='via_fklugarDestino', db_comment='LugarDestino')  # Field name made lowercase.
    via_fkniveltrafico = models.ForeignKey(BasNivelTrfico, models.DO_NOTHING, db_column='via_fknivelTrafico', db_comment='NivelTrafico')  # Field name made lowercase.
    via_horallegada = models.DateTimeField(db_column='via_horaLlegada', db_comment='HoraLlegada')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'bas_viaje'
