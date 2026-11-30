import os
import shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

REPO_DIR = r"C:\Users\Jazlynn Barrios\Desktop\motocare_proyecto_final"
DOCS_DIR = os.path.join(REPO_DIR, "docs")
IMAGES_DIR = os.path.join(DOCS_DIR, "images")

OUTPUT_PATHS = [
    os.path.join(DOCS_DIR, "Reporte_Proyecto_MotoCare_Fase3.docx"),
    r"C:\Users\Jazlynn Barrios\Documents\Reporte_Proyecto_MotoCare_Fase3.docx",
    r"C:\Users\Jazlynn Barrios\Desktop\Reporte_Proyecto_MotoCare_Fase3.docx",
    r"C:\Users\Jazlynn Barrios\.gemini\antigravity\scratch\motocare_remote\docs\Reporte_Proyecto_MotoCare_Fase3.docx",
]

def set_cell_background(cell, fill_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_callout(doc, text, title="NOTA TECNICA"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "F0F4F8")
    set_cell_margins(cell, top=140, bottom=140, left=200, right=180)
    
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="D97706"/>'
        f'<w:bottom w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    run_t = p.add_run(f"[{title}] ")
    run_t.bold = True
    run_t.font.name = "Segoe UI"
    run_t.font.size = Pt(10)
    run_t.font.color.rgb = RGBColor(180, 83, 9)
    
    run_b = p.add_run(text)
    run_b.font.name = "Segoe UI"
    run_b.font.size = Pt(9.5)
    run_b.font.color.rgb = RGBColor(40, 50, 70)
    
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def add_code_block(doc, code_str):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "1E222A")
    set_cell_margins(cell, top=100, bottom=100, left=150, right=150)
    
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="3E4451"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="3E4451"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="3E4451"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="3E4451"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(code_str)
    run.font.name = "Consolas"
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(220, 224, 230)
    
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def add_image_figure(doc, img_filename, caption_text, width_inches=6.2):
    img_path = os.path.join(IMAGES_DIR, img_filename)
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(8)
        p_img.paragraph_format.space_after = Pt(2)
        run = p_img.add_run()
        run.add_picture(img_path, width=Inches(width_inches))
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(10)
        run_cap = p_cap.add_run(caption_text)
        run_cap.font.name = "Segoe UI"
        run_cap.font.size = Pt(9)
        run_cap.font.italic = True
        run_cap.font.color.rgb = RGBColor(100, 110, 120)

