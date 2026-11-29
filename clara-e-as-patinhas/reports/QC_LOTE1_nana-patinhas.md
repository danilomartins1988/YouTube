# QC — Lote 1 "Naná Patinhas" (vídeo universal), 2026-11-28

Estilo: canção de ninar, piano + ukulele, sem percussão, 70 BPM. Música aprovada pelo proprietário; vídeo feito com o pipeline do piloto (elenco procedural cast5, Toby macho, mapa de tempos comum PT/EN/ES). **Nada publicado.**

## Entregas
| Item | Arquivo | Situação |
|---|---|---|
| **Vídeo principal (pt-BR)** 1920×1080, 30 fps | `output/lote1/nana-patinhas_pt_1080p.mp4` (130 MB, H.264 CRF 16, AAC 256k) — fora do git (vídeo) | pronto |
| Exportações EN/ES 1080p (mesma imagem) | `output/lote1/nana-patinhas_{en,es}_1080p.mp4` | prontas |
| Versões leves 720p PT/EN/ES | scratchpad `lote1/nana-patinhas/nana-patinhas_{pt,en,es}_light.mp4` | prontas |
| Faixas de áudio YouTube Studio | scratchpad `lote1/nana-patinhas/youtube_studio_audio/nana-patinhas_audio_{pt,en,es}.wav` (48 kHz/24 bits, duração do vídeo) | prontas |
| Miniaturas 1280×720 | `thumbnails/lote1/nana-patinhas/thumb_{pt,en,es}.jpg` + `thumb_universal_notext.jpg` — still dedicado (mesmo quadro 4600, câmera de miniatura) — Clara dormindo, nítida | prontas |
| Metadados | `metadata/lote1/nana-patinhas/{pt,en,es}.md` | rascunhos |

## Verificações técnicas (medidas)
- 4852 / 4852 quadros renderizados (0 vazios); duração 161.73 s (música 160.73 s + 1 s); decodificação sem erros.
- Congelamento (freezedetect −60 dB > 1 s): nenhum. Tela preta (> 0,2 s): nenhuma.
- Loudness: **−14,0 LUFS** integrado nas três versões (PT/EN/ES).
- Áudio e vídeo com a mesma duração (diferença ≤ 60 ms, só no silêncio final; WAVs do Studio = duração exata do vídeo); EN/ES usam o mesmo instrumental e o mesmo mapa de tempos do PT (alinhamento medido na etapa das músicas).
- Quadros com rastro de movimento (varredura automática de nitidez em todos os quadros, após correção): **nenhum (0/4852) — sem cortes (um único movimento de câmera)**.
- Lip-sync universal estilizado: boca = voz PT + 0,6 × máx(EN, ES); sem formas fonéticas de um idioma.

## Coreografia (Aditivo 01, §25)
- Luz de fim de tarde quente e baixa (sol 1,25 alaranjado, mundo × 0,45, exposição −0,35); borboletas em câmera lenta.
- Bocejos; os bichinhos **se deitam** em ordem: Ayra e Pandora no verso 1, Toby e Milo no verso 2; a Clara relaxa e fecha os olhos no verso 3.
- Olhos de todos se fecham depois de 60% da música; **um único movimento de câmera lento**, sem cortes; nenhum movimento rápido.

## Observações / limitações
- A Clara "adormece" em pé (segura as mãos, olhos fechados) — por desenho, já que é a cantora; se o proprietário preferir, ela pode sentar/deitar em uma revisão (re-render só da Naná ≈ 80 min, ≈ US$ 0,25).
- Pose deitada dos bichinhos é simples (rig rígido).
- Mesmas limitações visuais do piloto: personagens procedurais simples, rigs rígidos, animação por grade de batidas (nota visual do piloto ≈ 74/100).
