# Artifact Building

- Module: Serverless Data Processing with Dataflow: Operations (`course_templates_264`)
- Submodule: `video_614245` (kind: `video`, order: 27)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/264/video/614245, https://www.youtube.com/watch?v=Lr4TAdG6vmQ

## [page] Testing and CI/CD - Artifact Building | Google Skills
Source: https://www.skills.google/paths/16/course_templates/264/video/614245
ID: `ed7165e612cea23f` | Provenance: `extracted_page`

# Testing and CI/CD - Artifact Building | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/264/video/614245

Previous

Mark as completed
Next

## [video_transcript] Video Lr4TAdG6vmQ
Source: https://www.youtube.com/watch?v=Lr4TAdG6vmQ
Time: 0.66-72.54s | https://www.youtube.com/watch?v=Lr4TAdG6vmQ&t=0s
ID: `da9a1f57ecac7ba7` | Provenance: `whisper_hq`

In this section, we'll review artifact building. Specifically, we'll cover how we should package Apache Beam with the rest of our pipeline artifacts. Apache Beam uses semantic versioning. Version numbers use the form major.minor.incremental and are incremented as follows. Major versions are incremented for incompatible API changes. Minor versions are incremented for new functionality added in a backward incompatible manner. Finally, the incremental version is incremented for forward compatible bug fixes. Build artifacts necessary for your Java pipelines are available on Maven Central. There are lots of packages available for Beam and you'll usually need more than just the core. The build system is Maven or Gradle. Here we're showing snippets of a Maven POM. It's typical that you'll need to pull in more than just the core. Notice here that we're pulling in other dependencies for the Dataflow runner and and for GCP IOs. We recommend that you use Beam 2.26 and higher. Versions from 2.26 use the Google Cloud Libraries BOM to specify Google-related library versions, which reduce the potential for dependency conflicts.

