import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/servicio_provider.dart';
import '../services/session_service.dart';
import 'formulario_servicio_view.dart';
import 'lista_servicios_view.dart';
import 'login_view.dart';

/// Pantalla 2: panel principal con metricas y accesos rapidos.
class HomeView extends StatefulWidget {
  final int idUsuario;
  final String nombreUsuario;

  const HomeView({
    super.key,
    required this.idUsuario,
    required this.nombreUsuario,
  });

  @override
  State<HomeView> createState() => _HomeViewState();
}

class _HomeViewState extends State<HomeView> {
  @override
  void initState() {
    super.initState();
    Future.microtask(() {
      if (!mounted) return;
      context.read<ServicioProvider>().cargarServicios(widget.idUsuario);
    });
  }

  Future<void> _salir() async {
    await SessionService().cerrarSesion();
    if (!mounted) return;
    Navigator.pushReplacement(
      context,
      MaterialPageRoute(builder: (_) => const LoginView()),
    );
  }

  @override
  Widget build(BuildContext context) {
    final provider = context.watch<ServicioProvider>();

    return Scaffold(
      appBar: AppBar(
        title: Text('Hola, ${widget.nombreUsuario}'),
        actions: [
          IconButton(icon: const Icon(Icons.logout), onPressed: _salir),
        ],
      ),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Card(
              child: ListTile(
                title: const Text('Servicios pendientes'),
                trailing: Text(
                  '${provider.cantidadPendientes}',
                  style: const TextStyle(fontSize: 22, fontWeight: FontWeight.bold),
                ),
              ),
            ),
            const SizedBox(height: 10),
            Card(
              child: ListTile(
                title: const Text('Total invertido en mantenimiento'),
                trailing: Text(
                  '\$${provider.totalGastado.toStringAsFixed(2)}',
                  style: const TextStyle(fontSize: 20, fontWeight: FontWeight.bold),
                ),
              ),
            ),
            const SizedBox(height: 24),
            ElevatedButton(
              onPressed: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(
                    builder: (_) => ListaServiciosView(idUsuario: widget.idUsuario),
                  ),
                );
              },
              child: const Text('Ver historial completo'),
            ),
            const SizedBox(height: 12),
            OutlinedButton(
              onPressed: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(
                    builder: (_) => FormularioServicioView(idUsuario: widget.idUsuario),
                  ),
                );
              },
              child: const Text('Registrar nuevo servicio'),
            ),
          ],
        ),
      ),
    );
  }
}
