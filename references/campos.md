# Campos de la plantilla

`*` = obligatorio (la plantilla tiene 10). Tipo: `texto` (una línea), `largo` (párrafo), `radio` (un valor), `multi` (lista).

## 1. Información general
| Clave | Tipo | Campo | Qué buscar en el audio |
|---|---|---|---|
| `titulo`* | texto | Nombre de la solicitud | Nombre corto y descriptivo. Puedes proponerlo tú a partir del tema (márcalo inferido). Ej.: "Cotizador en línea para vendedores" |
| `solicitante`* | texto | Solicitante | Quién pide. No asumas que el hablante es el solicitante. |
| `area`* | texto | Área / Departamento | |
| `correo` | texto | Correo de contacto | Solo si se dice explícitamente. |
| `fecha` | texto | Fecha de solicitud (AAAA-MM-DD) | Si se omite, la plantilla pone la fecha de hoy. |
| `tipo`* | radio | Tipo de solicitud | Ver opciones. |
| `tipo_otro` | texto | Si es "Otro", cuál | |

`tipo` — opciones exactas:
- Nuevo producto o aplicación
- Nueva funcionalidad
- Mejora a funcionalidad existente
- Corrección de error (bug)
- Integración con otro sistema
- Reporte o explotación de datos
- Requisito regulatorio o de seguridad
- Otro

## 2. Producto o sistema
| Clave | Tipo | Campo |
|---|---|---|
| `sistema`* | texto | Producto, sistema o aplicación |
| `modulo` | texto | Módulo, pantalla o flujo específico |
| `plataforma` | multi | Plataforma |
| `bug_detalle` | largo | Solo si es bug: pasos para reproducir, qué pasa hoy, qué debería pasar, desde cuándo, a cuántos usuarios afecta |

`plataforma` — opciones exactas: Web (escritorio) · Web responsive / móvil · App iOS · App Android · API o servicio · Backoffice / administración · Proceso automático (batch) · Motor IA · No lo sé

## 3. Problema y necesidad
| Clave | Tipo | Campo |
|---|---|---|
| `problema`* | largo | ¿Cuál es el problema u oportunidad? |
| `afectados`* | largo | ¿A quién afecta y con qué frecuencia? |
| `workaround` | largo | ¿Cómo lo resuelven hoy? |
| `impacto`* | largo | ¿Qué pasa si no se hace? (dinero, horas, riesgo, clientes, multas) |
| `idea` | largo | Idea de solución (opcional) |

## 4. Resultado esperado
| Clave | Tipo | Campo |
|---|---|---|
| `objetivo`* | largo | ¿Qué esperas lograr? |
| `exito` | largo | ¿Cómo sabremos que funcionó? (valor actual → esperado, plazo) |
| `beneficio` | multi | Beneficio principal |
| `alineacion` | largo | Objetivo o estrategia relacionada (OKR, iniciativa, auditoría) |

`beneficio` — opciones exactas: Aumento de ingresos · Reducción de costos u horas de trabajo · Mejor experiencia de cliente o usuario · Reducción de riesgo o cumplimiento · Eficiencia operativa / automatización

## 5. Requisitos y aceptación
| Clave | Tipo | Campo |
|---|---|---|
| `funcionalidades`* | largo | Qué debe permitir hacer. Una por línea: `Imprescindible: ...` / `Deseable: ...` |
| `aceptacion` | largo | Qué tendrías que ver para darlo por terminado (pruebas concretas) |
| `supuestos` | largo | Lo que se da por hecho |
| `involucrados` | largo | Áreas o personas que deben participar o validar |

## Ejemplo de JSON
```json
{
  "titulo": "Cotizador en línea para vendedores",
  "solicitante": "María López",
  "area": "Ventas",
  "correo": "",
  "fecha": "",
  "tipo": "Nueva funcionalidad",
  "tipo_otro": "",
  "sistema": "CRM",
  "modulo": "Oportunidades",
  "plataforma": ["Web (escritorio)"],
  "bug_detalle": "",
  "problema": "Los vendedores tardan 3 días en generar una cotización porque los precios están en 4 hojas de Excel.",
  "afectados": "...",
  "workaround": "...",
  "impacto": "...",
  "idea": "",
  "objetivo": "...",
  "exito": "",
  "beneficio": ["Eficiencia operativa / automatización"],
  "alineacion": "",
  "funcionalidades": "Imprescindible: buscar clientes por nombre o NIT\nDeseable: enviar la cotización por WhatsApp",
  "aceptacion": "",
  "supuestos": "",
  "involucrados": ""
}
```

## Banco de preguntas de seguimiento
Adáptalas citando lo que dijo la persona. Una pregunta por idea.

- **solicitante / area:** ¿Quién queda como solicitante formal y de qué área? ¿Algún correo de contacto?
- **tipo:** ¿Es algo nuevo, una mejora de algo que ya existe o un error que hay que corregir?
- **sistema / modulo:** ¿En qué sistema o pantalla pasa esto exactamente?
- **plataforma:** ¿Lo usan desde computadora, celular, app, o es un proceso interno sin pantalla?
- **bug_detalle:** ¿Qué pasos lo reproducen? ¿Qué ocurre y qué debería ocurrir? ¿Desde cuándo y a cuántos usuarios afecta?
- **problema (vago):** ¿Puedes darme un ejemplo concreto de la última vez que pasó?
- **afectados:** ¿Quiénes lo sufren (rol, cuántas personas) y cada cuánto (diario, semanal, por trámite)?
- **workaround:** ¿Cómo lo están resolviendo hoy mientras tanto?
- **impacto:** Si no se hace, ¿qué se pierde: horas, dinero, riesgo legal, quejas de ciudadanos/clientes? ¿Hay una cifra aproximada o una fecha límite?
- **objetivo:** En una frase, ¿cómo se ve el problema resuelto?
- **exito:** ¿Qué número cambiaría? ¿Cuánto es hoy, cuánto debería ser y en qué plazo?
- **beneficio:** ¿El beneficio principal es ahorrar tiempo/costos, mejorar la experiencia, reducir riesgo o generar ingresos?
- **alineacion:** ¿Responde a algún objetivo institucional, plan, OKR o auditoría?
- **funcionalidades:** De lo que mencionaste, ¿qué es imprescindible para la primera versión y qué puede esperar?
- **aceptacion:** ¿Qué prueba harías tú para decir "esto ya funciona"?
- **supuestos:** ¿Hay algo que estés dando por hecho (datos disponibles, accesos, otro sistema listo)?
- **involucrados:** ¿Quién más tiene que opinar, probar o aprobar (Legal, Seguridad, Finanzas, jefaturas)?
