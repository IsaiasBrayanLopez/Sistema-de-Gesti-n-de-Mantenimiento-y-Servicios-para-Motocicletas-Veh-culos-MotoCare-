/// Representa al usuario autenticado desde el endpoint de login.
class UsuarioModel {
  final int idUsuario;
  final String nombre;
  final String email;

  UsuarioModel({
    required this.idUsuario,
    required this.nombre,
    required this.email,
  });

  factory UsuarioModel.fromJson(Map<String, dynamic> json) {
    return UsuarioModel(
      idUsuario: json['idUsuario'] as int,
      nombre: json['nombre'] as String,
      email: json['email'] as String,
    );
  }
}
