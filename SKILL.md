---
name: solicitud-desarrollo
description: Llena la plantilla "Solicitud de Desarrollo de Producto" a partir de un audio (mp3, m4a, wav, ogg, opus, webm, mp4), una transcripción/notas de reunión, o entrevistando al usuario por chat paso a paso; hace preguntas de seguimiento sobre lo que falta o quedó vago, y entrega el formulario HTML ya llenado (listo para "Descargar en Word"). Úsala cuando el usuario mande un audio, transcript, minuta o notas de una petición de desarrollo, o diga "llena la solicitud", "arma el requerimiento", "pasa esto a la plantilla", "solicitud de desarrollo", "quiero pedir un desarrollo", "necesito una nueva funcionalidad", o invoque /solicitud-desarrollo sin adjuntar nada (modo entrevista).
---

# Solicitud de Desarrollo: audio, transcript o entrevista

Objetivo: convertir lo que alguien dijo (audio o texto) en la plantilla de solicitud llena, **sin inventar datos**, y
preguntar lo que falta antes de entregar.

Archivos de la skill (rutas relativas a esta carpeta):
- `references/campos.md` — campos, valores válidos y banco de preguntas de seguimiento. **Léelo siempre.**
- `scripts/transcribe.py` — audio → texto (faster-whisper, local).
- `scripts/fill_template.py` — JSON → HTML llenado y lista de faltantes.
- `assets/plantilla.html` — copia de la plantilla. Si el usuario indica otra (p. ej. `Plantilla- Solicitud desarrollo_.html` en su carpeta de trabajo), usa esa con `--template`.

## Flujo

### 0. Elegir modo
- Mandó **audio** → paso 1 (audio). Mandó **texto/transcript/notas** → paso 1 (texto).
- No mandó nada, o dice "quiero hacer una solicitud" → **modo entrevista** (abajo).
- Si no está claro, pregunta: "¿Tienes un audio o notas, o prefieres que te vaya preguntando?"

### Modo entrevista (el usuario escribe y tú preguntas)
Para personas que no tienen grabación: arma la solicitud conversando.
1. Saluda en una línea y explica: "Te haré unas preguntas cortas (unos 10 minutos). Puedes responder 'no sé' o 'sáltala'."
2. Empieza abierto: **"Cuéntame con tus palabras qué necesitas y por qué."** Extrae todo lo posible de esa respuesta (como en el paso 2) antes de seguir; no preguntes lo que ya respondió.
3. Recorre las secciones en orden (1 → 5) solo con lo que falta, usando el banco de preguntas de `campos.md`:
   - 1–3 preguntas por mensaje, agrupadas por tema; nunca un cuestionario de 20 campos de golpe.
   - Opciones cerradas (tipo, plataforma, beneficio) con `AskUserQuestion`.
   - Si la respuesta es vaga, repregunta una vez pidiendo un ejemplo o una cifra; si sigue vaga, avanza.
   - Si el tipo es "Corrección de error (bug)", pregunta `bug_detalle` (pasos, qué pasa, qué debería pasar, desde cuándo, a cuántos afecta).
4. Cada 2 secciones muestra un mini-resumen ("Hasta ahora tengo: …") para que corrija.
5. Al terminar, muestra el resumen ✅/⚠️/❌ y salta al paso 4 (Generar). En este modo no aplica el límite de 2 rondas del paso 3.
6. El usuario puede mezclar: si a mitad de la entrevista manda un audio o notas, procésalo y sigue preguntando solo lo que falte.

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

## Notas para cualquier usuario del equipo
- `<skill>` es la carpeta donde está este `SKILL.md`; `<scratchpad>` es una carpeta temporal; `<carpeta-de-trabajo>` es la carpeta actual del usuario.
- Si `python` no existe, prueba `py` (Windows) o `python3`.
- Para notas de voz de WhatsApp (`.opus`/`.ogg`) funciona igual.

## Reglas
- No inventes nombres, cifras, fechas, correos ni áreas.
- Si el audio/transcript tiene varias solicitudes distintas, pregunta si hacer una por solicitud.
- Si el transcript tiene datos sensibles (credenciales, datos personales de ciudadanos), no los copies a la solicitud; avísalo.
- Responde en español.