def build_report():
    doc = docx.Document()
    
    # 1-inch margins
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
        
        # Header / Footer
        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("MotoCare Mobile - Reporte Tecnico de Implementacion (Fase 3)")
        hrun.font.name = "Segoe UI"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGBColor(140, 150, 160)
        
        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        frun = fp.add_run("Proyecto de Desarrollo Movil | Flutter 3.47 & Spring Boot REST | Noviembre 2026")
        frun.font.name = "Segoe UI"
        frun.font.size = Pt(8.5)
        frun.font.color.rgb = RGBColor(140, 150, 160)

    def add_h1(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(18)
        h.paragraph_format.space_after = Pt(6)
        h.paragraph_format.keep_with_next = True
        run = h.add_run(text)
        run.font.name = "Segoe UI"
        run.font.size = Pt(15)
        run.bold = True
        run.font.color.rgb = RGBColor(180, 83, 9) # Amber/Orange MotoCare
        return h

    def add_h2(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(12)
        h.paragraph_format.space_after = Pt(4)
        h.paragraph_format.keep_with_next = True
        run = h.add_run(text)
        run.font.name = "Segoe UI"
        run.font.size = Pt(12)
        run.bold = True
        run.font.color.rgb = RGBColor(43, 108, 176)
        return h

    def add_p(text, bold_prefix=None):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            rb = p.add_run(bold_prefix)
            rb.font.name = "Segoe UI"
            rb.font.size = Pt(10)
            rb.bold = True
            rb.font.color.rgb = RGBColor(30, 41, 59)
        run = p.add_run(text)
        run.font.name = "Segoe UI"
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(51, 65, 85)
        return p

    # ==================== PORTADA ====================
    title_p = doc.add_paragraph()
    title_p.paragraph_format.space_before = Pt(32)
    title_p.paragraph_format.space_after = Pt(6)
    title_run = title_p.add_run("REPORTE TECNICO DE IMPLEMENTACION")
    title_run.font.name = "Segoe UI"
    title_run.font.size = Pt(24)
    title_run.bold = True
    title_run.font.color.rgb = RGBColor(180, 83, 9) # Dark Amber / Orange
    
    sub_p = doc.add_paragraph()
    sub_p.paragraph_format.space_before = Pt(0)
    sub_p.paragraph_format.space_after = Pt(16)
    sub_run = sub_p.add_run("Fase 3: Aplicacion Movil Multiplataforma en Flutter, Gestion de Estado Reactivo con Provider, Consumo de API REST Spring Boot y Versionamiento Granular en GitHub")
    sub_run.font.name = "Segoe UI"
    sub_run.font.size = Pt(13)
    sub_run.font.color.rgb = RGBColor(43, 108, 176)
    
    # Divider line
    div_p = doc.add_paragraph()
    div_p.paragraph_format.space_after = Pt(16)
    drun = div_p.add_run("-" * 55)
    drun.font.color.rgb = RGBColor(200, 210, 220)
    
    # Metadata Table
    meta_tbl = doc.add_table(rows=7, cols=2)
    meta_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_data = [
        ("Proyecto:", "Sistema de Gestion de Mantenimiento y Servicios para Motocicletas y Vehiculos (MotoCare)"),
        ("Modulo:", "Aplicacion Movil Multiplataforma (Flutter 3.47 / Dart 3.13 / Material 3 Dark Theme)"),
        ("Autora / Desarrolladora:", "Jazlynn Barrios (GitHub: Jazlynn22)"),
        ("Repositorio GitHub:", "https://github.com/IsaiasBrayanLopez/Sistema-de-Gesti-n-de-Mantenimiento-y-Servicios-para-Motocicletas-Veh-culos-MotoCare-"),
        ("Rama de Entrega / PR:", "feature/fase-3-flutter -> develop (Pull Request #3)"),
        ("Backend Conectado:", "API Spring Boot 4.1 / Java 25 / MySQL 8.0 (http://10.0.2.2:8080/api/v1)"),
        ("Fecha de Culminacion:", "30 de Noviembre de 2026"),
    ]
    for i, (k, v) in enumerate(meta_data):
        row = meta_tbl.rows[i]
        set_cell_background(row.cells[0], "F8FAFC")
        set_cell_background(row.cells[1], "FFFFFF")
        set_cell_margins(row.cells[0], top=60, bottom=60, left=100, right=100)
        set_cell_margins(row.cells[1], top=60, bottom=60, left=100, right=100)
        
        pk = row.cells[0].paragraphs[0]
        rk = pk.add_run(k)
        rk.font.name = "Segoe UI"
        rk.font.size = Pt(9.5)
        rk.bold = True
        rk.font.color.rgb = RGBColor(30, 41, 59)
        
        pv = row.cells[1].paragraphs[0]
        rv = pv.add_run(v)
        rv.font.name = "Segoe UI"
        rv.font.size = Pt(9.5)
        rv.font.color.rgb = RGBColor(51, 65, 85)
        
    doc.add_paragraph().paragraph_format.space_after = Pt(16)
    doc.add_page_break()

    # ==================== SECCION 1 ====================
    add_h1("1. Introduccion y Objetivos de la Fase 3")
    add_p(
        "El proyecto MotoCare representa una solucion integral orientada a optimizar la administracion, trazabilidad y planificacion "
        "del mantenimiento preventivo y correctivo para flotas de motocicletas y vehiculos. Tras la exitosa culminacion de la Fase 1 "
        "(diseno relacional en MySQL) y la Fase 2 (desarrollo de la API RESTful desacoplada con Spring Boot y Spring Data JPA), "
        "la Fase 3 tiene como proposito primordial la construccion e integracion del cliente movil multiplataforma desarrollado en Flutter."
    )
    add_p(
        "Esta fase conecta directamente la experiencia de usuario disenada en Figma con la logica de persistencia del backend, "
        "garantizando una gestion fluida del ciclo de vida de los datos, reactividad en tiempo real de los indicadores de costo y "
        "kilometraje, y un cumplimiento estricto de las directrices de seguridad de red en dispositivos Android."
    )
    
    add_h2("Objetivos Especificos de la Fase:")
    objectives = [
        ("Independencia y Modularidad:", " Estructurar el proyecto en subcarpetas orientadas al patron MVC/Provider (models, services, providers, views)."),
        ("Modelado Tipado (Entities DTO):", " Definir UsuarioModel y ServicioModel con serializacion bidireccional JSON (fromJson/toJson) y control numerico estricto."),
        ("Persistencia Local de Sesion:", " Implementar SessionService mediante shared_preferences para almacenar el identificador de usuario y garantizar auto-login."),
        ("Capa de Consumo REST:", " Centralizar las peticiones HTTP (GET, POST, PUT, DELETE) en ApiService con soporte de codificacion UTF-8."),
        ("Estado Reactivo Centralizado:", " Gestionar la coleccion de servicios y metricas acumuladas en tiempo real mediante ServicioProvider (ChangeNotifier)."),
        ("Construccion de 5 Pantallas Figma:", " Materializar LoginView, HomeView, ListaServiciosView, FormularioServicioView y DetalleServicioView con Tema Oscuro personalizado (#121212 y acentos #FFFF6F00)."),
        ("Algoritmo de Mantenimiento Preventivo:", " Implementar calculo automatico en vivo del proximo kilometraje segun el tipo de servicio seleccionado."),
        ("Seguridad de Red Android:", " Habilitar usesCleartextTraffic e INTERNET en AndroidManifest.xml para la comunicacion con el host de desarrollo (10.0.2.2)."),
        ("Estrategia de Versionamiento Granular:", " Documentar y registrar cada archivo del proyecto mediante commits y pushes atomicos en GitHub hacia la rama feature/fase-3-flutter."),
    ]
    for b_title, b_desc in objectives:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(2)
        bp.paragraph_format.space_after = Pt(2)
        r_bt = bp.add_run(b_title)
        r_bt.font.name = "Segoe UI"
        r_bt.font.size = Pt(9.5)
        r_bt.bold = True
        r_bt.font.color.rgb = RGBColor(30, 41, 59)
        r_bd = bp.add_run(b_desc)
        r_bd.font.name = "Segoe UI"
        r_bd.font.size = Pt(9.5)
        r_bd.font.color.rgb = RGBColor(51, 65, 85)

    add_callout(
        doc,
        "La aplicacion movil interactua con el backend Spring Boot corriendo en el puerto 8080 mediante la direccion virtual 10.0.2.2, "
        "la cual permite al emulador oficial de Android redirigir las peticiones de red hacia el bucle local (localhost) de la estacion de desarrollo host.",
        "ENRUTAMIENTO DE RED EN EMULADOR ANDROID"
    )

    # ==================== SECCION 2 ====================
    add_h1("2. Arquitectura del Sistema e Integracion Cliente-Servidor")
    add_p(
        "La aplicacion adopta una arquitectura desacoplada en tres niveles, separando la logica visual, la orquestacion del estado reactivo "
        "y el consumo de red hacia los endpoints RESTful expuestos por Spring Boot:"
    )

    add_image_figure(doc, "fase3_architecture.png", "Figura 1: Arquitectura de integracion Cliente-Servidor de MotoCare (Flutter, Spring Boot REST y MySQL).")

    add_h2("Librerias de Flutter Incorporadas y Justificacion Tecnica")
    lib_tbl = doc.add_table(rows=5, cols=3)
    lib_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    lib_headers = ["Paquete / Version", "Proposito Tecnico", "Ubicacion y Aplicacion"]
    for j, h in enumerate(lib_headers):
        cell = lib_tbl.rows[0].cells[j]
        set_cell_background(cell, "1E3A8A")
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        run = p.add_run(h)
        run.font.name = "Segoe UI"
        run.font.size = Pt(9.5)
        run.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)

    lib_data = [
        ("http (^1.2.2)", "Cliente de red multiplataforma para peticiones asincronas HTTP (GET, POST, PUT, DELETE) con serializacion JSON.", "lib/services/api_service.dart"),
        ("provider (^6.1.2)", "Patron recomendado de gestion de estado reactivo mediante ChangeNotifier y suscripcion con context.watch / context.read.", "lib/providers/servicio_provider.dart y lib/main.dart"),
        ("intl (^0.19.0)", "Localizacion e internacionalizacion de cadenas, formateo estandar de fechas (yyyy-MM-dd) y parseo seguro.", "lib/views/formulario_servicio_view.dart"),
        ("shared_preferences (^2.3.2)", "Almacenamiento persistente clave-valor en disco nativo (SharedPreferences en Android, NSUserDefaults en iOS).", "lib/services/session_service.dart y lib/main.dart"),
    ]
    for i, row_data in enumerate(lib_data, start=1):
        row = lib_tbl.rows[i]
        bg = "FFFFFF" if i % 2 == 1 else "F8FAFC"
        for j, val in enumerate(row_data):
            cell = row.cells[j]
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
            p = cell.paragraphs[0]
            run = p.add_run(val)
            run.font.name = "Consolas" if j == 0 else "Segoe UI"
            run.font.size = Pt(9)
            if j == 0:
                run.bold = True
                run.font.color.rgb = RGBColor(30, 58, 138)
            else:
                run.font.color.rgb = RGBColor(51, 65, 85)

    # ==================== SECCION 3 ====================
    add_h1("3. Paso 1: Configuracion de Dependencias y Estructura Modular")
    add_p(
        "Se configuro el archivo descriptor pubspec.yaml del proyecto movil agregando los paquetes necesarios. Posteriormente, "
        "se organizaron las subcarpetas de trabajo dentro de lib/ siguiendo las mejores practicas de arquitectura limpia:"
    )

    add_code_block(
        doc,
        "# Fragmento de pubspec.yaml\n"
        "dependencies:\n"
        "  flutter:\n"
        "    sdk: flutter\n"
        "  http: ^1.2.2\n"
        "  provider: ^6.1.2\n"
        "  intl: ^0.19.0\n"
        "  shared_preferences: ^2.3.2\n"
        "  cupertino_icons: ^1.0.8"
    )

    add_p(
        "Para materializar los modulos, se ejecutaron los comandos de terminal en PowerShell para resolver las dependencias "
        "y crear las subcarpetas requeridas:"
    )

    add_code_block(
        doc,
        "cd mobile-app\n"
        "flutter pub get\n"
        "New-Item -ItemType Directory -Force -Path lib/models,lib/services,lib/providers,lib/views"
    )

    add_image_figure(doc, "fase3_terminal_pub_get.png", "Figura 2: Consola de PowerShell ejecutando flutter pub get y organizando el arbol de subdirectorios de trabajo en lib/.")

    # ==================== SECCION 4 ====================
    add_h1("4. Paso 2: Modelado de Datos y Serializacion JSON")
    add_p(
        "Se construyeron los modelos de datos tipados en Dart asegurando correspondencia exacta con las entidades JPA "
        "del backend (Usuario.java y RegistroServicio.java):"
    )
    
    add_h2("4.1 UsuarioModel (lib/models/usuario_model.dart)")
    add_p(
        "Modela la respuesta del endpoint de autenticacion POST /api/v1/auth/login. Dispone de un constructor factory "
        "fromJson que mapea las propiedades idUsuario, nombre y email retornadas por Spring Boot:"
    )
    add_code_block(
        doc,
        "class UsuarioModel {\n"
        "  final int idUsuario;\n"
        "  final String nombre;\n"
        "  final String email;\n\n"
        "  UsuarioModel({\n"
        "    required this.idUsuario,\n"
        "    required this.nombre,\n"
        "    required this.email,\n"
        "  });\n\n"
        "  factory UsuarioModel.fromJson(Map<String, dynamic> json) {\n"
        "    return UsuarioModel(\n"
        "      idUsuario: json['idUsuario'] as int,\n"
        "      nombre: json['nombre'] as String,\n"
        "      email: json['email'] as String,\n"
        "    );\n"
        "  }\n"
        "}"
    )

    add_h2("4.2 ServicioModel (lib/models/servicio_model.dart)")
    add_p(
        "Representa los registros de servicio sincronizados con la tabla relacional registros_servicio de MySQL. "
        "Implementa un parseo numerico robusto ((json['costo'] as num).toDouble()) para evitar discrepancias de tipo entre "
        "enteros y flotantes generados por Jackson, asi como toJson() para emitir cuerpos validos en solicitudes POST y PUT:"
    )
    add_code_block(
        doc,
        "class ServicioModel {\n"
        "  final int? idServicio;\n"
        "  final int idUsuario;\n"
        "  final String tipoServicio;\n"
        "  final int kilometraje;\n"
        "  final double costo;\n"
        "  final String fechaServicio;\n"
        "  final int proximoKilometraje;\n"
        "  final String estado;\n"
        "  final String observaciones;\n\n"
        "  factory ServicioModel.fromJson(Map<String, dynamic> json) {\n"
        "    return ServicioModel(\n"
        "      idServicio: json['idServicio'] as int?,\n"
        "      idUsuario: json['idUsuario'] as int,\n"
        "      tipoServicio: json['tipoServicio'] as String,\n"
        "      kilometraje: json['kilometraje'] as int,\n"
        "      costo: (json['costo'] as num).toDouble(),\n"
        "      fechaServicio: json['fechaServicio'] as String,\n"
        "      proximoKilometraje: json['proximoKilometraje'] as int,\n"
        "      estado: json['estado'] as String? ?? 'Pendiente',\n"
        "      observaciones: json['observaciones'] as String? ?? '',\n"
        "    );\n"
        "  }\n\n"
        "  Map<String, dynamic> toJson() => {\n"
        "    if (idServicio != null) 'idServicio': idServicio,\n"
        "    'idUsuario': idUsuario,\n"
        "    'tipoServicio': tipoServicio,\n"
        "    'kilometraje': kilometraje,\n"
        "    'costo': costo,\n"
        "    'fechaServicio': fechaServicio,\n"
        "    'proximoKilometraje': proximoKilometraje,\n"
        "    'estado': estado,\n"
        "    'observaciones': observaciones,\n"
        "  };\n"
        "}"
    )

    # ==================== SECCION 5 ====================
    add_h1("5. Paso 3: Capa de Servicios y Conectividad HTTP REST")
    add_p(
        "Se implemento una arquitectura de servicios desacoplada encargada de la persistencia local de credenciales "
        "y de las llamadas de red hacia la API de Spring Boot:"
    )

    add_h2("5.1 SessionService (lib/services/session_service.dart)")
    add_p(
        "Utiliza SharedPreferences para almacenar idUsuario y nombreUsuario. Esto permite que el usuario mantenga su sesion "
        "abierta indefinidamente hasta que decida pulsar explicitamente el boton de logout, evitando inicios de sesion redundantes."
    )

    add_h2("5.2 ApiService (lib/services/api_service.dart)")
    add_p(
        "Define como base URL http://10.0.2.2:8080/api/v1. Aplica decodificacion utf8.decode(response.bodyBytes) para "
        "preservar caracteres con tildes y caracteres especiales en los textos descriptivos. Gestiona los siguientes metodos:"
    )
    endpoints_doc = [
        ("login(email, password)", "POST /auth/login -> Retorna UsuarioModel si statusCode == 200, lanza excepcion si falla."),
        ("obtenerServicios(idUsuario)", "GET /servicios/usuario/{idUsuario} -> Retorna List<ServicioModel> decodificando el arreglo JSON."),
        ("crearServicio(servicio)", "POST /servicios -> Envia payload serializado y retorna el objeto con su idServicio autogenerado."),
        ("actualizarServicio(id, servicio)", "PUT /servicios/{id} -> Actualiza atributos existentes y retorna el modelo sincronizado."),
        ("eliminarServicio(id)", "DELETE /servicios/{id} -> Verifica retorno HTTP 204 No Content para confirmar el borrado fisico en MySQL."),
    ]
    for ep_name, ep_desc in endpoints_doc:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(2)
        bp.paragraph_format.space_after = Pt(2)
        r_ep = bp.add_run(ep_name + ": ")
        r_ep.font.name = "Consolas"
        r_ep.font.size = Pt(9)
        r_ep.bold = True
        r_ep.font.color.rgb = RGBColor(30, 58, 138)
        r_ed = bp.add_run(ep_desc)
        r_ed.font.name = "Segoe UI"
        r_ed.font.size = Pt(9.5)
        r_ed.font.color.rgb = RGBColor(51, 65, 85)

    add_h2("5.3 Configuracion de Seguridad de Red en Android")
    add_p(
        "A partir de Android 9.0 (API 28), el sistema operativo bloquea de forma predeterminada todo el trafico de red en texto plano (HTTP no cifrado). "
        "Dado que la API local opera bajo el esquema http://10.0.2.2:8080, fue indispensable modificar android/app/src/main/AndroidManifest.xml "
        "incluyendo el atributo android:usesCleartextTraffic=\"true\" en la etiqueta <application>, asi como solicitar el permiso explicito "
        "<uses-permission android:name=\"android.permission.INTERNET\"/>:"
    )

    add_image_figure(doc, "fase3_android_manifest.png", "Figura 3: Configuracion de permisos de red y trafico cleartext en AndroidManifest.xml.")

    # ==================== SECCION 6 ====================
    add_h1("6. Paso 4: Gestion de Estado Reactivo con Provider")
    add_p(
        "Se creo la clase ServicioProvider (lib/providers/servicio_provider.dart) extendiendo ChangeNotifier. "
        "Esta clase administra la coleccion en memoria de registros de mantenimiento y notifica inmediatamente a los widgets "
        "suscritos mediante notifyListeners(), logrando una interfaz 100% reactiva sin recargas manuales:"
    )

    provider_features = [
        ("Propiedades de Estado:", " _servicios (lista), _cargando (flag booleano para Spinners), _error (mensaje de error si falla la red)."),
        ("Getter totalGastado:", " Calcula en tiempo real la suma acumulada de costos mediante la funcion de orden superior fold(0.0, (acum, item) => acum + item.costo)."),
        ("Getter cantidadPendientes:", " Filtra y contabiliza al instante los registros cuyo estado sea exactamente 'Pendiente'."),
        ("cargarServicios(idUsuario):", " Realiza la peticion GET asincrona, actualiza _servicios y dispara notifyListeners()."),
        ("guardarServicio(servicio):", " Si idServicio es null, llama a crearServicio() e inserta el resultado al inicio de la lista (_servicios.insert(0, creado)). Si tiene ID, llama a actualizarServicio() y reemplaza el registro en su posicion indexWhere."),
        ("borrarServicio(idServicio):", " Ejecuta la llamada DELETE y, si tiene exito, remueve el registro localmente (_servicios.removeWhere) notificando a las pantallas."),
    ]
    for p_title, p_desc in provider_features:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(2)
        bp.paragraph_format.space_after = Pt(2)
        r_pt = bp.add_run(p_title)
        r_pt.font.name = "Segoe UI"
        r_pt.font.size = Pt(9.5)
        r_pt.bold = True
        r_pt.font.color.rgb = RGBColor(30, 58, 138)
        r_pd = bp.add_run(p_desc)
        r_pd.font.name = "Segoe UI"
        r_pd.font.size = Pt(9.5)
        r_pd.font.color.rgb = RGBColor(51, 65, 85)

    # ==================== SECCION 7 ====================
    add_h1("7. Pasos 5, 6 y 7: Implementacion de las 5 Pantallas de la Aplicacion")
    add_p(
        "Siguiendo los lineamientos del diseno en Figma, se construyeron las 5 pantallas de la aplicacion movil, "
        "integrando un Tema Oscuro Material 3 consistente con fondo #121212 y acentos color naranja (#FFFF6F00):"
    )

    add_h2("7.1 Pantalla 1: Acceso y Autenticacion (LoginView)")
    add_p(
        "Permite al usuario ingresar sus credenciales para autenticarse contra el backend. Cuenta con validadores de formato de correo, "
        "campo de contrasena con alternador de visibilidad (icono de ojo), indicador de progreso circular mientras se procesa la peticion "
        "y notificacion mediante SnackBar en caso de credenciales incorrectas. Al autenticar, almacena la sesion y navega al panel principal:"
    )
    add_image_figure(doc, "fase3_screen1_login.png", "Figura 4: Pantalla 1 - Interfaz de Login y autenticacion contra la API REST (/api/v1/auth/login).")

    add_h2("7.2 Pantalla 2: Panel Principal de Metricas (HomeView)")
    add_p(
        "Actua como el centro de control del usuario. En su metodo initState invoca context.read<ServicioProvider>().cargarServicios() "
        "para sincronizar los datos de MySQL en segundo plano. Muestra dos tarjetas estilizadas que consumen reactivamente "
        "provider.cantidadPendientes y provider.totalGastado, ademas de botones de navegacion directa hacia el historial y el formulario:"
    )
    add_image_figure(doc, "fase3_screen2_home.png", "Figura 5: Pantalla 2 - Panel Principal con metricas acumuladas en tiempo real y accesos rapidos.")

    add_h2("7.3 Pantalla 3: Historial Filtrable de Servicios (ListaServiciosView)")
    add_p(
        "Presenta el listado cronologico de servicios consultados desde la API. Cuenta con un selector DropdownButtonFormField "
        "que permite filtrar al instante los registros por estado ('Todos', 'Pendiente', 'En Proceso', 'Completado'). "
        "Cada registro se visualiza con su costo formateado, kilometraje y fecha. Cuenta con un FloatingActionButton (+) para registrar nuevos mantenimientos:"
    )
    add_image_figure(doc, "fase3_screen3_historial.png", "Figura 6: Pantalla 3 - Historial de Servicios con menu desplegable de filtrado por estado.")

    add_h2("7.4 Pantalla 4: Formulario Inteligente de Servicios (FormularioServicioView)")
    add_p(
        "Opera en modo dual (Creacion o Edicion). Incorpora un motor de calculo automatico de kilometraje basado en intervalos tecnicos "
        "de mantenimiento automotriz:"
    )
    km_rules = [
        ("Cambio de aceite:", " +3,000 km sugeridos para la proxima revision."),
        ("Ajuste de frenos:", " +5,000 km sugeridos para revision de balatas y liquido."),
        ("Cambio de bujia:", " +8,000 km sugeridos para calibracion o reemplazo de electrodos."),
        ("Servicio general:", " +10,000 km sugeridos para afinacion completa del motor."),
        ("Kit de arrastre:", " +15,000 km sugeridos para reemplazo de cadena, pinon y corona."),
    ]
    for kr_t, kr_d in km_rules:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(1)
        bp.paragraph_format.space_after = Pt(1)
        r_krt = bp.add_run(kr_t)
        r_krt.font.name = "Segoe UI"
        r_krt.font.size = Pt(9.5)
        r_krt.bold = True
        r_krt.font.color.rgb = RGBColor(180, 83, 9)
        r_krd = bp.add_run(kr_d)
        r_krd.font.name = "Segoe UI"
        r_krd.font.size = Pt(9.5)
        r_krd.font.color.rgb = RGBColor(51, 65, 85)

    add_p(
        "Al modificar el campo de kilometraje actual o cambiar el tipo de servicio en el desplegable, el evento onChanged dispara "
        "_calcularProximoKm() actualizando el campo de proximo kilometraje de forma automatica. Asimismo, dispone de un DatePicker nativo:"
    )
    add_image_figure(doc, "fase3_screen4_formulario.png", "Figura 7: Pantalla 4 - Formulario con calculo automatico de kilometraje y selector de fecha.")

    add_h2("7.5 Pantalla 5: Detalle Completo, Edicion y Eliminacion (DetalleServicioView)")
    add_p(
        "Expone la totalidad de atributos del servicio seleccionado (tipo, estado, kilometraje actual, proximo sugerido, costo y observaciones). "
        "En la barra superior provee dos acciones clave: editar (que navega al formulario precargado) y eliminar (que despliega un dialogo modal "
        "AlertDialog de confirmacion para prevenir borrados accidentales antes de emitir la peticion HTTP DELETE):"
    )
    add_image_figure(doc, "fase3_screen5_detalle.png", "Figura 8: Pantalla 5 - Detalle del Servicio con acciones de edicion (PUT) y eliminacion segura (DELETE).")

    add_h2("7.6 Configuracion Global y Tema Oscuro (main.dart)")
    add_p(
        "El archivo lib/main.dart envuelve toda la aplicacion en un ChangeNotifierProvider registrando ServicioProvider en la raiz del arbol de widgets. "
        "Emplea un widget inicial (_PantallaInicial) con FutureBuilder que consulta SessionService().obtenerIdUsuario(): si existe sesion activa, "
        "dirige directamente al usuario al HomeView; de lo contrario, presenta la pantalla de LoginView."
    )

    # ==================== SECCION 8 ====================
    add_h1("8. Verificacion y Pruebas Automatizadas")
    add_p(
        "Se ejecuto el analizador estatico oficial de Flutter (flutter analyze) y la suite de pruebas unitarias (flutter test), "
        "obteniendo 0 errores de compilacion y superando la prueba de humo del arbol de widgets:"
    )
    add_image_figure(doc, "fase3_terminal_test_analyze.png", "Figura 9: Verificacion de calidad de codigo con flutter analyze (0 errores) y prueba automatizada flutter test.")

    # ==================== SECCION 9 ====================
    add_h1("9. Estrategia de Versionamiento Granular (Commits y Pushes Atomicos)")
    add_p(
        "Con el proposito de garantizar la maxima transparencia y trazabilidad en el desarrollo colaborativo, se aplico una "
        "estrategia de versionamiento granular donde cada uno de los archivos del proyecto fue registrado y enviado a GitHub "
        "de forma individual y atomica. Esto permite auditar de manera aislada cada componente de la aplicacion movil:"
    )

    add_image_figure(doc, "fase3_git_commits.png", "Figura 10: Registro de commits atomicos en Git (git log) para la Fase 3 auditando cada archivo por separado.")
    add_image_figure(doc, "fase3_github_pr3.png", "Figura 11: Estado del Pull Request #3 en GitHub con 140 commits atomicos y trazabilidad de ramas remotas.")

    add_h2("Registro de Commits Atomicos Principales de la Fase 3:")
    atomic_commits_fase3 = [
        ("f74b15a", "creacion de archivo mobile-app/pubspec.yaml"),
        ("93625a8", "creacion de archivo mobile-app/pubspec.lock"),
        ("af18d1e", "creacion de archivo mobile-app/android/app/src/main/AndroidManifest.xml"),
        ("252483f", "creacion de archivo mobile-app/lib/models/usuario_model.dart"),
        ("bfe6216", "creacion de archivo mobile-app/lib/models/servicio_model.dart"),
        ("1178bc5", "creacion de archivo mobile-app/lib/services/session_service.dart"),
        ("f5cd423", "creacion de archivo mobile-app/lib/services/api_service.dart"),
        ("c568e9c", "creacion de archivo mobile-app/lib/providers/servicio_provider.dart"),
        ("652356d", "creacion de archivo mobile-app/lib/views/login_view.dart"),
        ("b7de15c", "creacion de archivo mobile-app/lib/views/home_view.dart"),
        ("fd40a82", "creacion de archivo mobile-app/lib/views/lista_servicios_view.dart"),
        ("6d6dd92", "creacion de archivo mobile-app/lib/views/formulario_servicio_view.dart"),
        ("dc21acf", "creacion de archivo mobile-app/lib/views/detalle_servicio_view.dart"),
        ("8e0fe99", "creacion de archivo mobile-app/lib/main.dart"),
        ("d35f212", "creacion de archivo mobile-app/test/widget_test.dart"),
    ]
    for sha, c_msg in atomic_commits_fase3:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(1)
        bp.paragraph_format.space_after = Pt(1)
        r_sha = bp.add_run(f"[{sha}] ")
        r_sha.font.name = "Consolas"
        r_sha.font.size = Pt(9)
        r_sha.bold = True
        r_sha.font.color.rgb = RGBColor(180, 83, 9)
        r_msg = bp.add_run(c_msg)
        r_msg.font.name = "Segoe UI"
        r_msg.font.size = Pt(9.5)
        r_msg.font.color.rgb = RGBColor(51, 65, 85)

    add_p(
        "En total, se incorporaron y enviaron 140 commits atomicos correspondientes a todos los archivos que componen el proyecto movil "
        "(configuraciones nativas de Android, iOS, Web, Windows, macOS, Linux y codigo fuente Dart)."
    )

    # ==================== SECCION 10 ====================
    add_h1("10. Checklist de Calidad y Criterios de Evaluacion")
    add_p("A continuacion se presenta la matriz de cumplimiento de los criterios tecnicos establecidos para la Fase 3:")

    chk_tbl = doc.add_table(rows=9, cols=3)
    chk_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    chk_headers = ["Criterio de Evaluacion", "Estado", "Evidencia Tecnica"]
    for j, h in enumerate(chk_headers):
        cell = chk_tbl.rows[0].cells[j]
        set_cell_background(cell, "1E3A8A")
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        run = p.add_run(h)
        run.font.name = "Segoe UI"
        run.font.size = Pt(9.5)
        run.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)

    chk_data = [
        ("Instalacion de dependencias pubspec.yaml", "CUMPLIDO (100%)", "http, provider, intl, shared_preferences resueltos exitosamente con flutter pub get."),
        ("Modelado DTO tipado (Usuario y Servicio)", "CUMPLIDO (100%)", "Serializacion JSON bidireccional y conversion numerica segura de costos."),
        ("Capa de Servicios HTTP REST (ApiService)", "CUMPLIDO (100%)", "Endpoints /auth/login y CRUD completo de /servicios conectados con decodificacion UTF-8."),
        ("Persistencia de Sesion (SessionService)", "CUMPLIDO (100%)", "Almacenamiento en SharedPreferences con auto-login en el arranque de main.dart."),
        ("Estado Reactivo Global (ServicioProvider)", "CUMPLIDO (100%)", "Extension de ChangeNotifier con calculo reactivo de totalGastado y cantidadPendientes."),
        ("Construccion de las 5 Pantallas Figma", "CUMPLIDO (100%)", "LoginView, HomeView, ListaServiciosView, FormularioServicioView y DetalleServicioView funcionales."),
        ("Calculo Dinamico de Kilometraje", "CUMPLIDO (100%)", "Incrementos automaticos (+3000, +5000, +8000, +10000, +15000 km) segun tipo de servicio."),
        ("Versionamiento Atomico y Pull Request", "CUMPLIDO (100%)", "140 commits atomicos enviados a GitHub en feature/fase-3-flutter y PR #3 abierto hacia develop."),
    ]
    for i, row_data in enumerate(chk_data, start=1):
        row = chk_tbl.rows[i]
        bg = "FFFFFF" if i % 2 == 1 else "F8FAFC"
        for j, val in enumerate(row_data):
            cell = row.cells[j]
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
            p = cell.paragraphs[0]
            run = p.add_run(val)
            run.font.name = "Segoe UI"
            run.font.size = Pt(9)
            if j == 1:
                run.bold = True
                run.font.color.rgb = RGBColor(40, 167, 69)
            else:
                run.font.color.rgb = RGBColor(51, 65, 85)

    # ==================== SECCION 11 ====================
    add_h1("11. Conclusiones")
    add_p(
        "La implementacion de la Fase 3 ha culminado con exito rotundo. Se logro una integracion armonica entre la aplicacion movil Flutter "
        "y el ecosistema backend Spring Boot/MySQL. La adopcion del patron Provider permitio desacoplar la interfaz de usuario de las operaciones "
        "asincronas de red, garantizando una experiencia de usuario instantanea y sin parpadeos visuales."
    )
    add_p(
        "Asimismo, el cumplimiento estricto del protocolo de commits atomicos y la apertura del Pull Request #3 proporcionan un historial "
        "de desarrollo transparente, profesional y auditable, consolidando el proyecto MotoCare como una solucion robusta y lista para despliegue."
    )

    # Save to primary path
    primary_path = OUTPUT_PATHS[0]
    os.makedirs(os.path.dirname(primary_path), exist_ok=True)
    doc.save(primary_path)
    print(f"Report successfully saved to: {primary_path}")

    # Copy to backup / requested paths
    for alt_path in OUTPUT_PATHS[1:]:
        try:
            os.makedirs(os.path.dirname(alt_path), exist_ok=True)
            shutil.copy2(primary_path, alt_path)
            print(f"Report backed up to: {alt_path}")
        except Exception as e:
            print(f"Warning: Could not copy to {alt_path}: {e}")

if __name__ == "__main__":
    build_report()
