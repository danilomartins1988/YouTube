# Pandora — música completa "Pula Pula Pandora" (PT/EN/ES), 2026-11-29

Refrão escolhido: **C** (marchinha, xilofone). 110,15 s, 112 BPM, mapa de tempos `music/compositions/lote1/pula-pula-pandora/sections.json`. Títulos: PT "Pula Pula Pandora" · EN "Jump, Jump, Pandora!" · ES "¡Brinca, Brinca, Pandora!" (ES trocado de "Salta" para "Brinca": evita o eco de "Salta, Salta Sem Parar"; "brinca, brinca" é expressão genérica de canções infantis, sem conflito direto com "Pandora").

## Entregas (scratchpad `lote1/pula-pula-pandora/`)
`musica_completa_{PT,EN,ES}.mp3`, `instrumental.mp3`, `youtube_studio_audio/pula-pula-pandora_audio_{pt,en,es}.wav` (111,15 s = duração do vídeo). Masters −14,0 LUFS / −1,5 dBTP.

## Verificações
| Versão | Letra (Whisper) | Voz vs. voz da casa | Nota |
|---|---|---|---|
| **PT** `pt_v1` | ✓ todas as seções (refrão, 3 versos, final) | tom **−2,7 a −4,1 st**, MFCC 15–37 ✓ | o refrão C já era mais grave; com o descritor "registro médio-agudo" o resto da música acompanhou o registro do refrão (cantora consistente do começo ao fim, sem salto de voz). Uma correção só de altura por inpainting brigaria com a melodia aprovada do refrão C; **não foi feita** — registro ~3 st abaixo das outras músicas da casa, timbre aprovado |
| **EN** `en_v1` + refrão `en_v5` → `en_v3` | versos ✓; o refrão EN **entrava um compasso atrasado** (só 3 das 4 linhas cabiam) e embolava "right now-a / one, two, three… she jumped!" | tom ≈ −2,8 st, MFCC 23–35 ✓ | linha 2 → **"Jump, jump, jump, here we go!"**, linha 3 → **"One, two, three... JUMP!"**; refrão gerado com 1 compasso de entrada (o modelo insiste nele) e a voz dos 4 compassos cantados colada nos 5 refrões a partir do 2º compasso — agora entra no 1º tempo, igual ao PT (onsets 10/540 ms vs PT 20/550 ms); Whisper por compasso: as 4 linhas na ordem |
| **ES** `es_v1` | ✓ (versos completos) | tom −1,7 a +1,3 st, MFCC 19–25 ✓ | — |

Alinhamento sobre o instrumental PT: EN mediana 0 ms (máx. 12 ms), chroma 0,98; ES mediana 0 ms (máx. 93 ms em uma janela), chroma 0,91.

Custo ElevenLabs: PT 110 s + EN (refrão + música + 2 refrões extra) + ES (refrão + música) ≈ 3 × 110 s + 6 refrões curtos ≈ **US$ 0,98** (teto US$ 1,50).
