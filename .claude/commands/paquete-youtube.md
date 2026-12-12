---
description: Genera el paquete de YouTube (títulos, descripción, capítulos, etiquetas y ajustes) de un episodio (fase 5)
argument-hint: <id-episodio>
---
Lee `lumi-friends/CLAUDE.md`.

Episodio: `$ARGUMENTS`.

1. `python3 lumi-friends/pipeline/lumi_pipeline.py metadata <id>` → `lumi-friends/output/<id>/metadata.md`.
2. Mejora con las skills instaladas: **`yt-package`** para los 5 títulos (≤ 60 caracteres, tema buscado al principio, nada engañoso, sin nombres de franquicias ajenas), **`yt-seo`** para la descripción y las etiquetas, **`yt-chapters`** para validar los capítulos. **No uses `yt-script` ni `yt-viral`.**
3. La descripción debe incluir la frase: «Contenido original creado con dirección creativa humana y herramientas de IA, revisado íntegramente por una persona antes de publicarse.»
4. Etiquetas seguras para niños: nada de marcas ni personajes ajenos, nada engañoso.
5. Recuerda los ajustes: Privado hasta la firma, «Creado para niños», sin comentarios.
6. Actualiza `scripts/<id>.json` (`metadata`) si cambias algo y vuelve a ejecutar `validar`.
7. No subas ni programes nada.
