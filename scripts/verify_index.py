# -*- coding: utf-8 -*-
"""
Suite de Verificación Exhaustiva para horarios.servicioti.com.uy
Valida integridad de js/data.js, pre-renderizado SEO en index.html,
enrutamiento 100% hacia www.servicioti.com.uy, JSON-LD Schema.org, CNAME y PWA.
"""

import os
import re
import sys
import io
import json

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def run_tests():
    errors = []

    # 1. Verificar archivos esenciales
    required_files = [
        "CNAME", ".nojekyll", "index.html", "manifest.json", "sw.js",
        "robots.txt", "sitemap.xml", "css/styles.css", "js/data.js", "js/app.js",
        "assets/icons/favicon.svg", "assets/icons/icon-192.png", "assets/icons/icon-512.png",
        "assets/icons/og-banner.png"
    ]
    for rf in required_files:
        p = os.path.join(BASE_DIR, rf)
        if not os.path.exists(p) or os.path.getsize(p) == 0:
            errors.append(f"Falta o está vacío el archivo requerido: {rf}")

    # 2. Verificar CNAME
    cname_val = open(os.path.join(BASE_DIR, "CNAME"), encoding="utf-8").read().strip()
    if cname_val != "horarios.servicioti.com.uy":
        errors.append(f"CNAME inválido: {cname_val}")

    # 3. Verificar js/data.js
    raw_data = open(os.path.join(BASE_DIR, "js", "data.js"), encoding="utf-8").read()
    json_str = raw_data.split("window.HORARIOS_DATA = ", 1)[1].rstrip(";\n")
    data = json.loads(json_str)

    if len(data["lineas"]) < 200:
        errors.append(f"Se esperaban al menos 200 líneas (STM urbanas + suburbanas), encontradas: {len(data['lineas'])}")

    emps = {l.get("empresa") for l in data["lineas"]}
    for req_emp in ("COPSA", "CUTCSA", "COETC", "UCOT", "COME", "COPSA Este", "Rutas del Norte"):
        if req_emp not in emps:
            errors.append(f"Falta operador esperado en js/data.js: {req_emp}")

    uids = [l.get("uid") for l in data["lineas"]]
    if len(uids) != len(set(uids)):
        errors.append(f"Se detectaron UIDs duplicados en js/data.js: {len(uids) - len(set(uids))}")

    for l in data["lineas"]:
        if not l["url"].startswith("https://www.servicioti.com.uy/"):
            errors.append(f"Línea {l['uid']} no apunta a www.servicioti.com.uy: {l['url']}")

    # 4. Verificar index.html y JSON-LD
    html_content = open(os.path.join(BASE_DIR, "index.html"), encoding="utf-8").read()
    blogger_links = re.findall(r'href="(https://www\.servicioti\.com\.uy/[^"]+)"', html_content)
    unique_blogger_links = set(blogger_links)

    if len(unique_blogger_links) < 90:
        errors.append(f"Se esperaban >= 90 enlaces únicos a Blogger en index.html, encontrados: {len(unique_blogger_links)}")

    # Verificar que no haya enlaces antiguos /YYYY/MM/ redirigidos por 301
    legacy_redirects_csv = os.path.join(os.path.dirname(BASE_DIR), "servicioti-horarios-manager", "manifests", "redirects_301.csv")
    if os.path.exists(legacy_redirects_csv):
        import csv as _csv
        with open(legacy_redirects_csv, encoding="utf-8-sig", newline="") as _f:
            redirected_paths = {row["from_path"].strip() for row in _csv.DictReader(_f) if row.get("from_path")}
        stale_links = sorted(u for u in unique_blogger_links if any(u.endswith(p) for p in redirected_paths))
        if stale_links:
            errors.append(f"Se encontraron enlaces antiguos sujetos a redirección 301 ({len(stale_links)}): {stale_links[:5]}")

    # Verificar que no haya enlaces rotos a carpetas locales lineas/*.html
    local_schedule_links = re.findall(r'href="lineas/[^"]+"', html_content)
    if local_schedule_links:
        errors.append(f"Se encontraron enlaces locales que retienen tráfico fuera de Blogger: {local_schedule_links[:5]}")

    # 4b. Verificar que llms.txt y llms-full.txt no tengan enlaces /YYYY/MM/ redirigidos por 301
    for llms_fn in ("llms.txt", "llms-full.txt"):
        llms_path = os.path.join(BASE_DIR, llms_fn)
        if os.path.exists(llms_path) and os.path.exists(legacy_redirects_csv):
            llms_txt = open(llms_path, encoding="utf-8").read()
            stale_llms = sorted(p for p in redirected_paths if p in llms_txt)
            if stale_llms:
                errors.append(f"{llms_fn} contiene URLs antiguas redirigidas por 301 ({len(stale_llms)}): {stale_llms[:5]}")

    if "https://buses.servicioti.com.uy/" not in html_content:
        errors.append("index.html no incluye enlace a https://buses.servicioti.com.uy/")

    # Verificar JSON-LD
    ld_match = re.search(r'<script type="application/ld\+json">\s*([\s\S]*?)\s*</script>', html_content)
    if not ld_match:
        errors.append("No se encontró bloque Schema.org JSON-LD en index.html")
    else:
        ld_obj = json.loads(ld_match.group(1))
        graph = ld_obj.get("@graph", [])
        if len(graph) < 3:
            errors.append("El grafo JSON-LD está incompleto")

    if errors:
        print("❌ ERRORES ENCONTRADOS:")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    print("✅ AUDITORÍA COMPLETA SUPERADA CON ÉXITO:")
    print(f"   • Dominio CNAME verificado: {cname_val}")
    print(f"   • Líneas indexadas verificadas: {len(data['lineas'])}")
    print(f"   • Localidades A-Z verificadas: {len(data['localidades'])}")
    print(f"   • Publicaciones de archivo verificadas: {len(data['archivoBlogger'])}")
    print(f"   • Enlaces totales en DOM hacia www.servicioti.com.uy: {len(blogger_links)} ({len(unique_blogger_links)} URLs únicas)")
    print("   • Fuga de tráfico fuera de Blogger: 0% (100% dirigido a www.servicioti.com.uy)")
    print("   • Schema.org JSON-LD y activos PWA verificados.")

if __name__ == "__main__":
    run_tests()
