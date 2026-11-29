# QC — Lote 1 "Pula Pula Pandora" (vídeo universal), 2026-11-29

Música: refrão C (marchinha, xilofone), PT/EN/ES — ver `reports/LOTE1_PANDORA_MUSICA.md`. Proprietário pré-aprovou ("aprovo tudo… go"); verificações próprias passaram antes do vídeo. **Nada publicado.**

## Entregas
| Item | Arquivo | Situação |
|---|---|---|
| **Vídeo principal (pt-BR)** 1920×1080, 30 fps | `output/lote1/pula-pula-pandora_pt_1080p.mp4` (150 MB, H.264 CRF 16, AAC 256k) — fora do git | pronto |
| Exportações EN/ES 1080p | `output/lote1/pula-pula-pandora_{en,es}_1080p.mp4` | prontas |
| Versões leves 720p PT/EN/ES | scratchpad `lote1/pula-pula-pandora/pula-pula-pandora_{pt,en,es}_light.mp4` | prontas |
| Faixas de áudio YouTube Studio | scratchpad `lote1/pula-pula-pandora/youtube_studio_audio/pula-pula-pandora_audio_{pt,en,es}.wav` (111,15 s) | prontas |
| Miniaturas 1280×720 | `thumbnails/lote1/pula-pula-pandora/thumb_{pt,en,es}.jpg` + `thumb_universal_notext.jpg` — still dedicado (quadro 265): **Pandora** com o **laço cor-de-rosa visível**, fundo desfocado. Textos: PULA PULA PANDORA! / JUMP JUMP PANDORA! / ¡BRINCA BRINCA PANDORA! | prontas |
| Metadados | `metadata/lote1/pula-pula-pandora/{pt,en,es}.md` | rascunhos |

## Verificações técnicas (medidas)
- 3334 / 3334 quadros; 111,13 s (música 110,15 s + 1 s); decodificação sem erros (6 arquivos).
- Congelamento: nenhum. Tela preta: nenhuma. Loudness **−14,0 LUFS** nas três versões.
- **Movimento:** média **3,15**, mediana 2,10, mínimo por janela de 2 s 1,31 (meta ≥ ~1,0 ✓ — música de pular, a mais agitada do lote).
- **Rastro nos cortes:** 10 quadros encontrados pela varredura (quadro 1 + 1º quadro de cada plano novo) → re-renderizados sem motion blur → **0** na varredura final.
- Lip-sync universal (`mouth_30fps.json`, PT + 0,6 × máx(EN, ES)).
- Incidente: na 1ª passada uma instância do Blender foi encerrada por falta de memória (rodei a correção do Toby ao mesmo tempo) e o script apagou os quadros; re-render completo. `song_job.sh` agora **para sem apagar nada** se faltar quadro.

## Coreografia (Aditivo 01, §25)
- Refrão "Pula, pula, pula, Pandora / agora!": **Pandora pula em cada "pula"** (3 pulinhos por linha); "Um, dois, três… pulou!": agacha no um-dois-três e dá o **PULÃO** — **todos pulam juntos** (amigos e Clara com os braços para cima); nas outras linhas a Clara bate palmas.
- Verso 1: pulinhos bem baixinhos em cada tempo. Verso 2: pulos bem altos a cada 2 tempos. Verso 3 ("pula e gira"): **pula e gira 360°**. Close na Pandora nos versos (laço visível).
- Break: todos pulam no tempo, Clara e Pandora giram. Final: pulão da Pandora, Clara dá tchau.

## Observações / limitações
- Planos largos nos refrões: Pandora pequena no quadro; o laço aparece bem nos closes dos versos e na miniatura.
- Voz ~3 st mais grave que as outras músicas da casa (registro do refrão C), timbre aprovado — ver relatório da música.
