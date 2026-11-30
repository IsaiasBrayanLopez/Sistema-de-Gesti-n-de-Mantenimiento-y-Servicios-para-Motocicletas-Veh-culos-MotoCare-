import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'providers/servicio_provider.dart';
import 'services/session_service.dart';
import 'views/home_view.dart';
import 'views/login_view.dart';

void main() {
  runApp(
    ChangeNotifierProvider(
      create: (_) => ServicioProvider(),
      child: const MotoCareApp(),
    ),
  );
}

class MotoCareApp extends StatelessWidget {
  const MotoCareApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'MotoCare',
      debugShowCheckedModeBanner: false,
      theme: ThemeData.dark().copyWith(
        scaffoldBackgroundColor: const Color(0xFF121212),
        colorScheme: const ColorScheme.dark(
          primary: Color(0xFFFF6F00),
          secondary: Color(0xFFFF6F00),
          surface: Color(0xFF1E1E1E),
        ),
      ),
      home: const _PantallaInicial(),
    );
  }
}

class _PantallaInicial extends StatelessWidget {
  const _PantallaInicial();

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<int?>(
      future: SessionService().obtenerIdUsuario(),
      builder: (context, snapshot) {
        if (snapshot.connectionState == ConnectionState.waiting) {
          return const Scaffold(body: Center(child: CircularProgressIndicator()));
        }
        if (snapshot.data != null) {
          return FutureBuilder<String>(
            future: SessionService().obtenerNombreUsuario(),
            builder: (_, nombreSnap) => HomeView(
              idUsuario: snapshot.data!,
              nombreUsuario: nombreSnap.data ?? 'Usuario',
            ),
          );
        }
        return const LoginView();
      },
    );
  }
}
