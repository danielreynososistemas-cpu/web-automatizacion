import os
from urllib.parse import quote
from flask import Flask, render_template_string

app = Flask(__name__)

# Configuración de contacto (Reemplazar por el número real con código de país sin +)
WHATSAPP_NUMBER = os.environ.get("WHATSAPP_NUMBER", "5493510000000")

SOLUCIONES = [
    {
        "icono": "🏭",
        "titulo": "Empresas y Distribuidoras",
        "subtitulo": "Control operativo integral y trazabilidad",
        "beneficios": [
            "Control de stock y múltiples depósitos en tiempo real.",
            "Gestión ágil de pedidos, remitos y listas de precios diferenciadas.",
            "Cuentas corrientes de clientes y proveedores con alertas de vencimiento.",
            "Reportes gerenciales de rentabilidad y ventas por vendedor o zona.",
        ],
        "mensaje_wsp": "Hola NTB! Tengo una empresa/distribuidora en Córdoba y me interesa consultar por un sistema de gestión a medida.",
    },
    {
        "icono": "🏥",
        "titulo": "Clínicas y Centros de Salud",
        "subtitulo": "Menos ausentismo y administración ordenada",
        "beneficios": [
            "Agenda digital de turnos multi-profesional y por especialidad.",
            "Recordatorios automáticos por WhatsApp para reducir ausencias.",
            "Historias clínicas digitales centralizadas y seguras.",
            "Control de caja diaria, liquidación de profesionales y obras sociales.",
        ],
        "mensaje_wsp": "Hola NTB! Me interesa conocer el sistema para clínicas y centros de salud (turnos, WhatsApp y caja).",
    },
    {
        "icono": "🏪",
        "titulo": "Comercios y Grandes Kioscos",
        "subtitulo": "Velocidad en mostrador y control total",
        "beneficios": [
            "Punto de venta (POS) ultra rápido con lector de código de barras.",
            "Alertas automáticas de stock mínimo y reposición inteligente.",
            "Control estricto de caja por turno y arqueo ciego.",
            "Monitoreo remoto de ventas y movimientos en vivo desde el celular.",
        ],
        "mensaje_wsp": "Hola NTB! Tengo un comercio y busco un sistema rápido de punto de venta y control remoto.",
    },
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NTB — Sistemas a Medida Córdoba | Software de Gestión y Automatización</title>
    <meta name="description" content="Desarrollo de software de gestión a medida, control de stock, turnos médicos y punto de venta para negocios en Córdoba Capital e interior.">
    <style>
        :root {
            --bg-main: #0b1120;
            --bg-card: #131c31;
            --bg-card-hover: #19243e;
            --primary: #3b82f6;
            --primary-hover: #2563eb;
            --whatsapp: #22c55e;
            --whatsapp-hover: #16a34a;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --border: #1e293b;
            --accent: #38bdf8;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        html {
            scroll-behavior: smooth;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            background-color: var(--bg-main);
            color: var(--text-main);
            line-height: 1.6;
        }

        a {
            text-decoration: none;
            color: inherit;
        }

        .container {
            width: 100%;
            max-width: 1140px;
            margin: 0 auto;
            padding: 0 20px;
        }

        /* Navbar */
        header {
            position: sticky;
            top: 0;
            z-index: 100;
            background: rgba(11, 17, 32, 0.9);
            backdrop-filter: blur(10px);
            border-bottom: 1px solid var(--border);
        }

        .nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            height: 72px;
        }

        .brand {
            font-size: 1.25rem;
            font-weight: 800;
            letter-spacing: -0.5px;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .brand-badge {
            background: var(--primary);
            color: #fff;
            padding: 3px 8px;
            border-radius: 6px;
            font-size: 0.85rem;
        }

        .nav-links {
            display: flex;
            align-items: center;
            gap: 24px;
        }

        .nav-links a.link {
            color: var(--text-muted);
            font-weight: 500;
            font-size: 0.95rem;
            transition: color 0.2s;
        }

        .nav-links a.link:hover {
            color: var(--text-main);
        }

        /* Buttons */
        .btn {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            padding: 12px 22px;
            border-radius: 8px;
            font-weight: 600;
            font-size: 0.95rem;
            transition: all 0.2s ease;
            cursor: pointer;
            border: none;
        }

        .btn-wsp {
            background-color: var(--whatsapp);
            color: #052e16;
        }

        .btn-wsp:hover {
            background-color: var(--whatsapp-hover);
            color: #fff;
            transform: translateY(-1px);
        }

        .btn-outline {
            border: 1px solid var(--border);
            background: var(--bg-card);
            color: var(--text-main);
        }

        .btn-outline:hover {
            border-color: var(--accent);
            background: var(--bg-card-hover);
        }

        /* Hero */
        .hero {
            padding: 84px 0 72px;
            text-align: center;
            background: radial-gradient(circle at top center, rgba(59, 130, 246, 0.15), transparent 60%);
        }

        .location-pill {
            display: inline-block;
            background: rgba(56, 189, 248, 0.1);
            color: var(--accent);
            border: 1px solid rgba(56, 189, 248, 0.25);
            padding: 6px 14px;
            border-radius: 999px;
            font-size: 0.85rem;
            font-weight: 600;
            margin-bottom: 20px;
        }

        .hero h1 {
            font-size: clamp(2rem, 4.5vw, 3.3rem);
            font-weight: 800;
            line-height: 1.15;
            letter-spacing: -1px;
            max-width: 850px;
            margin: 0 auto 20px;
        }

        .hero h1 span {
            color: var(--accent);
        }

        .hero p {
            color: var(--text-muted);
            font-size: 1.125rem;
            max-width: 680px;
            margin: 0 auto 36px;
        }

        .hero-actions {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 14px;
        }

        /* Sections */
        section {
            padding: 72px 0;
        }

        .section-header {
            text-align: center;
            max-width: 680px;
            margin: 0 auto 48px;
        }

        .section-header h2 {
            font-size: 2rem;
            font-weight: 700;
            margin-bottom: 12px;
        }

        .section-header p {
            color: var(--text-muted);
        }

        /* Cards Grid */
        .grid-3 {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(310px, 1fr));
            gap: 24px;
        }

        .card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 30px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            transition: transform 0.2s, border-color 0.2s;
        }

        .card:hover {
            transform: translateY(-4px);
            border-color: rgba(56, 189, 248, 0.4);
        }

        .card-icon {
            font-size: 2.2rem;
            margin-bottom: 16px;
        }

        .card h3 {
            font-size: 1.35rem;
            margin-bottom: 6px;
        }

        .card-sub {
            color: var(--accent);
            font-size: 0.9rem;
            font-weight: 500;
            margin-bottom: 20px;
        }

        .card ul {
            list-style: none;
            margin-bottom: 28px;
        }

        .card ul li {
            position: relative;
            padding-left: 22px;
            margin-bottom: 12px;
            color: #cbd5e1;
            font-size: 0.95rem;
        }

        .card ul li::before {
            content: "✓";
            position: absolute;
            left: 0;
            color: var(--whatsapp);
            font-weight: bold;
        }

        .card .btn {
            width: 100%;
        }

        /* Diferenciales */
        .features-strip {
            background: var(--bg-card);
            border-top: 1px solid var(--border);
            border-bottom: 1px solid var(--border);
        }

        .feature-item h4 {
            font-size: 1.1rem;
            margin-bottom: 8px;
            color: var(--text-main);
        }

        .feature-item p {
            color: var(--text-muted);
            font-size: 0.95rem;
        }

        /* CTA Final */
        .cta-box {
            background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
            border: 1px solid rgba(56, 189, 248, 0.3);
            border-radius: 16px;
            padding: 48px 32px;
            text-align: center;
        }

        .cta-box h2 {
            font-size: 1.9rem;
            margin-bottom: 14px;
        }

        .cta-box p {
            color: var(--text-muted);
            max-width: 600px;
            margin: 0 auto 28px;
        }

        /* Footer */
        footer {
            border-top: 1px solid var(--border);
            padding: 32px 0;
            text-align: center;
            color: var(--text-muted);
            font-size: 0.9rem;
        }

        @media (max-width: 640px) {
            .nav-links a.link {
                display: none;
            }
            .hero {
                padding: 56px 0 48px;
            }
        }
    </style>
