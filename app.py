import os
from flask import Flask, render_template_string

app = Flask(__name__)

# Número de WhatsApp comercial (549 + código de área + número)
WHATSAPP_NUMERO = "5493512412225"

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NTB | Sistemas a Medida Córdoba — Automatización Web y WhatsApp</title>
    <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230f172a'/%3E%3Ctext x='50%25' y='56%25' dominant-baseline='middle' text-anchor='middle' fill='%2338bdf8' font-family='Arial,sans-serif' font-size='24' font-weight='bold'%3ENTB%3C/text%3E%3C/svg%3E">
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
            gap: 12px;
        }
        .brand {
            font-size: 1.3rem;
            font-weight: 800;
            color: var(--text);
            letter-spacing: -0.5px;
        }
        .brand .ntb {
            background: var(--accent);
            color: var(--bg);
            padding: 2px 8px;
            border-radius: 6px;
            margin-right: 6px;
        }
        .brand span.city {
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
            border: none;
            cursor: pointer;
            font-size: 0.98rem;
            transition: all 0.2s ease;
            text-align: center;
        }
        .btn-wsp:hover {
            background-color: var(--primary-hover);
            color: #ffffff;
            transform: translateY(-1px);
        }
        .btn-outline {
            display: block;
            margin-top: 18px;
            padding: 10px 16px;
            border: 1px solid var(--accent);
            color: var(--accent);
            text-decoration: none;
            border-radius: 8px;
            font-weight: 600;
            font-size: 0.9rem;
            text-align: center;
            transition: all 0.2s ease;
        }
        .btn-outline:hover {
            background: var(--accent);
            color: var(--bg);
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
            display: flex;
            flex-direction: column;
            justify-content: space-between;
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
        .quick-box {
            background: var(--card);
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 32px 24px;
            margin: 35px 0 25px;
        }
        .quick-box h2 {
            font-size: 1.55rem;
            margin-bottom: 8px;
            text-align: center;
        }
        .quick-box > p {
            color: var(--muted);
            text-align: center;
            margin-bottom: 24px;
        }
        .quick-form {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 16px;
            align-items: end;
        }
        .field {
            display: flex;
            flex-direction: column;
            gap: 6px;
        }
        .field label {
            font-size: 0.88rem;
            color: var(--muted);
            font-weight: 600;
        }
        .field select,
        .field input {
            background: var(--bg);
            border: 1px solid var(--border);
            color: var(--text);
            padding: 11px 12px;
            border-radius: 8px;
            font-size: 0.95rem;
        }
        .cta-box {
            background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
            border: 1px solid var(--accent);
            border-radius: 14px;
            padding: 40px 25px;
            text-align: center;
            margin: 25px 0 50px;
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
        .float-wsp {
            position: fixed;
            bottom: 22px;
            right: 22px;
            background-color: var(--primary);
            color: #052e16;
            font-weight: 700;
            padding: 14px 20px;
            border-radius: 50px;
            text-decoration: none;
            box-shadow: 0 4px 14px rgba(0, 0, 0, 0.4);
            z-index: 999;
            transition: transform 0.2s;
        }
        .float-wsp:hover {
            transform: scale(1.05);
            background-color: var(--primary-hover);
            color: #fff;
        }
        footer {
            border-top: 1px solid var(--border);
            padding: 25px 0 80px;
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
            <div class="brand"><span class="ntb">NTB</span> Sistemas a Medida <span class="city">Córdoba</span></div>
            <a class="btn-wsp" href="https://wa.me/{{ wsp }}?text=Hola%20Daniel%2C%20quisiera%20consultar%20por%20un%20sistema%20a%20medida" target="_blank">
                Consultar por WhatsApp
            </a>
        </header>

        <section class="hero">
            <div class="badge">Córdoba Capital, Interior y atención remota</div>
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
                    <div>
                        <h3>Empresas y Distribuidoras</h3>
                        <p>Centralizá pedidos, stock y seguimiento operativo en tiempo real.</p>
                        <ul>
                            <li>Toma de pedidos y consultas por WhatsApp</li>
                            <li>Panel web de control, stock y cuentas corrientes</li>
                            <li>Menos errores y menos planillas sueltas</li>
                        </ul>
                    </div>
                    <a class="btn-outline" href="https://wa.me/{{ wsp }}?text=Hola%2C%20tengo%20una%20empresa%2Fdistribuidora%20y%20quiero%20consultar%20por%20un%20sistema" target="_blank">
                        Consultar para Empresas
                    </a>
                </div>

                <div class="card">
                    <div>
                        <h3>Centros de Salud y Clínicas</h3>
                        <p>Ordená la agenda de profesionales y reducí las ausencias de pacientes.</p>
                        <ul>
                            <li>Turnero web simple y accesible</li>
                            <li>Confirmación y recordatorios por WhatsApp</li>
                            <li>Panel ágil para recepción y caja</li>
                        </ul>
                    </div>
                    <a class="btn-outline" href="https://wa.me/{{ wsp }}?text=Hola%2C%20tengo%20un%20centro%20de%20salud%2Fcl%C3%ADnica%20y%20quiero%20consultar%20por%20el%20turnero" target="_blank">
                        Consultar para Clínicas
                    </a>
                </div>

                <div class="card">
                    <div>
                        <h3>Comercios y Grandes Kioscos</h3>
                        <p>Herramientas prácticas para vender más rápido y controlar la diaria.</p>
                        <ul>
                            <li>Punto de venta ágil y catálogo por WhatsApp</li>
                            <li>Control de caja por turno, stock y fiado</li>
                            <li>Monitoreo remoto desde celular o PC</li>
                        </ul>
                    </div>
                    <a class="btn-outline" href="https://wa.me/{{ wsp }}?text=Hola%2C%20tengo%20un%20comercio%2Fkiosco%20y%20quiero%20consultar%20por%20un%20sistema" target="_blank">
                        Consultar para Comercios
                    </a>
                </div>
            </div>
        </section>

        <section class="section">
            <h2 class="section-title">Cómo trabajamos</h2>
            <p class="section-sub">Un proceso claro, directo y con acompañamiento real.</p>
            
            <div class="steps">
                <div class="card">
                    <div>
                        <div class="step-num">1</div>
                        <h3>Relevamos tu necesidad</h3>
                        <p>Charlamos 15 minutos para detectar dónde hoy perdés tiempo, mensajes o ventas.</p>
                    </div>
                </div>
                <div class="card">
                    <div>
                        <div class="step-num">2</div>
                        <h3>Armamos tu sistema</h3>
                        <p>Construimos la web y la integración con WhatsApp adaptadas exactamente a tu forma de trabajar.</p>
                    </div>
                </div>
                <div class="card">
                    <div>
                        <div class="step-num">3</div>
                        <h3>Salís operando</h3>
                        <p>Lo probás en funcionamiento real, ajustamos detalles y contás con soporte técnico directo.</p>
                    </div>
                </div>
            </div>
        </section>

        <section class="quick-box">
            <h2>Armá tu consulta en 15 segundos</h2>
            <p>Elegí tu rubro y qué querés resolver; te preparamos el mensaje directo para WhatsApp.</p>
            <form class="quick-form" id="wspForm">
                <div class="field">
                    <label for="rubro">Rubro</label>
                    <select id="rubro">
                        <option value="Empresa o Distribuidora">Empresa o Distribuidora</option>
                        <option value="Clínica o Centro de Salud">Clínica o Centro de Salud</option>
                        <option value="Comercio o Gran Kiosco">Comercio o Gran Kiosco</option>
                    </select>
                </div>
                <div class="field">
                    <label for="objetivo">Prioridad principal</label>
                    <select id="objetivo">
                        <option value="automatizar pedidos y atención por WhatsApp">Pedidos y atención por WhatsApp</option>
                        <option value="ordenar turnos y recordatorios">Turnos y recordatorios</option>
                        <option value="controlar stock, caja y ventas">Control de stock, caja y ventas</option>
                    </select>
                </div>
                <div class="field">
                    <label for="nombre">Tu nombre o negocio (opcional)</label>
                    <input type="text" id="nombre" placeholder="Ej: Distribuidora Sur">
                </div>
                <div class="field">
                    <button type="submit" class="btn-wsp">Abrir en WhatsApp</button>
                </div>
            </form>
        </section>

        <div class="cta-box">
            <h2>¿Querés ver cómo quedaría en tu negocio?</h2>
            <p>Escribinos por WhatsApp, contanos qué rubro tenés y te mostramos una demostración práctica sin compromiso.</p>
            <a class="btn-wsp" href="https://wa.me/{{ wsp }}?text=Hola%20Daniel%2C%20te%20escribo%20desde%20la%20web%20de%20NTB%20Sistemas%20a%20Medida%20C%C3%B3rdoba" target="_blank">
                Hablar ahora por WhatsApp
            </a>
        </div>

        <footer>
            <p><strong>NTB — Sistemas a Medida Córdoba</strong> — Automatización de Ventas y Gestión por WhatsApp y Web</p>
            <p>Desarrollo Full-Stack • Córdoba, Argentina</p>
        </footer>
    </div>

    <a class="float-wsp" href="https://wa.me/{{ wsp }}?text=Hola%20Daniel%2C%20vengo%20de%20la%20web%20de%20NTB%20Sistemas%20y%20quiero%20hacer%20una%20consulta" target="_blank">
        💬 WhatsApp
    </a>

    <script>
        document.getElementById("wspForm").addEventListener("submit", function (e) {
            e.preventDefault();
            const rubro = document.getElementById("rubro").value;
            const objetivo = document.getElementById("objetivo").value;
            const nombre = document.getElementById("nombre").value.trim();
            const origen = nombre ? ` (${nombre})` : "";
            const texto = `Hola Daniel, soy de ${rubro}${origen} y me gustaría consultar para ${objetivo}.`;
            const url = `https://wa.me/{{ wsp }}?text=${encodeURIComponent(texto)}`;
            window.open(url, "_blank", "noopener,noreferrer");
        });
    </script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE, wsp=WHATSAPP_NUMERO)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
