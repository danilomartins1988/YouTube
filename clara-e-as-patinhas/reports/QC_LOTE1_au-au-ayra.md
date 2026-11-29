# QC — Lote 1 "Au Au Ayra" (vídeo universal), 2026-11-28

Estilo: forró/xote, refrão B, 95 BPM. Música aprovada pelo proprietário; vídeo feito com o pipeline do piloto (elenco procedural cast5, Toby macho, mapa de tempos comum PT/EN/ES). **Nada publicado.**

## Entregas
| Item | Arquivo | Situação |
|---|---|---|
| **Vídeo principal (pt-BR)** 1920×1080, 30 fps | `output/lote1/au-au-ayra_pt_1080p.mp4` (154 MB, H.264 CRF 16, AAC 256k) — fora do git (vídeo) | pronto |
| Exportações EN/ES 1080p (mesma imagem) | `output/lote1/au-au-ayra_{en,es}_1080p.mp4` | prontas |
| Versões leves 720p PT/EN/ES | scratchpad `lote1/au-au-ayra/au-au-ayra_{pt,en,es}_light.mp4` | prontas |
| Faixas de áudio YouTube Studio | scratchpad `lote1/au-au-ayra/youtube_studio_audio/au-au-ayra_audio_{pt,en,es}.wav` (48 kHz/24 bits, duração do vídeo) | prontas |
| Miniaturas 1280×720 | `thumbnails/lote1/au-au-ayra/thumb_{pt,en,es}.jpg` + `thumb_universal_notext.jpg` — quadro 1500 (Ayra no meio do pulo), fundo desfocado | prontas |
| Metadados | `metadata/lote1/au-au-ayra/{pt,en,es}.md` | rascunhos |

## Verificações técnicas (medidas)
- 3909 / 3909 quadros renderizados (0 vazios); duração 130.30 s (música 129.30 s + 1 s); decodificação sem erros.
- Congelamento (freezedetect −60 dB > 1 s): nenhum. Tela preta (> 0,2 s): nenhuma.
- Loudness: **−14,0 LUFS** integrado nas três versões (PT/EN/ES).
- Áudio e vídeo com a mesma duração (diferença ≤ 60 ms, só no silêncio final; WAVs do Studio = duração exata do vídeo); EN/ES usam o mesmo instrumental e o mesmo mapa de tempos do PT (alinhamento medido na etapa das músicas).
- Quadros com rastro de movimento (varredura automática de nitidez em todos os quadros, após correção): **nenhum (0/3909). Os 18 quadros de corte + 8 encontrados na varredura (quadro 1, primeiro quadro de cada novo plano e corte do plano final) foram re-renderizados sem motion blur**.
- Lip-sync universal estilizado: boca = voz PT + 0,6 × máx(EN, ES); sem formas fonéticas de um idioma.

## Coreografia (Aditivo 01, §25)
- Refrões (linhas 1/3): Ayra **late e pula** nos três "au" (tempos 0 / 0,75 / 1,5 do compasso); os amigos pulam no eco; Clara bate palmas.
- Refrões (linhas 2/4): Ayra abana o rabo e levanta a pata.
- Verso 1: Ayra dá uma volta correndo em elipse em frente à Clara (plano largo). Verso 2: pulos em todas as batidas. Verso 3: abanada grande de rabo.
- Break: todos pulam e a Clara gira.

## Observações / limitações
- Plano largo nos refrões: a Ayra fica pequena no quadro; o close dos versos compensa.
- Mesmas limitações visuais do piloto: personagens procedurais simples, rigs rígidos, animação por grade de batidas (nota visual do piloto ≈ 74/100).
