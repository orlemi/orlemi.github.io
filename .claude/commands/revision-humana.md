---
description: Crea la checklist de revisión humana de un episodio, o la firma si está completa
argument-hint: <id-episodio> [firmar "Nombre"]
---
Lee `lumi-friends/CLAUDE.md` (sección 4).

Argumentos: `$ARGUMENTS`.

- Sin `firmar`: ejecuta `python3 lumi-friends/pipeline/lumi_pipeline.py revision <id>` y explica que **una persona** debe ver el vídeo completo, con sonido, y marcar cada casilla en `lumi-friends/episodes/<id>/REVISION_HUMANA.md`.
- Con `firmar "Nombre"`: ejecuta `python3 lumi-friends/pipeline/lumi_pipeline.py firmar <id> --nombre "Nombre"`. **Nunca marques tú las casillas ni firmes en nombre de la usuaria.** Si el comando se niega, enséñale cuántas casillas faltan.
- Un episodio no se da por terminado sin `firma.json`.
