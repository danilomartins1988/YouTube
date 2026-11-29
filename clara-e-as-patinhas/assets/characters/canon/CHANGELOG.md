# Canon dos personagens — histórico de versões

## v2 (candidata, 2026-11-29) — Aditivo 04 · aguardando aprovação do proprietário
- Mesma identidade da `BIBLIA_PERSONAGENS.md` (nomes, cores, acessórios, olhos, paleta).
- Malha contínua (remesh das peças v1 + bochechas, peito, ombros, coxas), rig com pele que deforma (coluna, joelhos, cauda em cadeia, punhos, cabelo, olhar, pálpebras inferiores, controle facial).
- Olhos novos (íris procedural, córnea de vidro, pálpebras superior/inferior, cílios); boca da Clara com 7 formas + bochechas/queixo.
- Pelo de verdade (Cycles): Ayra médio, Pandora 2 camadas, Toby sedoso com topete, Milo curto com bigodes presos ao focinho.
- Texturas fixas em `v2/textures/` (merle da Ayra com padrão novo e semente fixa; demais herdadas do v1).
- Arquivo: `v2/cast_v2.blend` (fora do git, 41 MB; recriar com `scripts/blender/v2/build_scene_v2.py`).
- Detalhes: `intellectual-property/character-bible/BIBLIA_VISUAL_V2.md`. Teste: `reports/TESTE_VISUAL_V2.md`.

## v1 (2026-11-27/28) — usado no piloto e no lote 1 (inclui "Naná Patinhas", publicado)
- Personagens procedurais de peças rígidas (`scripts/blender/cp_chars.py`, `cast5.py`), cena `rendering/pilot.blend`.
- Cópia de segurança imutável: `v1_backup_2026-11-29/` (com `SHA256SUMS.txt`). Os episódios já feitos continuam apontando para o v1.
