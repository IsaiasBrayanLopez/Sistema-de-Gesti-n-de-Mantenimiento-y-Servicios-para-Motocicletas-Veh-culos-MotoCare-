import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/servicio_model.dart';
import '../models/usuario_model.dart';

/// Cliente HTTP hacia el backend Spring Boot.
class ApiService {
  static const String baseUrl = 'http://10.0.2.2:8080/api/v1';

  Future<UsuarioModel> login(String email, String password) async {
    final response = await http.post(
      Uri.parse('$baseUrl/auth/login'),
      headers: {'Content-Type': 'application/json'},
      body: json.encode({'email': email, 'password': password}),
    );

    if (response.statusCode == 200) {
      return UsuarioModel.fromJson(json.decode(utf8.decode(response.bodyBytes)));
    }
    throw Exception('Credenciales incorrectas');
  }

  Future<List<ServicioModel>> obtenerServicios(int idUsuario) async {
    final response = await http.get(
      Uri.parse('$baseUrl/servicios/usuario/$idUsuario'),
      headers: {'Accept': 'application/json'},
    );

    if (response.statusCode == 200) {
      final List<dynamic> datos = json.decode(utf8.decode(response.bodyBytes));
      return datos.map((item) => ServicioModel.fromJson(item)).toList();
    }
    throw Exception('Error al consultar servicios (${response.statusCode})');
  }

  Future<ServicioModel> crearServicio(ServicioModel servicio) async {
    final response = await http.post(
      Uri.parse('$baseUrl/servicios'),
      headers: {'Content-Type': 'application/json'},
      body: json.encode(servicio.toJson()),
    );

    if (response.statusCode == 201 || response.statusCode == 200) {
      return ServicioModel.fromJson(json.decode(utf8.decode(response.bodyBytes)));
    }
    throw Exception('Error al crear servicio (${response.statusCode})');
  }

  Future<ServicioModel> actualizarServicio(int id, ServicioModel servicio) async {
    final response = await http.put(
      Uri.parse('$baseUrl/servicios/$id'),
      headers: {'Content-Type': 'application/json'},
      body: json.encode(servicio.toJson()),
    );

    if (response.statusCode == 200) {
      return ServicioModel.fromJson(json.decode(utf8.decode(response.bodyBytes)));
    }
    throw Exception('Error al actualizar servicio (${response.statusCode})');
  }

  Future<void> eliminarServicio(int id) async {
    final response = await http.delete(Uri.parse('$baseUrl/servicios/$id'));
    if (response.statusCode != 204 && response.statusCode != 200) {
      throw Exception('Error al eliminar servicio (${response.statusCode})');
    }
  }
}
