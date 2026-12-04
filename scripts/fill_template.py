"""Genera una copia de la plantilla de Solicitud de Desarrollo ya llenada.

Uso: python fill_template.py datos.json --out "Solicitud - X.html" [--template plantilla.html] [--json-copy]

Valida claves y opciones contra la plantilla, inyecta los datos para que se
carguen al abrir el HTML, e imprime los obligatorios que siguen vacíos.
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_TEMPLATE = HERE.parent / "assets" / "plantilla.html"
HOOK = "try { const s = localStorage.getItem(KEY); if (s) restore(JSON.parse(s)); } catch(e){}"

REQUIRED = {
    "titulo": "Nombre de la solicitud", "solicitante": "Solicitante", "area": "Área / Departamento",
    "tipo": "Tipo de solicitud", "sistema": "Producto, sistema o aplicación",
    "problema": "¿Cuál es el problema u oportunidad?", "afectados": "¿A quién afecta y con qué frecuencia?",
    "impacto": "¿Qué pasa si no se hace?", "objetivo": "¿Qué esperas lograr?",
    "funcionalidades": "¿Qué debe permitir hacer la solución?",
}


def schema(html: str):
    """Lee de la plantilla los nombres de campo y las opciones de radios/checkboxes."""
    fields, options, multi = set(), {}, set()
    for tag in re.findall(r"<(?:input|textarea|select)\b[^>]*>", html):
        name = re.search(r'name="([^"]+)"', tag)
        if not name:
            continue
        n = name.group(1)
        fields.add(n)
        typ = re.search(r'type="([^"]+)"', tag)
        if typ and typ.group(1) in ("radio", "checkbox"):
            val = re.search(r'value="([^"]*)"', tag)
            options.setdefault(n, []).append(val.group(1) if val else "")
            if typ.group(1) == "checkbox":
                multi.add(n)
    return fields, options, multi


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("data")
    ap.add_argument("--out", required=True)
    ap.add_argument("--template", default=str(DEFAULT_TEMPLATE))
    ap.add_argument("--json-copy", action="store_true", help="Guarda también el JSON junto al HTML")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

    html = Path(args.template).read_text(encoding="utf-8")
    if html.count(HOOK) != 1:
        print("ERROR: la plantilla cambió; no encuentro el punto de carga de datos.", file=sys.stderr)
        return 1
    data = json.loads(Path(args.data).read_text(encoding="utf-8"))
    fields, options, multi = schema(html)

    errors = []
    for k, v in data.items():
        if k not in fields:
            errors.append(f"Clave desconocida: '{k}'")
        elif k in multi:
            if isinstance(v, str):
                v = [v] if v else []
                data[k] = v
            for item in v:
                if item not in options[k]:
                    errors.append(f"'{k}': opción inválida '{item}'. Válidas: {options[k]}")
        elif k in options and v and v not in options[k]:
            errors.append(f"'{k}': opción inválida '{v}'. Válidas: {options[k]}")
        elif not isinstance(v, str):
            errors.append(f"'{k}' debe ser texto")
    if errors:
        print("ERRORES:\n- " + "\n- ".join(errors), file=sys.stderr)
        return 1

    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = html.replace(HOOK, f"restore({payload});", 1)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    if args.json_copy:
        out.with_suffix(".json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    missing = [label for k, label in REQUIRED.items() if not data.get(k)]
    print(f"HTML generado: {out.resolve()}")
    print(f"Obligatorios llenos: {len(REQUIRED) - len(missing)}/{len(REQUIRED)}")
    if missing:
        print("Faltan:\n- " + "\n- ".join(missing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
