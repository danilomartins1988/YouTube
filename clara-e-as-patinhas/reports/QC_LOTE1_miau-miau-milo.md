# QC — Lote 1 "Miau Miau Milo" (vídeo universal), 2026-11-28

Estilo: canção infantil leve, pizzicato, refrão A, 100 BPM. Música aprovada pelo proprietário; vídeo feito com o pipeline do piloto (elenco procedural cast5, Toby macho, mapa de tempos comum PT/EN/ES). **Nada publicado.**

## Entregas
| Item | Arquivo | Situação |
|---|---|---|
| **Vídeo principal (pt-BR)** 1920×1080, 30 fps | `output/lote1/miau-miau-milo_pt_1080p.mp4` (150 MB, H.264 CRF 16, AAC 256k) — fora do git (vídeo) | pronto |
| Exportações EN/ES 1080p (mesma imagem) | `output/lote1/miau-miau-milo_{en,es}_1080p.mp4` | prontas |
| Versões leves 720p PT/EN/ES | scratchpad `lote1/miau-miau-milo/miau-miau-milo_{pt,en,es}_light.mp4` | prontas |
| Faixas de áudio YouTube Studio | scratchpad `lote1/miau-miau-milo/youtube_studio_audio/miau-miau-milo_audio_{pt,en,es}.wav` (48 kHz/24 bits, duração do vídeo) | prontas |
| Miniaturas 1280×720 | `thumbnails/lote1/miau-miau-milo/thumb_{pt,en,es}.jpg` + `thumb_universal_notext.jpg` — quadro 2300 (close do Milo), fundo desfocado | prontas |
| Metadados | `metadata/lote1/miau-miau-milo/{pt,en,es}.md` | rascunhos |

## Verificações técnicas (medidas)
- 3720 / 3720 quadros renderizados (0 vazios); duração 124.00 s (música 123.00 s + 1 s); decodificação sem erros.
- Congelamento (freezedetect −60 dB > 1 s): nenhum. Tela preta (> 0,2 s): nenhuma.
- Loudness: **−14,0 LUFS** integrado nas três versões (PT/EN/ES).
- Áudio e vídeo com a mesma duração (diferença ≤ 60 ms, só no silêncio final; WAVs do Studio = duração exata do vídeo); EN/ES usam o mesmo instrumental e o mesmo mapa de tempos do PT (alinhamento medido na etapa das músicas).
- Quadros com rastro de movimento (varredura automática de nitidez em todos os quadros, após correção): **nenhum (0/3720). 18 quadros de corte + 2 da varredura (quadro 1 e corte do plano final) re-renderizados sem motion blur**.
- Lip-sync universal estilizado: boca = voz PT + 0,6 × máx(EN, ES); sem formas fonéticas de um idioma.

## Coreografia (Aditivo 01, §25)
- Refrões (linhas 1/3): Milo **mia** nos três "miau" (boca abre na sílaba); amigos pulam no eco; Clara bate palmas.
- Refrões (linhas 2/4): Milo **brinca com o rabo** (rabo em arco + pata levantada).
- Verso 1: espreguiçada / reverência de brincadeira. Verso 2: patadas alternadas no ar. Verso 3: piscadas lentas.
- Break: pulos + giro da Clara.

## Observações / limitações
- Título EN provisório "Milo the Kitty Says Meow" (o óbvio "Meow Meow Milo" já existe); a miniatura EN usa "MILO SAYS MEOW!".
- Miniatura com fundo bastante liso (grama) — limpa, mas pouco cenário.
- Mesmas limitações visuais do piloto: personagens procedurais simples, rigs rígidos, animação por grade de batidas (nota visual do piloto ≈ 74/100).
