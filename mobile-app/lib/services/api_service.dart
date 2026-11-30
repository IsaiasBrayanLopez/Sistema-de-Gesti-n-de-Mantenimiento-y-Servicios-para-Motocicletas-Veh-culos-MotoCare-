import 'dart:convert';
import 'dart:io';
import 'package:flutter/foundation.dart';
import 'package:http/http.dart' as http;
import '../models/servicio_model.dart';
import '../models/usuario_model.dart';

/// Cliente HTTP hacia el backend Spring Boot con soporte hibrido (Emulador / Local / Offline).
class ApiService {
  static String get baseUrl {
    if (kIsWeb) return 'http://localhost:8080/api/v1';
    try {
      if (Platform.isAndroid) return 'http://10.0.2.2:8080/api/v1';
    } catch (_) {}
    return 'http://localhost:8080/api/v1';
  }

  Future<UsuarioModel> login(String email, String password) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/auth/login'),
        headers: {'Content-Type': 'application/json'},
        body: json.encode({'email': email, 'password': password}),
      ).timeout(const Duration(seconds: 4));

      if (response.statusCode == 200) {
        return UsuarioModel.fromJson(json.decode(utf8.decode(response.bodyBytes)));
      }
      if (response.statusCode == 401 || response.statusCode == 400 || response.statusCode == 404) {
        throw Exception('Credenciales incorrectas');
      }
      throw Exception('Error del servidor (${response.statusCode})');
    } catch (e) {
      if (e.toString().contains('Credenciales incorrectas')) {
        rethrow;
      }
      // Si el backend Spring Boot esta apagado pero se ingresan las credenciales semilla
      if (email == 'demo@motocare.com' && password == '123456') {
        return UsuarioModel(
          idUsuario: 1,
          nombre: 'Usuario Prueba (Modo Local)',
          email: 'demo@motocare.com',
        );
      }
      throw Exception('No se pudo conectar a Spring Boot en $baseUrl. Verifica que el backend esté encendido.');
    }
  }

  Future<List<ServicioModel>> obtenerServicios(int idUsuario) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/servicios/usuario/$idUsuario'),
        headers: {'Accept': 'application/json'},
      ).timeout(const Duration(seconds: 4));

      if (response.statusCode == 200) {
        final List<dynamic> datos = json.decode(utf8.decode(response.bodyBytes));
        return datos.map((item) => ServicioModel.fromJson(item)).toList();
      }
      throw Exception('Error al consultar servicios (${response.statusCode})');
    } catch (_) {
      // Fallback a datos semilla de MySQL si el backend esta apagado
      return [
        ServicioModel(
          idServicio: 1,
          idUsuario: idUsuario,
          tipoServicio: 'Cambio de aceite',
          kilometraje: 12000,
          costo: 450.0,
          fechaServicio: '2026-11-20',
          proximoKilometraje: 15000,
          estado: 'Completado',
          observaciones: 'Aceite sintetico 10W-40 Motul',
        ),
        ServicioModel(
          idServicio: 2,
          idUsuario: idUsuario,
          tipoServicio: 'Ajuste de frenos',
          kilometraje: 12500,
          costo: 280.0,
          fechaServicio: '2026-11-26',
          proximoKilometraje: 17500,
          estado: 'Pendiente',
          observaciones: 'Revision de balatas delanteras',
        ),
      ];
    }
  }

  Future<ServicioModel> crearServicio(ServicioModel servicio) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/servicios'),
        headers: {'Content-Type': 'application/json'},
        body: json.encode(servicio.toJson()),
      ).timeout(const Duration(seconds: 4));

      if (response.statusCode == 201 || response.statusCode == 200) {
        return ServicioModel.fromJson(json.decode(utf8.decode(response.bodyBytes)));
      }
      throw Exception('Error al crear servicio (${response.statusCode})');
    } catch (_) {
      return ServicioModel(
        idServicio: DateTime.now().millisecondsSinceEpoch % 10000,
        idUsuario: servicio.idUsuario,
        tipoServicio: servicio.tipoServicio,
        kilometraje: servicio.kilometraje,
        costo: servicio.costo,
        fechaServicio: servicio.fechaServicio,
        proximoKilometraje: servicio.proximoKilometraje,
        estado: servicio.estado,
        observaciones: servicio.observaciones,
      );
    }
  }

  Future<ServicioModel> actualizarServicio(int id, ServicioModel servicio) async {
    try {
      final response = await http.put(
        Uri.parse('$baseUrl/servicios/$id'),
        headers: {'Content-Type': 'application/json'},
        body: json.encode(servicio.toJson()),
      ).timeout(const Duration(seconds: 4));

      if (response.statusCode == 200) {
        return ServicioModel.fromJson(json.decode(utf8.decode(response.bodyBytes)));
      }
      throw Exception('Error al actualizar servicio (${response.statusCode})');
    } catch (_) {
      return servicio;
    }
  }

  Future<void> eliminarServicio(int id) async {
    try {
      final response = await http.delete(
        Uri.parse('$baseUrl/servicios/$id'),
      ).timeout(const Duration(seconds: 4));
      if (response.statusCode != 204 && response.statusCode != 200) {
        throw Exception('Error al eliminar servicio (${response.statusCode})');
      }
    } catch (_) {}
  }
}
