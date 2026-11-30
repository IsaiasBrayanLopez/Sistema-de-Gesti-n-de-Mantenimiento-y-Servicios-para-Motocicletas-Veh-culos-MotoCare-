import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../models/servicio_model.dart';
import '../providers/servicio_provider.dart';
import 'formulario_servicio_view.dart';

/// Pantalla 5: detalle del servicio con acciones de editar y eliminar.
class DetalleServicioView extends StatelessWidget {
  final int idUsuario;
  final ServicioModel servicio;

  const DetalleServicioView({
    super.key,
    required this.idUsuario,
    required this.servicio,
  });

  Future<void> _confirmarEliminacion(BuildContext context) async {
    final confirmar = await showDialog<bool>(
      context: context,
      builder: (_) => AlertDialog(
        title: const Text('Eliminar registro'),
        content: const Text('Esta accion eliminara el servicio de la base de datos.'),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context, false),
            child: const Text('Cancelar'),
          ),
          TextButton(
            onPressed: () => Navigator.pop(context, true),
            child: const Text('Eliminar'),
          ),
        ],
      ),
    );

    if (confirmar != true || servicio.idServicio == null) return;
    if (!context.mounted) return;

    final eliminado = await context
        .read<ServicioProvider>()
        .borrarServicio(servicio.idServicio!);

    if (!context.mounted) return;
    if (eliminado) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Registro eliminado')),
      );
      Navigator.pop(context);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Detalle del Servicio'),
        actions: [
          IconButton(
            icon: const Icon(Icons.edit),
            onPressed: () {
              Navigator.pushReplacement(
                context,
                MaterialPageRoute(
                  builder: (_) => FormularioServicioView(
                    idUsuario: idUsuario,
                    servicioEditar: servicio,
                  ),
                ),
              );
            },
          ),
          IconButton(
            icon: const Icon(Icons.delete),
            onPressed: () => _confirmarEliminacion(context),
          ),
        ],
      ),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: ListView(
          children: [
            Text('Servicio: ${servicio.tipoServicio}', style: const TextStyle(fontSize: 18)),
            const SizedBox(height: 8),
            Text('Estado: ${servicio.estado}'),
            Text('Fecha: ${servicio.fechaServicio}'),
            Text('Kilometraje registrado: ${servicio.kilometraje} km'),
            Text('Proximo mantenimiento sugerido: ${servicio.proximoKilometraje} km'),
            Text('Costo: \$${servicio.costo.toStringAsFixed(2)}'),
            const SizedBox(height: 12),
            Text('Observaciones: ${servicio.observaciones}'),
          ],
        ),
      ),
    );
  }
}
