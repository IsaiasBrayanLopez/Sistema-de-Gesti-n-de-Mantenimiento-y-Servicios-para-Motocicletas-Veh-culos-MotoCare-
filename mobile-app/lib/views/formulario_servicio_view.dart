import 'package:flutter/material.dart';
import 'package:intl/intl.dart';
import 'package:provider/provider.dart';
import '../models/servicio_model.dart';
import '../providers/servicio_provider.dart';

/// Pantalla 4: registro y edicion de servicios con calculo automatico de kilometraje.
class FormularioServicioView extends StatefulWidget {
  final int idUsuario;
  final ServicioModel? servicioEditar;

  const FormularioServicioView({
    super.key,
    required this.idUsuario,
    this.servicioEditar,
  });

  @override
  State<FormularioServicioView> createState() => _FormularioServicioViewState();
}

class _FormularioServicioViewState extends State<FormularioServicioView> {
  final _formKey = GlobalKey<FormState>();

  final Map<String, int> _intervalosKm = {
    'Cambio de aceite': 3000,
    'Ajuste de frenos': 5000,
    'Cambio de bujia': 8000,
    'Kit de arrastre': 15000,
    'Servicio general': 10000,
  };

  late String _tipoSeleccionado;
  late String _estadoSeleccionado;
  late TextEditingController _kmController;
  late TextEditingController _proximoKmController;
  late TextEditingController _costoController;
  late TextEditingController _fechaController;
  late TextEditingController _obsController;
  bool _guardando = false;

  @override
  void initState() {
    super.initState();
    final item = widget.servicioEditar;
    _tipoSeleccionado = item?.tipoServicio ?? _intervalosKm.keys.first;
    _estadoSeleccionado = item?.estado ?? 'Pendiente';
    _kmController = TextEditingController(text: item?.kilometraje.toString() ?? '');
    _proximoKmController =
        TextEditingController(text: item?.proximoKilometraje.toString() ?? '');
    _costoController = TextEditingController(text: item?.costo.toString() ?? '');
    _fechaController = TextEditingController(
      text: item?.fechaServicio ?? DateFormat('yyyy-MM-dd').format(DateTime.now()),
    );
    _obsController = TextEditingController(text: item?.observaciones ?? '');
  }

  void _calcularProximoKm() {
    final kmActual = int.tryParse(_kmController.text);
    if (kmActual != null) {
      final incremento = _intervalosKm[_tipoSeleccionado] ?? 3000;
      _proximoKmController.text = (kmActual + incremento).toString();
    }
  }

  Future<void> _elegirFecha() async {
    final fecha = await showDatePicker(
      context: context,
      initialDate: DateTime.now(),
      firstDate: DateTime(2020),
      lastDate: DateTime(2030),
    );
    if (fecha != null) {
      setState(() {
        _fechaController.text = DateFormat('yyyy-MM-dd').format(fecha);
      });
    }
  }

  Future<void> _guardar() async {
    if (!_formKey.currentState!.validate()) return;
    setState(() => _guardando = true);

    final modelo = ServicioModel(
      idServicio: widget.servicioEditar?.idServicio,
      idUsuario: widget.idUsuario,
      tipoServicio: _tipoSeleccionado,
      kilometraje: int.parse(_kmController.text),
      costo: double.parse(_costoController.text),
      fechaServicio: _fechaController.text,
      proximoKilometraje: int.parse(_proximoKmController.text),
      estado: _estadoSeleccionado,
      observaciones: _obsController.text.trim(),
    );

    final ok = await context.read<ServicioProvider>().guardarServicio(modelo);

    if (!mounted) return;
    setState(() => _guardando = false);

    if (ok) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Servicio guardado en la base de datos')),
      );
      Navigator.pop(context);
    } else {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('No se pudo guardar el servicio')),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    final esEdicion = widget.servicioEditar != null;

    return Scaffold(
      appBar: AppBar(
        title: Text(esEdicion ? 'Editar Servicio' : 'Nuevo Servicio'),
      ),
      body: Form(
        key: _formKey,
        child: ListView(
          padding: const EdgeInsets.all(16),
          children: [
            DropdownButtonFormField<String>(
              value: _tipoSeleccionado,
              decoration: const InputDecoration(labelText: 'Tipo de servicio'),
              items: _intervalosKm.keys
                  .map((t) => DropdownMenuItem(value: t, child: Text(t)))
                  .toList(),
              onChanged: (v) {
                if (v != null) {
                  setState(() => _tipoSeleccionado = v);
                  _calcularProximoKm();
                }
              },
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _kmController,
              keyboardType: TextInputType.number,
              decoration: const InputDecoration(labelText: 'Kilometraje actual'),
              onChanged: (_) => _calcularProximoKm(),
              validator: (v) =>
                  (v == null || int.tryParse(v) == null) ? 'Ingresa un numero' : null,
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _proximoKmController,
              keyboardType: TextInputType.number,
              decoration: const InputDecoration(labelText: 'Proximo kilometraje'),
              validator: (v) =>
                  (v == null || int.tryParse(v) == null) ? 'Ingresa un numero' : null,
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _costoController,
              keyboardType: const TextInputType.numberWithOptions(decimal: true),
              decoration: const InputDecoration(labelText: 'Costo'),
              validator: (v) =>
                  (v == null || double.tryParse(v) == null) ? 'Ingresa un monto' : null,
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _fechaController,
              readOnly: true,
              onTap: _elegirFecha,
              decoration: const InputDecoration(labelText: 'Fecha del servicio'),
            ),
            const SizedBox(height: 12),
            DropdownButtonFormField<String>(
              value: _estadoSeleccionado,
              decoration: const InputDecoration(labelText: 'Estado'),
              items: ['Pendiente', 'En Proceso', 'Completado']
                  .map((e) => DropdownMenuItem(value: e, child: Text(e)))
                  .toList(),
              onChanged: (v) {
                if (v != null) setState(() => _estadoSeleccionado = v);
              },
            ),
            const SizedBox(height: 12),
            TextFormField(
              controller: _obsController,
              maxLines: 3,
              decoration: const InputDecoration(labelText: 'Observaciones'),
            ),
            const SizedBox(height: 20),
            ElevatedButton(
              onPressed: _guardando ? null : _guardar,
              child: _guardando
                  ? const CircularProgressIndicator()
                  : Text(esEdicion ? 'Actualizar' : 'Guardar'),
            ),
          ],
        ),
      ),
    );
  }
}
