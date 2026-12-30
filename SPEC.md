# 📦 Horarios ServicioTI - Índice Maestro Inteligente de Transporte (`horarios.servicioti.com.uy`)

> **Proyecto Antigravity** | Generado: 17/10/2026 | Dominio: `horarios.servicioti.com.uy`

---

## 🏷️ Categoría
Transporte / SEO Hub / Progressive Web App (PWA) / Blogger Traffic Funnel

## 📋 Descripción
Aplicación web profesional e índice maestro interactivo alojado en `horarios.servicioti.com.uy` (GitHub Pages) que indexa el 100% de los horarios de ómnibus **urbanos STM de Montevideo (`112` líneas)** y suburbanos/departamentales/interdepartamentales (`COPSA`, `CUTCSA`, `COPSA Este`, `COETC`, `UCOT`, `COME` y `Rutas del Norte`, **`210` entradas** y **`36.300` salidas registradas**). Todo el tráfico de consulta horaria se redirige a las páginas canónicas `/p/...` de Blogger (`www.servicioti.com.uy`), usando fallback temporal a la guía de empresa mientras se completa el despliegue por lotes.

## 🛠️ Tecnologías
- HTML5 Semántico Pre-Renderizado (Static SEO SSR)
- CSS3 (Swiss-Transit Design System, Dark/Light Mode)
- JavaScript Vanilla (ES6+, Radar en Vivo UTC-3, Planificador Origen-Destino, Web Speech API)
- Schema.org JSON-LD (`WebSite`, `CollectionPage`, `ItemList` x 210 `BusTrip`, `FAQPage`)
- PWA (`manifest.json`, Service Worker `sw.js`)
- Python 3 (Compiladores `build_index_data.py`, `build_html.py`, `verify_index.py`)

## ✅ Estado
**✅ Verano 2026–2027 integrado con STM Urbano completo (`210` líneas, `13` guías maestras, `176` localidades/barrios, `36.300` salidas, `sw.js v1.2.2`, `content-visibility: auto` en tarjetas fuera de pantalla, `0` barrios sin tilde)**
`scripts/build_index_data.py` carga dinámicamente todas las líneas con `seasonStatus == "verified"` desde `servicioti-horarios-manager/data/seasons/verano-2026-2027/{rutas-del-norte,cutcsa,coetc,ucot,come}/` y resuelve URLs canónicas desde `registry/pages_registry.json` (fallback seguro a la guía de empresa). `scripts/build_html.py` regenera `index.html`, `llms.txt` y `sitemap.xml`.

## 📁 Archivos Clave
`index.html`, `CNAME`, `js/data.js`, `js/app.js`, `css/styles.css`, `scripts/build_index_data.py`, `scripts/build_html.py`, `scripts/verify_index.py`

## 🗺️ Ruta Local
```
C:\Users\Andrés\.gemini\antigravity\scratch\horarios_servicioti\
```
