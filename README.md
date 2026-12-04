# solicitud-desarrollo — Skill para Claude

Llena la plantilla **Solicitud de Desarrollo de Producto** de tres formas:

| Modo | Qué haces | Qué hace Claude |
|---|---|---|
| **Entrevista** | Escribes `/solicitud-desarrollo` (o "quiero hacer una solicitud de desarrollo") | Te pregunta paso a paso hasta completar la plantilla |
| **Audio** | Le pasas la ruta de una grabación (`.m4a`, `.mp3`, `.wav`, `.ogg`/`.opus` de WhatsApp…) | La transcribe, llena lo que pueda y te pregunta lo que falta |
| **Transcript / notas** | Pegas el texto de la reunión o tus notas | Llena lo que pueda y te pregunta lo que falta |

Al final genera `Solicitud - <título>.html` ya llenado: ábrelo en el navegador, revísalo y usa **Descargar en Word** para enviarlo al Product Owner.

---

## Instalación en Claude Code (recomendado: soporta audio)

**Windows (PowerShell):**
```powershell
git clone https://github.com/shakencontreras-ia/solicitud-desarrollo "$env:USERPROFILE\.claude\skills\solicitud-desarrollo"
```
**Mac / Linux:**
```bash
git clone https://github.com/shakencontreras-ia/solicitud-desarrollo ~/.claude/skills/solicitud-desarrollo
```
Cierra y vuelve a abrir Claude Code. Para actualizar más adelante: `git pull` dentro de esa carpeta.

**Para audio** (una sola vez, requiere Python 3.9+):
```
python -m pip install faster-whisper
```
La transcripción es local (el audio no sale de tu computadora). La primera vez descarga el modelo (~500 MB).

## Instalación en claude.ai (web / escritorio)
1. Descarga `solicitud-desarrollo.zip` desde [Releases](https://github.com/shakencontreras-ia/solicitud-desarrollo/releases) (o *Code → Download ZIP*).
2. En Claude: **Configuración → Capacidades → Skills → Subir skill** y elige el zip.
3. Úsala en modo **entrevista** o pegando el **transcript**. El modo audio puede no funcionar ahí; si tienes un audio, transcríbelo antes o usa Claude Code.

---

## Estructura
| Archivo | Para qué |
|---|---|
| `SKILL.md` | Instrucciones de la skill |
| `references/campos.md` | Campos, opciones válidas y banco de preguntas |
| `scripts/transcribe.py` | Audio → texto (faster-whisper, local) |
| `scripts/fill_template.py` | JSON → HTML llenado; valida opciones y obligatorios |
| `assets/plantilla.html` | Plantilla base |
