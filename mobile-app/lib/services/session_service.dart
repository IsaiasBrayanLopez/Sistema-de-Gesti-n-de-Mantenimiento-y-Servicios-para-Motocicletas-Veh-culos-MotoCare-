import 'package:shared_preferences/shared_preferences.dart';
import '../models/usuario_model.dart';

/// Guarda y recupera la sesion local del usuario.
class SessionService {
  Future<void> guardarSesion(UsuarioModel usuario) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setInt('idUsuario', usuario.idUsuario);
    await prefs.setString('nombreUsuario', usuario.nombre);
  }

  Future<int?> obtenerIdUsuario() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getInt('idUsuario');
  }

  Future<String> obtenerNombreUsuario() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getString('nombreUsuario') ?? 'Usuario';
  }

  Future<void> cerrarSesion() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.clear();
  }
}
