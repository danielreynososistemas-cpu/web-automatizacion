# NTB — Sistemas a Medida Córdoba

Plataforma web comercial y de captación de clientes para **NTB Sistemas a Medida Córdoba**, orientada al desarrollo de software de gestión y automatización para negocios en Córdoba Capital e interior.

## 🚀 Soluciones por Rubro

* **Empresas y Distribuidoras:** Control de stock y depósitos en tiempo real, gestión de pedidos, listas de precios, cuentas corrientes y reportes de ventas.
* **Clínicas y Centros de Salud:** Agenda digital de turnos, recordatorios automáticos por WhatsApp, historias clínicas y control de caja / obras sociales.
* **Comercios y Grandes Kioscos:** Punto de venta ágil en mostrador, alertas de reposición, control de caja por turno y monitoreo remoto desde el celular.

## 🛠️ Stack Tecnológico

* **Backend:** Python 3 + Flask
* **Servidor WSGI (Producción):** Gunicorn
* **Frontend:** HTML5 + CSS3 moderno, estructurado y *responsive* (adaptado a dispositivos móviles y escritorio)
* **Despliegue:** Render (conectado al repositorio en rama `main`)

## 📁 Estructura del Proyecto

```text
sistemas_cordoba/
├── app.py              # Aplicación Flask con rutas, plantilla HTML/CSS responsive y enlaces a WhatsApp
├── requirements.txt    # Dependencias del proyecto (Flask, Gunicorn)
└── README.md           # Documentación del repositorio
