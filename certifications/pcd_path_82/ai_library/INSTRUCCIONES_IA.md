# Guía paso a paso para alimentar una IA (archivo por archivo)

Esta biblioteca está organizada en `by_path/path_82/` siguiendo el orden del temario oficial:

- `by_path/path_82/INDEX.md`: mapa completo de módulos y submódulos.
- `by_path/path_82/<NN_modulo>/00_FULL_MODULE.md`: archivo único por módulo completo (ideal cuando la IA limita la cantidad de adjuntos o quieres procesar un curso entero en 1 turno).
- `by_path/path_82/<NN_modulo>/<NN_submodulo>.md`: archivo individual por lección, video, laboratorio o quiz (ideal para cargar uno por uno sin saturar la ventana de contexto).
- `study_corpus.md` / `study_corpus.jsonl`: corpus plano completo (útil solo para herramientas RAG o chats con contexto muy grande).

## Flujo recomendado para alimentar archivos uno en uno

Sigue este orden dentro de una misma conversación con tu IA (ChatGPT, Claude, Gemini, NotebookLM):

1. **Paso 1 (Mapa inicial):** Adjunta `by_path/path_82/INDEX.md` y dile a la IA cuál es el objetivo final (por ejemplo, estudiar el path o crear una presentación por módulos). Pídele que confirme el plan y espere los archivos siguientes sin inventar contenido.
2. **Paso 2 (Carga secuencial):**
   - **Opción A (por módulo):** Sube `00_FULL_MODULE.md` de un módulo a la vez (`01_...`, luego `02_...`, etc.).
   - **Opción B (por submódulo, archivo por archivo):** Sube los `.md` individuales de ese módulo en orden (`01_...`, `02_...`).
3. **Paso 3 (Memoria acumulada entre archivos):** Después de cada archivo, pide a la IA que genere un resumen breve acumulado con conceptos clave, servicios de Google Cloud y citas (`URL` y `&t=Xs` para videos). Así no pierdes precisión cuando el chat crece.
4. **Paso 4 (Entregable final):** Una vez procesados los archivos del módulo (o todos los módulos), pide la presentación, guía o banco de preguntas usando únicamente los resúmenes verificados y los archivos adjuntos.

## Plantilla 1: Iniciar el chat con `INDEX.md`

```text
Te adjunto el índice oficial del path (`INDEX.md`). Vamos a procesar el material archivo por archivo en orden.
Reglas estrictas:
1. Usa exclusivamente la información de los archivos que te vaya adjuntando.
2. Cita siempre la URL fuente y, en videos, el minuto/segundo exacto (`&t=Xs`).
3. Si algo no aparece en los archivos entregados todavía, indícalo como "no cubierto aún".
4. Explica en español, conservando los nombres oficiales de servicios y conceptos de Google Cloud en inglés.
Confirma que entendiste estas reglas y espera el primer módulo o submódulo.
```

## Plantilla 2: Cargar cada archivo uno en uno

```text
Te adjunto el siguiente archivo del temario: [NOMBRE DEL ARCHIVO].
Extrae y organiza:
1. Resumen estructurado de conceptos clave y arquitectura en Google Cloud.
2. Servicios, comandos, límites o casos de uso mencionados literalmente.
3. Citas verificables (URL exacta y `&t=Xs` si es video).
4. Actualiza la "Memoria acumulada del módulo" en máximo 10 viñetas para usarla en el siguiente archivo.
```

## Plantilla 3: Generar presentaciones (guion de diapositivas)

Úsala al terminar un submódulo, un `00_FULL_MODULE.md` o varios módulos:

```text
Con base exclusiva en los archivos cargados hasta ahora, genera una presentación de [N] diapositivas sobre [NOMBRE DEL MÓDULO].
Para cada diapositiva entrega:
- Título claro y objetivo de aprendizaje.
- 3 a 5 viñetas concisas (sin texto de relleno).
- Diagrama sugerido (en formato Mermaid o esquema visual simple) si aplica arquitectura o flujo.
- Notas del orador en español (2 a 4 oraciones claras, manteniendo términos técnicos en inglés).
- Fuentes exactas al pie de la diapositiva (URL y `&t=Xs` para videos).
Al final, agrega 3 preguntas tipo certificación Professional Data Engineer con la respuesta correcta y explicación basada en el material.
```

## Plantilla 4: Tutoría y repaso de certificación

```text
Eres mi tutor para Google Cloud Professional Data Engineer. Responde usando exclusivamente el material adjunto.
Distingue información literal, interpretación y dudas. No inventes citas ni estadísticas.
Prepara preguntas de opción múltiple de dificultad de examen explicando cada alternativa y citando URL y segundo del video.
```

## Advertencias de precisión

- Las transcripciones automáticas (`transcript.json` o `transcript_hq.json`) pueden contener errores de reconocimiento de nombres propios o comandos.
- Los archivos marcados `partial` o `verified_full_coverage: false` indican que la plataforma no expuso todo el contenido sin iniciar una evaluación o laboratorio.
- Antes de compartir o publicar presentaciones derivadas, verifica cifras, cuotas y arquitectura contra la fuente oficial enlazada.
