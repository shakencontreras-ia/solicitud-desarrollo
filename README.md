# solicitud-desarrollo — Skill para Claude Code

Convierte un **audio** o una **transcripción/notas de reunión** en la plantilla *Solicitud de Desarrollo de Producto* ya llenada, haciendo **preguntas de seguimiento** sobre lo que falta o quedó vago.

## Instalación
```bash
git clone https://github.com/shakencontreras-ia/solicitud-desarrollo ~/.claude/skills/solicitud-desarrollo
```
Reinicia Claude Code. Para audio (opcional): `python -m pip install faster-whisper`.

## Uso
- `/solicitud-desarrollo` y pega el transcript, o
- "llena la solicitud con este audio: C:\ruta\reunion.m4a"

Flujo: transcribe → extrae campos sin inventar → muestra ✅/⚠️/❌ → hasta 2 rondas de preguntas → genera `Solicitud - <título>.html` (+ `.json`). Ábrelo y usa **Descargar en Word**.

## Estructura
| Archivo | Para qué |
|---|---|
| `SKILL.md` | Instrucciones de la skill |
| `references/campos.md` | Campos, opciones válidas y banco de preguntas |
| `scripts/transcribe.py` | Audio → texto (faster-whisper, local) |
| `scripts/fill_template.py` | JSON → HTML llenado, valida opciones y obligatorios |
| `assets/plantilla.html` | Plantilla base |
