# QC — Lote 1 "Roda, Roda, Toby" (vídeo universal), 2026-11-29

Música aprovada pelo proprietário (refrão B, baião, final "Tchau, tchau, Toby!"). Vídeo feito com o pipeline do lote 1 (elenco cast5, Toby macho, mapa de tempos comum PT/EN/ES). **Nada publicado.**

## Entregas
| Item | Arquivo | Situação |
|---|---|---|
| **Vídeo principal (pt-BR)** 1920×1080, 30 fps | `output/lote1/toby-roda-roda_pt_1080p.mp4` (166 MB, H.264 CRF 16, AAC 256k) — fora do git | pronto |
| Exportações EN/ES 1080p | `output/lote1/toby-roda-roda_{en,es}_1080p.mp4` | prontas |
| Versões leves 720p PT/EN/ES | scratchpad `lote1/toby-roda-roda/toby-roda-roda_{pt,en,es}_light.mp4` | prontas |
| Faixas de áudio YouTube Studio | scratchpad `lote1/toby-roda-roda/youtube_studio_audio/toby-roda-roda_audio_{pt,en,es}.wav` (124 s) | prontas |
| Miniaturas 1280×720 | `thumbnails/lote1/toby-roda-roda/thumb_{pt,en,es}.jpg` + `thumb_universal_notext.jpg` — still dedicado (quadro 181): **Toby** de bandana verde no meio do pulinho, fundo desfocado. Textos: RODA RODA TOBY! / TWIRLY-WHIRLY TOBY! / ¡GIRA GIRA TOBY! | prontas |
| Metadados | `metadata/lote1/toby-roda-roda/{pt,en,es}.md` | rascunhos |

## Verificações técnicas (medidas)
- 3720 / 3720 quadros (0 vazios); 124,0 s (música 123 s + 1 s); decodificação sem erros (6 arquivos).
- Congelamento (> 1 s): nenhum. Tela preta (> 0,2 s): nenhuma. Loudness **−14,0 LUFS** nas três versões.
- **Movimento** (diferença média entre quadros, 5 fps, 96×54): **média 2,70, mediana 1,61, mínimo por janela de 2 s 1,08** (meta ≥ ~1,0 ✓; Milo 2,50).
- **Rastro de movimento nos cortes:** a varredura achou 11 quadros (quadro 1 e o 1º quadro de cada plano novo); re-renderizados sem motion blur e recolocados → **0 quadros com rastro** na varredura final.
- Lip-sync universal: boca = voz PT + 0,6 × máx(EN, ES) (`music/compositions/lote1/toby-roda-roda/mouth_30fps.json`, gerado por `scripts/lote1/mouth_map.py`).

## Coreografia (Aditivo 01, §25)
- Refrão "Roda, roda, rodou!": **Toby dá uma volta completa** com pulinhos em cada "roda"; "O Toby rodou!": pulinho orgulhoso; "Tontinho ficou! (opa!)": **cabeça e corpo cambaleiam tontinhos** e no "opa!" ele **cai sentado**; amigos pulam quando ele termina a volta e "riem" no "opa!"; **Clara bate palmas**.
- Verso 1 (devagar): voltas lentas, uma por compasso. Verso 2 (depressa): voltas rápidas; em "e caiu no chão… (pó!)" **tomba de lado** e levanta. Verso 3 (pra cá, pra lá): meias-voltas para um lado e para o outro com pulinhos.
- Break: todos rodam, um depois do outro (Toby, Ayra, Pandora, Milo, Clara). Final: Toby roda e senta; Clara dá tchau.

## Observações / limitações
- Nos planos largos dos refrões o Toby (o menor dos cães) fica pequeno no quadro; os versos usam close nele.
- Mesmas limitações visuais do piloto: personagens procedurais simples, rigs rígidos.
