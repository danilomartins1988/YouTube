# Backup do elenco v1 (2026-11-29) — NÃO EDITAR

Cópia (não movida) dos ativos e scripts com que foram feitos o piloto "Pata Pata Patatá" e o lote 1, inclusive **"Naná Patinhas" (publicado pelo proprietário)**.
Feita antes de qualquer trabalho do visual v2 (Aditivo 04). Os originais continuam nos lugares de sempre e não foram alterados.

- `scripts/`: construtores procedurais v1 (`cp_lib.py`, `cp_chars.py`, `cast5.py`), movimento (`cp_motion.py`), cenário (`cp_env.py`, `ep2_scene.py`), render (`cp_render.py`) e os scripts de vídeo (`pilot.py`, `lote1_video.py`).
- `rendering/pilot.blend`: cena base usada pelo piloto e pelo lote 1 (o `.blend` fica fora do git pela regra `rendering/`; aqui dentro de `assets/` ele é versionado, 2,9 MB).
- `clara/ ayra/ pandora/ tifa/`: folhas de modelo do ep. 001.
- `SHA256SUMS.txt`: hashes para conferir que nada mudou.

Para reproduzir um quadro v1: `SONG=nana-patinhas blender -b assets/characters/canon/v1_backup_2026-11-29/rendering/pilot.blend -P scripts/blender/lote1_video.py -- stills /tmp/x 2251`.
