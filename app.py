import os
from flask import Flask, render_template_string

app = Flask(__name__)

# Cambiá este número por tu WhatsApp real (549 + 351 + número)
WHATSAPP_NUMERO = "5493512412225"

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sistemas a Medida Córdoba | Automatización por WhatsApp y Web</title>
    <style>
        :root {
            --bg: #0f172a;
            --card: #1e293b;
            --text: #f8fafc;
            --muted: #94a3b8;
            --primary: #22c55e;
            --primary-hover: #16a34a;
            --accent: #38bdf8;
            --border: #334155;
        }
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
        }
        body {
            background-color: var(--bg);
            color: var(--text);
            line-height: 1.6;
        }
        .container {
            max-width: 1050px;
            margin: 0 auto;
            padding: 0 20px;
        }
        header {
            padding: 20px 0;
            border-bottom: 1px solid var(--border);
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 10px;
        }
        .brand {
            font-size: 1.25rem;
            font-weight: 700;
            color: var(--text);
        }
        .brand span {
            color: var(--accent);
        }
        .btn-wsp {
            display: inline-block;
            background-color: var(--primary);
            color: #052e16;
            font-weight: 700;
            text-decoration: none;
            padding: 12px 22px;
            border-radius: 8px;
            transition: background 0.2s;
        }
        .btn-wsp:hover {
            background-color: var(--primary-hover);
            color: #ffffff;
        }
        .hero {
            padding: 65px 0 50px;
            text-align: center;
        }
        .badge {
            display: inline-block;
            background: rgba(56, 189, 248, 0.15);
            color: var(--accent);
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 0.85rem;
            font-weight: 600;
            margin-bottom: 18px;
        }
        .hero h1 {
            font-size: 2.4rem;
            line-height: 1.2;
            margin-bottom: 18px;
        }
        .hero p {
            color: var(--muted);
            font-size: 1.15rem;
            max-width: 720px;
            margin: 0 auto 30px;
        }
        .section {
            padding: 45px 0;
        }
        .section-title {
            text-align: center;
            font-size: 1.75rem;
            margin-bottom: 10px;
        }
        .section-sub {
            text-align: center;
            color: var(--muted);
            margin-bottom: 35px;
        }
        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
            gap: 20px;
        }
        .card {
            background: var(--card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 25px;
        }
        .card h3 {
            color: var(--accent);
            margin-bottom: 12px;
            font-size: 1.2rem;
        }
        .card p {
            color: var(--muted);
            font-size: 0.96rem;
            margin-bottom: 14px;
        }
        .card ul {
            list-style: none;
            color: var(--text);
            font-size: 0.92rem;
        }
        .card ul li {
            margin-bottom: 8px;
            padding-left: 18px;
            position: relative;
        }
        .card ul li::before {
            content: "✓";
            color: var(--primary);
            position: absolute;
            left: 0;
            font-weight: bold;
        }
        .steps {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
        }
        .step-num {
            display: inline-block;
            background: var(--accent);
            color: var(--bg);
            font-weight: 800;
            width: 32px;
            height: 32px;
            line-height: 32px;
            text-align: center;
            border-radius: 50%;
            margin-bottom: 12px;
        }
        .cta-box {
            background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
            border: 1px solid var(--accent);
            border-radius: 14px;
            padding: 40px 25px;
            text-align: center;
            margin: 30px 0 50px;
        }
        .cta-box h2 {
            margin-bottom: 12px;
            font-size: 1.8rem;
        }
        .cta-box p {
            color: var(--muted);
            max-width: 620px;
            margin: 0 auto 25px;
        }
        footer {
            border-top: 1px solid var(--border);
            padding: 25px 0;
            text-align: center;
            color: var(--muted);
            font-size: 0.9rem;
        }
        @media (max-width: 600px) {
            .hero h1 { font-size: 1.85rem; }
        }
    </style>
</head>
<body>

    <div class="container">
        <header>
            <div class="brand">Sistemas a Medida <span>Córdoba</span></div>
            <a class="btn-wsp" href="https://wa.me/{{ wsp }}?text=Hola%2C%20quisiera%20consultar%20por%20un%20sistema%20a%20medida" target="_blank">
                Consultar por WhatsApp
            </a>
        </header>

        <section class="hero">
            <div class="badge">Córdoba Capital y atención remota</div>
            <h1>Automatización de Ventas y Gestión por WhatsApp y Web</h1>
            <p>
                Desarrollamos sistemas simples, rápidos y a medida para que empresas, centros de salud y comercios ordenen sus pedidos, turnos y operaciones diarias sin perder tiempo.
            </p>
            <a class="btn-wsp" href="https://wa.me/{{ wsp }}?text=Hola%2C%20quiero%20ver%20una%20demo%20de%20c%C3%B3mo%20funciona%20el%20sistema" target="_blank">
                Pedir demo de 1 minuto por WhatsApp
            </a>
        </section>

        <section class="section">
            <h2 class="section-title">Soluciones según tu actividad</h2>
            <p class="section-sub">Adaptamos la tecnología al ritmo real de tu negocio, sin sistemas enlatados ni vueltas.</p>
            
            <div class="grid">
                <div class="card">
                    <h3>Empresas y Distribuidoras</h3>
                    <p>Centralizá pedidos, consultas y seguimiento operativo en tiempo real.</p>
                    <ul>
                        <li>Toma de pedidos y consultas por WhatsApp</li>
                        <li>Panel web de control y estados</li>
                        <li>Menos errores y menos planillas sueltas</li>
                    </ul>
                </div>

                <div class="card">
                    <h3>Centros de Salud y Clínicas</h3>
                    <p>Ordená la agenda de profesionales y reducí las ausencias de pacientes.</p>
                    <ul>
                        <li>Turnero web simple y accesible</li>
                        <li>Confirmación y recordatorios por WhatsApp</li>
                        <li>Panel ágil para recepción</li>
                    </ul>
                </div>

                <div class="card">
                    <h3>Comercios y Grandes Kioscos</h3>
                    <p>Herramientas prácticas para vender más rápido y controlar la diaria.</p>
                    <ul>
                        <li>Pedidos rápidos o catálogo por WhatsApp</li>
                        <li>Control de movimientos, clientes o fiado</li>
                        <li>Fácil de usar desde celular o PC</li>
                    </ul>
                </div>
            </div>
        </section>

        <section class="section">
            <h2 class="section-title">Cómo trabajamos</h2>
            <p class="section-sub">Un proceso claro, directo y con acompañamiento real.</p>
            
            <div class="steps">
                <div class="card">
                    <div class="step-num">1</div>
                    <h3>Relevamos tu necesidad</h3>
                    <p>Charlamos 15 minutos para detectar dónde hoy perdés tiempo, mensajes o ventas.</p>
                </div>
                <div class="card">
                    <div class="step-num">2</div>
                    <h3>Armamos tu sistema</h3>
                    <p>Construimos la web y la integración con WhatsApp adaptadas exactamente a tu forma de trabajar.</p>
                </div>
                <div class="card">
                    <div class="step-num">3</div>
                    <h3>Salís operando</h3>
                    <p>Lo probás en funcionamiento real, ajustamos detalles y contás con soporte técnico directo.</p>
                </div>
            </div>
        </section>

        <div class="cta-box">
            <h2>¿Querés ver cómo quedaría en tu negocio?</h2>
            <p>Escribinos por WhatsApp, contanos qué rubro tenés y te mostramos una demostración práctica sin compromiso.</p>
            <a class="btn-wsp" href="https://wa.me/{{ wsp }}?text=Hola%20Daniel%2C%20te%20escribo%20desde%20la%20web%20de%20Sistemas%20a%20Medida%20C%C3%B3rdoba" target="_blank">
                Hablar ahora por WhatsApp
            </a>
        </div>

        <footer>
            <p><strong>Sistemas a Medida Córdoba</strong> — Automatización de Ventas y Gestión por WhatsApp y Web</p>
            <p>Desarrollo Full-Stack • Córdoba, Argentina</p>
        </footer>
    </div>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE, wsp=WHATSAPP_NUMERO)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)