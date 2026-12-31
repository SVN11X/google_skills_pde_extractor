[Read this page in English](README.en.md)

# Google Skills PDE Extractor

Guarda en tu equipo, ordenado, el material de un curso de Google Skills que tu cuenta puede ver, para estudiarlo con ayuda de una inteligencia artificial.

![Antes el curso está solo en su sitio web. Después tu equipo además guarda el texto de los videos, una guía de estudio y lo que falta.](docs/images/idea.es.svg)

## La idea en un minuto

Preparas la certificación Professional Data Engineer de Google Cloud. El curso tiene muchos videos, páginas y cuestionarios. Quieres preguntarle a una inteligencia artificial sobre ellos, pero está todo repartido en un sitio web.

1. **🔑 Entra.** Se abre un navegador y tú inicias sesión con tu cuenta.
2. **📥 Guarda.** El programa recorre las páginas del curso y las copia en tu equipo.
3. **🎧 Transcribe.** Convierte en texto lo que se dice en los videos.
4. **📚 Estudia.** Recibes una carpeta ordenada por módulos, con una guía en español y el origen de cada parte.

El programa no salta inicios de sesión ni pagos, y no comienza laboratorios ni cuestionarios con nota. Lo que no puede leer lo marca como incompleto.

## Palabras que vas a encontrar

| Palabra | Qué significa |
| --- | --- |
| Ruta de aprendizaje | Una lista ordenada de cursos en Google Skills. |
| Transcripción | El texto de lo que se dice en un video. |
| Certificación | Un examen que entrega un título sobre un tema. |
| Terminal | La ventana donde se dan órdenes con texto. |

## Inicio rápido

Necesitas Windows, [Git](https://git-scm.com/downloads), [Python](https://www.python.org/downloads/) 3.11 o superior y una cuenta en Google Skills con acceso al curso. Escribe esto en una terminal:

```powershell
git clone https://github.com/SVN11X/google_skills_pde_extractor
cd google_skills_pde_extractor
scripts\run_windows.bat list-certs
scripts\run_windows.bat all --cert pde
```

La primera vez se instalan las piezas necesarias. `list-certs` muestra las certificaciones registradas:

```text
pde	Professional Data Engineer Certification	https://www.skills.google/paths/16	certifications/pde_path_16
pcd	Professional Cloud Developer Certification	https://partner.skills.google/paths/82	certifications/pcd_path_82
```

La última orden hace todo el recorrido. Abre el navegador para que inicies sesión y después pulses ENTER en la terminal. Puede tardar mucho. El resultado queda en `certifications/pde_path_16`.

## Un paso más: qué pasa por dentro

![El programa abre el curso con tu cuenta, convierte el audio en texto, revisa qué falta y ordena todo por módulos.](docs/images/how-it-works.es.svg)

El programa abre el curso con tu cuenta, convierte el audio en texto en tu equipo, revisa qué falta y ordena todo por módulos. Si se interrumpe, al volver a ejecutarlo conserva lo que ya guardó.

El repositorio incluye además `lab_guide`, una aplicación de Windows que te acompaña paso a paso en un laboratorio que haces a mano.

## Para profundizar

Estos documentos están en inglés.

| Si quieres | Lee |
| --- | --- |
| Ver cada orden, las carpetas y los cuidados con los datos | [Referencia](docs/reference.md) |
| Entender cada etapa | [Cómo funciona](docs/how-it-works.md) |
| Guiar un laboratorio | [lab_guide](lab_guide/README.md) |
| Ver un ejemplo del resultado | [Ejemplo](output_example/README.md) |

## Contribuir

Abre un [issue](https://github.com/SVN11X/google_skills_pde_extractor/issues), una nota pública para avisar de un problema o proponer un cambio, antes de empezar.

## Licencia

El código usa la licencia [MIT](LICENSE), que permite usarlo y modificarlo. El material de los cursos pertenece a sus dueños y no está en este repositorio.
