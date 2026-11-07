# Path 16 — Recuperación selectiva de SVG y auditoría de 20 lecciones

Base: código publicado hasta `eec2f7d`, después de la reparación rápida de capturas.

## Hallazgo confirmado en los 13 `lesson_blocks.json`

Todos los 11 fallos de imágenes coinciden en cantidad y tipo de archivo con recursos `.svg` de tres lecciones: `592749` (3), `592752` (5), `592755` (3). El extractor permitía PNG, JPG, WebP y GIF pero no `image/svg+xml`. Eso explica de manera convincente los 11 fallos, aunque el servidor debe responder correctamente al ejecutar la recuperación.

## Instalación

```powershell
cd C:\my_drive\Portafolio\google_skills_pde_extractor
git status
git pull --ff-only origin main
git am "$env:USERPROFILE\Downloads\GoogleSkills_PATH16_SVG_Y_AUDITORIA_20_LECCIONES_20261107_git_am.patch"
```

## Solo recuperar SVG públicos (sin abrir navegador)

```powershell
.\REPARAR_SVG_RISE_PATH16_WINDOWS.bat
```

Opcional, vista previa de 11 candidatos:

```powershell
.\.venv\Scripts\python.exe reparar_svg_rise_path16.py --out export_pde --audit-only
```

El proceso solo guarda SVG reconocidos en archivos `lesson_blocks.json` de rutas Rise verificadas, limita el tamaño a 4 MiB, verifica el XML y rechaza elementos potencialmente activos. **No altera** `lesson_blocks.json`, `rise_deep_manifest.json`, los archivos Markdown ni los datos existentes. Guarda un informe separado `export_pde/rise_svg_repair_report.json`. Los contadores anteriores no se reajustan automáticamente: la reparación es una evidencia adicional trazable, no una nueva extracción de la lección.

Para añadir los archivos recuperados al ZIP completo cuando hayas comprobado el informe:

```powershell
.\.venv\Scripts\python.exe package_full_export.py --out export_pde
```

## Reunir las 20 lecciones sin interacciones

```powershell
.\.venv\Scripts\python.exe preparar_20_rise_sin_interacciones.py --out export_pde --zip RISE_PATH16_20_LECCIONES_SIN_INTERACCIONES.zip
```

Adjunta ese ZIP para examinar si las 20 lecciones son estáticas. Incluye únicamente `lesson_blocks.json` y `lesson_content.md` previamente guardados, junto con un índice CSV; no perfiles ni credenciales. Antes de compartirlo, revisa que el contenido de formación pueda distribuirse según las condiciones de uso que te corresponden.

## Alcance y límites

- Los SVG reparados pueden ser menos de 11 si alguna URL devuelve error o contiene XML potencialmente activo.
- La coincidencia de cantidades de SVG/fallos no prueba qué respuesta MIME devolvió el servidor original.
- No inicia cuestionarios, no envía respuestas, no transcribe videos, no elimina imágenes anteriores.
- La existencia de capturas de estados no prueba exhaustividad ni que su texto corresponda a estados nuevos de aprendizaje.
