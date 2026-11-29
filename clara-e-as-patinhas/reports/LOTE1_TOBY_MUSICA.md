# Toby — música completa "Roda, Roda, Toby" (PT/EN/ES), 2026-11-29

Refrão escolhido pelo proprietário: **B** (baião, trompete com surdina). Estrutura igual às outras do lote: intro 3 s, refrão (×5 + final ×2), 3 versos, break instrumental, final curto — **123,0 s**, 100 BPM, mapa de tempos `music/compositions/lote1/toby-roda-roda/sections.json` (igual nos 3 idiomas). **Sem vídeo** até a aprovação da música.

## Entregas (scratchpad `lote1/toby-roda-roda/`)
`musica_completa_PT.mp3` (original), `musica_completa_EN.mp3` ("Twirly-Whirly Toby"), `musica_completa_ES.mp3` ("¡Gira, Gira, Toby!"), `instrumental.mp3`, `youtube_studio_audio/toby-roda-roda_audio_{pt,en,es}.wav` (48 kHz/24 bits, 124 s = duração prevista do vídeo). Masters em `music/masters/lote1/toby-roda-roda/` (−14,0 LUFS, pico −1,5 dBTP nos 3).

## Verificações e correções
| Versão | Tomada | Letra (Whisper por seção) | Voz vs. voz da casa | Correção |
|---|---|---|---|---|
| **PT** | `pt_v2` (inpainting de `pt_v1`) | ✓ todas as seções | tom −0,7 a −0,9 st (verso 1 −2,9 st); MFCC 16–34 ✓ | v1 cantou "Roda e roda devagar" no verso 1 → refeito "O Toby roda devagar"; **o final "Roda, roda… rodou!" foi transcrito como um palavrão** (provável má pronúncia/ouvido) → trocado por **"Tchau, tchau, Toby! (opa!)"** em PT/EN/ES por segurança |
| **EN** | `en_v1` | ✓ (inclui "Bye-bye, Toby") | tom −1,4 a +0,3 st; MFCC 19–22 ✓ | — |
| **ES** | `es_v1` + refrão `es_v2` | versos ✓; no refrão a frase "¡Mareadito quedó!" estava pouco clara | tom −2,6 a +0,3 st; MFCC 14–20 ✓ | refrão refeito com dicção mais clara (Whisper: "…quedó" ✓, "mareadito" ainda um pouco mole) e **a voz do novo refrão foi colocada nas 5 posições do refrão** da voz ES (alinhamento medido: 10 ms) |

Alinhamento EN/ES sobre o instrumental PT: mediana 0 ms (EN máx. 81 ms em uma janela; ES máx. 12 ms); acordes (chroma) 0,98 EN / 0,94 ES.

## Custo ElevenLabs desta etapa
PT v1 + PT v2 (inpainting) + refrão EN + EN + refrão ES + ES + refrão ES v2 ≈ 4 × 123 s + 3 × 13 s ≈ **US$ 1,33** (preço de lista; teto US$ 1,50). Linhas automáticas em `reports/CUSTOS.md`.
