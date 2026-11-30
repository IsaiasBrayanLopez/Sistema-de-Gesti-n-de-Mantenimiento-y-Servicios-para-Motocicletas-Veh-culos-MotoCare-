import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/servicio_provider.dart';
import 'detalle_servicio_view.dart';
import 'formulario_servicio_view.dart';

/// Pantalla 3: historial de servicios consultado desde la API.
class ListaServiciosView extends StatefulWidget {
  final int idUsuario;

  const ListaServiciosView({super.key, required this.idUsuario});

  @override
  State<ListaServiciosView> createState() => _ListaServiciosViewState();
}

class _ListaServiciosViewState extends State<ListaServiciosView> {
  String _filtroEstado = 'Todos';

  @override
  Widget build(BuildContext context) {
    final provider = context.watch<ServicioProvider>();
    final listaFiltrada = _filtroEstado == 'Todos'
        ? provider.servicios
        : provider.servicios.where((s) => s.estado == _filtroEstado).toList();

    return Scaffold(
      appBar: AppBar(title: const Text('Historial de Servicios')),
      floatingActionButton: FloatingActionButton(
        onPressed: () {
          Navigator.push(
            context,
            MaterialPageRoute(
              builder: (_) => FormularioServicioView(idUsuario: widget.idUsuario),
            ),
          );
        },
        child: const Icon(Icons.add),
      ),
      body: Column(
        children: [
          Padding(
            padding: const EdgeInsets.all(12),
            child: DropdownButtonFormField<String>(
              value: _filtroEstado,
              decoration: const InputDecoration(labelText: 'Filtrar por estado'),
              items: ['Todos', 'Pendiente', 'En Proceso', 'Completado']
                  .map((e) => DropdownMenuItem(value: e, child: Text(e)))
                  .toList(),
              onChanged: (v) {
                if (v != null) setState(() => _filtroEstado = v);
              },
            ),
          ),
          Expanded(
            child: provider.cargando
                ? const Center(child: CircularProgressIndicator())
                : listaFiltrada.isEmpty
                    ? const Center(child: Text('No hay servicios en este filtro'))
                    : ListView.builder(
                        itemCount: listaFiltrada.length,
                        itemBuilder: (_, index) {
                          final item = listaFiltrada[index];
                          return ListTile(
                            title: Text(item.tipoServicio),
                            subtitle: Text(
                              '${item.fechaServicio} - ${item.kilometraje} km - ${item.estado}',
                            ),
                            trailing: Text('\$${item.costo.toStringAsFixed(2)}'),
                            onTap: () {
                              Navigator.push(
                                context,
                                MaterialPageRoute(
                                  builder: (_) => DetalleServicioView(
                                    idUsuario: widget.idUsuario,
                                    servicio: item,
                                  ),
                                ),
                              );
                            },
                          );
                        },
                      ),
          ),
        ],
      ),
    );
  }
}
