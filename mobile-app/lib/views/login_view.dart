import 'package:flutter/material.dart';
import '../services/api_service.dart';
import '../services/session_service.dart';
import 'home_view.dart';

/// Pantalla 1: autenticacion de usuario contra el backend.
class LoginView extends StatefulWidget {
  const LoginView({super.key});

  @override
  State<LoginView> createState() => _LoginViewState();
}

class _LoginViewState extends State<LoginView> {
  final _formKey = GlobalKey<FormState>();
  final _emailController = TextEditingController(text: 'demo@motocare.com');
  final _passwordController = TextEditingController(text: '123456');
  final _apiService = ApiService();
  final _sessionService = SessionService();

  bool _cargando = false;
  bool _ocultarClave = true;

  Future<void> _ingresar() async {
    if (!_formKey.currentState!.validate()) return;
    setState(() => _cargando = true);

    try {
      final usuario = await _apiService.login(
        _emailController.text.trim(),
        _passwordController.text,
      );
      await _sessionService.guardarSesion(usuario);

      if (!mounted) return;
      Navigator.pushReplacement(
        context,
        MaterialPageRoute(
          builder: (_) => HomeView(
            idUsuario: usuario.idUsuario,
            nombreUsuario: usuario.nombre,
          ),
        ),
      );
    } catch (e) {
      if (!mounted) return;
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text(e.toString().replaceAll('Exception: ', ''))),
      );
    } finally {
      if (mounted) setState(() => _cargando = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('MotoCare - Acceso')),
      body: Padding(
        padding: const EdgeInsets.all(20),
        child: Form(
          key: _formKey,
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              TextFormField(
                controller: _emailController,
                keyboardType: TextInputType.emailAddress,
                decoration: const InputDecoration(labelText: 'Correo electronico'),
                validator: (v) =>
                    (v == null || !v.contains('@')) ? 'Ingresa un correo valido' : null,
              ),
              const SizedBox(height: 14),
              TextFormField(
                controller: _passwordController,
                obscureText: _ocultarClave,
                decoration: InputDecoration(
                  labelText: 'Contrasena',
                  suffixIcon: IconButton(
                    icon: Icon(_ocultarClave ? Icons.visibility : Icons.visibility_off),
                    onPressed: () => setState(() => _ocultarClave = !_ocultarClave),
                  ),
                ),
                validator: (v) =>
                    (v == null || v.isEmpty) ? 'Ingresa tu contrasena' : null,
              ),
              const SizedBox(height: 24),
              SizedBox(
                width: double.infinity,
                child: ElevatedButton(
                  onPressed: _cargando ? null : _ingresar,
                  child: _cargando
                      ? const CircularProgressIndicator()
                      : const Text('Iniciar sesion'),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
