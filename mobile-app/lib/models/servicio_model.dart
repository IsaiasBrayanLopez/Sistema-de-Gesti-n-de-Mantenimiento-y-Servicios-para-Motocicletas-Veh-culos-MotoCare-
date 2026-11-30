/// Modelo de registro de mantenimiento sincronizado con registros_servicio en MySQL.
class ServicioModel {
  final int? idServicio;
  final int idUsuario;
  final String tipoServicio;
  final int kilometraje;
  final double costo;
  final String fechaServicio;
  final int proximoKilometraje;
  final String estado;
  final String observaciones;

  ServicioModel({
    this.idServicio,
    required this.idUsuario,
    required this.tipoServicio,
    required this.kilometraje,
    required this.costo,
    required this.fechaServicio,
    required this.proximoKilometraje,
    required this.estado,
    required this.observaciones,
  });

  factory ServicioModel.fromJson(Map<String, dynamic> json) {
    return ServicioModel(
      idServicio: json['idServicio'] as int?,
      idUsuario: json['idUsuario'] as int,
      tipoServicio: json['tipoServicio'] as String,
      kilometraje: json['kilometraje'] as int,
      costo: (json['costo'] as num).toDouble(),
      fechaServicio: json['fechaServicio'] as String,
      proximoKilometraje: json['proximoKilometraje'] as int,
      estado: json['estado'] as String? ?? 'Pendiente',
      observaciones: json['observaciones'] as String? ?? '',
    );
  }

  Map<String, dynamic> toJson() {
    return {
      if (idServicio != null) 'idServicio': idServicio,
      'idUsuario': idUsuario,
      'tipoServicio': tipoServicio,
      'kilometraje': kilometraje,
      'costo': costo,
      'fechaServicio': fechaServicio,
      'proximoKilometraje': proximoKilometraje,
      'estado': estado,
      'observaciones': observaciones,
    };
  }
}
