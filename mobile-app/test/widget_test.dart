import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:mobile_app/main.dart';
import 'package:mobile_app/providers/servicio_provider.dart';
import 'package:provider/provider.dart';

void main() {
  testWidgets('App loads smoke test', (WidgetTester tester) async {
    await tester.pumpWidget(
      ChangeNotifierProvider(
        create: (_) => ServicioProvider(),
        child: const MotoCareApp(),
      ),
    );
    expect(find.byType(MaterialApp), findsOneWidget);
  });
}
