---
description: Crea un episodio nuevo de El Valle Luminoso (carpetas y guion vacío)
argument-hint: <music|adventures|dreams> <título del episodio>
---
Lee `lumi-friends/CLAUDE.md` antes de empezar.

Argumentos: `$ARGUMENTS` (primero el pilar, después el título).

1. Comprueba que el pilar es `music`, `adventures` o `dreams`. Si falta el título o el tema, pregunta.
2. Ejecuta: `python3 lumi-friends/pipeline/lumi_pipeline.py nuevo <pilar> "<título>"`.
3. Muestra el id creado (por ejemplo `dreams-02`) y las carpetas.
4. Propón el siguiente paso: `/generar-guion <id>`. No generes nada de pago.
