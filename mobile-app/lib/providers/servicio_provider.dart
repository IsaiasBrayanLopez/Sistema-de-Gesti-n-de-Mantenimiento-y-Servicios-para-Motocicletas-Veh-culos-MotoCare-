import 'package:flutter/material.dart';
import '../models/servicio_model.dart';
import '../services/api_service.dart';

/// Administra la lista de servicios y notifica cambios a las vistas.
class ServicioProvider extends ChangeNotifier {
  final ApiService _apiService = ApiService();

  List<ServicioModel> _servicios = [];
  bool _cargando = false;
  String? _error;

  List<ServicioModel> get servicios => _servicios;
  bool get cargando => _cargando;
  String? get error => _error;

  double get totalGastado =>
      _servicios.fold(0.0, (acumulado, item) => acumulado + item.costo);

  int get cantidadPendientes =>
      _servicios.where((item) => item.estado == 'Pendiente').length;

  Future<void> cargarServicios(int idUsuario) async {
    _cargando = true;
    _error = null;
    notifyListeners();

    try {
      _servicios = await _apiService.obtenerServicios(idUsuario);
    } catch (e) {
      _error = e.toString();
    } finally {
      _cargando = false;
      notifyListeners();
    }
  }

  Future<bool> guardarServicio(ServicioModel servicio) async {
    try {
      if (servicio.idServicio == null) {
        final creado = await _apiService.crearServicio(servicio);
        _servicios.insert(0, creado);
      } else {
        final actualizado = await _apiService.actualizarServicio(
          servicio.idServicio!,
          servicio,
        );
        final idx = _servicios.indexWhere((s) => s.idServicio == actualizado.idServicio);
        if (idx != -1) _servicios[idx] = actualizado;
      }
      notifyListeners();
      return true;
    } catch (e) {
      _error = e.toString();
      notifyListeners();
      return false;
    }
  }

  Future<bool> borrarServicio(int idServicio) async {
    try {
      await _apiService.eliminarServicio(idServicio);
      _servicios.removeWhere((s) => s.idServicio == idServicio);
      notifyListeners();
      return true;
    } catch (e) {
      _error = e.toString();
      notifyListeners();
      return false;
    }
  }
}