</head>
<body>

    <header>
        <div class="container nav">
            <a href="#" class="brand">
                <span class="brand-badge">NTB</span>
                <span>Sistemas a Medida</span>
            </a>
            <nav class="nav-links">
                <a href="#soluciones" class="link">Soluciones</a>
                <a href="#ventajas" class="link">Por qué a medida</a>
                <a href="{{ wsp_general }}" target="_blank" rel="noopener" class="btn btn-wsp">
                    Contactar por WhatsApp
                </a>
            </nav>
        </div>
    </header>

    <main>
        <!-- Hero -->
        <section class="hero">
            <div class="container">
                <span class="location-pill">📍 Córdoba Capital e Interior Provincial</span>
                <h1>Software de gestión y automatización <span>adaptado a tu negocio</span></h1>
                <p>
                    Dejá atrás las planillas sueltas y los sistemas enlatados que te obligan a cambiar tu forma de trabajar. Desarrollamos herramientas rápidas, claras y accesibles desde cualquier dispositivo.
                </p>
                <div class="hero-actions">
                    <a href="{{ wsp_general }}" target="_blank" rel="noopener" class="btn btn-wsp">
                        Solicitar asesoramiento sin cargo
                    </a>
                    <a href="#soluciones" class="btn btn-outline">
                        Ver soluciones por rubro
                    </a>
                </div>
            </div>
        </section>

        <!-- Soluciones por Rubro -->
        <section id="soluciones">
            <div class="container">
                <div class="section-header">
                    <h2>Soluciones por Rubro</h2>
                    <p>Módulos probados que personalizamos según la operatoria real de tu empresa, clínica o comercio.</p>
                </div>

                <div class="grid-3">
                    {% for item in soluciones %}
                    <article class="card">
                        <div>
                            <div class="card-icon">{{ item.icono }}</div>
                            <h3>{{ item.titulo }}</h3>
                            <div class="card-sub">{{ item.subtitulo }}</div>
                            <ul>
                                {% for beneficio in item.beneficios %}
                                <li>{{ beneficio }}</li>
                                {% endfor %}
                            </ul>
                        </div>
                        <a href="{{ item.wsp_url }}" target="_blank" rel="noopener" class="btn btn-wsp">
                            Consultar por este sistema
                        </a>
                    </article>
                    {% endfor %}
                </div>
            </div>
        </section>

        <!-- Ventajas -->
        <section id="ventajas" class="features-strip">
            <div class="container">
                <div class="section-header">
                    <h2>¿Por qué elegir un desarrollo a medida?</h2>
                    <p>Tecnología pensada para resolver cuellos de botella operativos desde el primer día.</p>
                </div>
                <div class="grid-3">
                    <div class="feature-item">
                        <h4>⚡ 100% Adaptado a tu flujo</h4>
                        <p>No pagás por decenas de funciones que no usás. El sistema se construye exactamente alrededor de tus procesos y reglas de negocio.</p>
                    </div>
                    <div class="feature-item">
                        <h4>📱 Acceso web y desde el celular</h4>
                        <p>Controlá tus cajas, turnos o depósitos en tiempo real desde la oficina, tu casa o cualquier lugar con conexión a internet.</p>
                    </div>
                    <div class="feature-item">
                        <h4>🤝 Soporte directo en Córdoba</h4>
                        <p>Trato directo con el equipo de desarrollo para capacitación, ajustes rápidos y evolución continua a medida que crece tu negocio.</p>
                    </div>
                </div>
            </div>
        </section>

        <!-- CTA Final -->
        <section>
            <div class="container">
                <div class="cta-box">
                    <h2>¿Tenés un proceso manual que te hace perder tiempo o dinero?</h2>
                    <p>Contanos brevemente cómo trabajás hoy y te proponemos una solución concreta con tiempos y presupuesto claros.</p>
                    <a href="{{ wsp_general }}" target="_blank" rel="noopener" class="btn btn-wsp">
                        Hablar ahora por WhatsApp
                    </a>
                </div>
            </div>
        </section>
    </main>

    <footer>
        <div class="container">
            <p><strong>NTB — Sistemas a Medida Córdoba</strong> · Desarrollo de Software de Gestión y Automatización · Córdoba, Argentina</p>
        </div>
    </footer>

</body>
</html>
"""


def build_whatsapp_url(message: str) -> str:
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(message)}"


@app.route("/")
def index():
    soluciones_con_links = []
    for sol in SOLUCIONES:
        item = sol.copy()
        item["wsp_url"] = build_whatsapp_url(sol["mensaje_wsp"])
        soluciones_con_links.append(item)

    wsp_general = build_whatsapp_url(
        "Hola NTB! Visité su web y me gustaría consultar por el desarrollo de un sistema a medida."
    )

    return render_template_string(
        HTML_TEMPLATE,
        soluciones=soluciones_con_links,
        wsp_general=wsp_general,
    )


@app.route("/health")
def health():
    return {"status": "ok"}, 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
