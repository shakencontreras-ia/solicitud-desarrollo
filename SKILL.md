---
name: solicitud-desarrollo
description: Llena la plantilla "Solicitud de Desarrollo de Producto" a partir de un audio (mp3, m4a, wav, ogg, opus, webm, mp4) o una transcripción/notas de reunión, hace preguntas de seguimiento sobre lo que falta o quedó vago, y entrega el formulario HTML ya llenado (listo para "Descargar en Word"). Úsala cuando el usuario mande un audio, transcript, minuta o notas de una petición de desarrollo, o diga "llena la solicitud", "arma el requerimiento", "pasa esto a la plantilla", "solicitud de desarrollo".
---

# Solicitud de Desarrollo desde audio o transcript

Objetivo: convertir lo que alguien dijo (audio o texto) en la plantilla de solicitud llena, **sin inventar datos**, y
preguntar lo que falta antes de entregar.

Archivos de la skill (rutas relativas a esta carpeta):
- `references/campos.md` — campos, valores válidos y banco de preguntas de seguimiento. **Léelo siempre.**
- `scripts/transcribe.py` — audio → texto (faster-whisper, local).
- `scripts/fill_template.py` — JSON → HTML llenado y lista de faltantes.
- `assets/plantilla.html` — copia de la plantilla. Si el usuario indica otra (p. ej. `Plantilla- Solicitud desarrollo_.html` en su carpeta de trabajo), usa esa con `--template`.

## Flujo

### 1. Obtener el texto
- **Transcript / notas / texto pegado:** úsalo directo. Si viene de Claude Meetings, usa `get_meeting_transcript`.
- **Audio:** ejecuta
  `python "<skill>/scripts/transcribe.py" "<ruta-audio>" --out "<scratchpad>/transcript.txt"`
  - Si falla por `faster_whisper` no instalado, pide permiso al usuario y luego `python -m pip install faster-whisper` (no necesita ffmpeg). La primera vez descarga el modelo (~500 MB con `small`).
  - Por defecto idioma `es` y modelo `small`. Si la calidad es mala, reintenta con `--model medium`.
  - Muestra al usuario 2–3 líneas del inicio de la transcripción para confirmar que es el audio correcto.

### 2. Extraer
Lee `references/campos.md` y arma un JSON con las claves exactas de la plantilla.
- Usa **solo** lo que está en el texto. Si algo se infiere razonablemente (ej. plataforma "App Android" porque dijo "la app del cel en Android"), llénalo pero márcalo como *inferido* en el resumen.
- Radios/checkboxes: usa el texto **exacto** de las opciones listadas en `campos.md`.
- Redacta en tono claro de requerimiento, en tercera persona, conservando cifras, nombres y ejemplos que dijo el hablante. `funcionalidades`: una por línea con prefijo `Imprescindible:` o `Deseable:`.
- Deja vacío (`""` o `[]`) lo que no se mencionó. Nunca rellenes con texto genérico.

### 3. Preguntas de seguimiento
Antes de generar el archivo, evalúa cada campo como **completo**, **vago** o **faltante**.
- Prioridad: (1) obligatorios faltantes, (2) obligatorios vagos (sin cifras, sin quién, sin frecuencia), (3) `exito`, `aceptacion`, `bug_detalle` si es bug, (4) opcionales.
- Haz **máximo 5 preguntas por ronda**, concretas y en lenguaje de negocio, citando lo que se dijo: *"Mencionaste que 'tardan mucho' en cotizar: ¿cuánto tardan hoy y cuánto debería tardar?"*
- Usa `AskUserQuestion` cuando la respuesta sea de opciones (tipo, plataforma, beneficio); para lo abierto, pregunta en texto.
- Muestra primero un resumen breve: ✅ campos llenos, ⚠️ vagos, ❌ faltantes. Luego las preguntas.
- El usuario puede responder "no sé", "sáltalo" o "genéralo así": respétalo y deja el campo vacío (no inventes).
- Haz hasta 2 rondas; después genera aunque falten opcionales.

### 4. Generar
Guarda el JSON en el scratchpad y ejecuta:
`python "<skill>/scripts/fill_template.py" "<scratchpad>/solicitud.json" --out "<carpeta-de-trabajo>/Solicitud - <titulo>.html"`
- El script valida claves y opciones, y lista obligatorios faltantes. Si reporta un valor inválido, corrígelo y vuelve a ejecutarlo.
- Guarda también el JSON junto al HTML (`--json-copy`) para poder retomarlo.

### 5. Entregar
- Ruta absoluta del HTML. Indica: ábrelo en el navegador, revisa y usa **Descargar en Word** para enviarlo al Product Owner.
- Lista de lo que quedó pendiente o inferido.
- Ofrece una ronda más de preguntas si quedan obligatorios vacíos.

## Reglas
- No inventes nombres, cifras, fechas, correos ni áreas.
- Si el audio/transcript tiene varias solicitudes distintas, pregunta si hacer una por solicitud.
- Si el transcript tiene datos sensibles (credenciales, datos personales de ciudadanos), no los copies a la solicitud; avísalo.
- Responde en español.
