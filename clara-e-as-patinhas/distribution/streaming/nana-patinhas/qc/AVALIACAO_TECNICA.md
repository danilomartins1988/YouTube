# Naná Patinhas: avaliação técnica dos masters e decisão de remaster (2026-11-29)

Medições em `medicoes.json`, feitas com `scripts/distribution/analyze_master.py` (ffmpeg `ebur128` com true peak, numpy e scipy). Nada aqui altera o vídeo publicado nem a composição.

## Origem dos arquivos
| Versão | Tomada ElevenLabs (song_id) | Como o master foi feito |
|---|---|---|
| PT | `full_pt_v1` (R36FJ7FdJc1v47YQ2CtI); o refrão usa como referência C78sYznHoPvevnzXFLno | tomada original com EQ leve (−1,5 dB em 400 Hz, +1 dB em 3,5 kHz) e normalização para −14 LUFS / −1,5 dBTP (`scripts/ep2/master.sh`) |
| EN | `full_en_v1` (Cz0AqMgZUFzpgnO53w2J) | voz EN separada com Demucs **sobre o instrumental PT**, depois a mesma cadeia de master (`scripts/lote1/finalize.sh`) |
| ES | `full_es_v2` (h1Vaua96KfdHEKymgohn, versos 1 e 2 refeitos por inpainting) | igual ao EN |
| Instrumental | stem "no_vocals" do PT, separado com Demucs | **não é um instrumental gerado à parte**: é uma separação. O resíduo de voz medido é cerca de −67 LUFS, uns 45 dB abaixo da música, portanto inaudível |

## Medições (masters v1, os do vídeo/YouTube)
| Métrica | PT | EN | ES | Instrumental v1 | Meta para streaming |
|---|---|---|---|---|---|
| Loudness integrado | −14,0 LUFS | −14,0 | −14,0 | −14,1 | ~−14 LUFS |
| True peak | −1,5 dBTP | −1,5 | −1,5 | −1,5 | ≤ −1 dBTP |
| LRA | 2,6 LU | 3,0 | 2,4 | 2,0 | (ninar: baixa por natureza) |
| PLR (pico/loudness) | 12,5 dB | 12,5 | 12,5 | **12,6 (era 17,4 no stem)** | sem esmagamento |
| Amostras clipadas (≥ −0,1 dBFS) | 0 | 0 | 0 | 0 | 0 |
| Correlação L/R | 0,93 | 0,93 | 0,85 | 0,69 | > 0,5 |
| Equilíbrio L/R | −0,5 dB | −0,4 | −0,7 | **−4,4 dB (direita mais alta)** | ±1 dB |
| Centroide espectral | 603 Hz | 573 | 552 | 382 | — |
| 2–5 kHz em relação a 200 Hz–2 kHz ("aspereza") | −16 dB | −17 | −18 | −24 | sem aspereza |
| Corte de agudos (−60 dB) | 13,9 kHz | 14,3 | 16,0 | 9,8 | — |
| Ruído / cauda (últimos 0,5 s) | −63 dBFS | −63 | −61 | −54 | limpo |
| Duração | 160,76 s | idem | idem | idem | — |

**Voz e instrumentos (loudness dos stems antes do master):** a voz fica 8,4 dB à frente no PT, 9,3 dB no EN e 5,5 dB no ES. A voz está bem inteligível nas três. O ES é cerca de 3 dB menos "voz na frente" que o PT/EN, uma diferença pequena e aceitável.

**Quanto de limitação cada master recebeu:** o `loudnorm` do ffmpeg funcionou em modo dinâmico em todos (o modo linear exigiria um pico maior que o teto). A redução de pico estimada foi:

| Master | Redução de pico estimada |
|---|---|
| PT | ~0,4 dB |
| EN | ~0,1 dB |
| ES | ~2,4 dB |
| Instrumental | **~4,9 dB** (o stem foi levado de −21,8 a −14 LUFS) |

**Clipagem antes do master no EN:** a soma voz EN + instrumental PT tinha 2 amostras clipadas (0,11 dB acima do limite). Isso é inaudível e o master final não tem clipagem.

## Leitura
- **PT, EN e ES estão prontos para streaming.**
  - Loudness de −14 LUFS e −1,5 dBTP, sem clipagem, sem aspereza e dinâmica natural para uma canção de ninar (PLR de 12,5 dB, que não indica compressão excessiva).
  - O timbre é quente e escuro (centroide de ~600 Hz), adequado para ninar.
  - Os agudos param em 14–16 kHz, um limite da geração por IA que nenhum master corrige.
- **O instrumental v1 foi limitado demais** (perdeu ~5 dB de picos) e está **desequilibrado para a direita** em −4,4 dB, de forma constante (medido em janelas de 10 s, entre −3,8 e −5,1 dB). Isso vem do arranjo gerado. Nos fones, a diferença é perceptível.
- O registro mais grave da voz no verso 2 (PT) e nas versões EN/ES vem da interpretação gerada e não se corrige com master. Fica como está, porque a música já foi aprovada e publicada.

## Decisão (aprovada pela coordenação em 2026-11-29)
| Versão | Ação | Motivo |
|---|---|---|
| PT, EN, ES | **sem remaster**: master v1 copiado bit a bit (o PT foi conferido com `cmp`: idêntico) | já atendem às metas, e é o mesmo áudio do vídeo publicado e aprovado |
| Instrumental | **remaster v2**: ganho linear até ~−17 LUFS e limitador leve com sobreamostragem 4× (teto −1,8 dBFS), mais um fade-in de 5 ms | só ~1,9 dB de limitação (antes 4,9). PLR 15,3 dB (v1: 12,6). TP −1,8 dBTP. Fica 3 LU abaixo das versões cantadas, o que é adequado para dormir |
| Instrumental: equilíbrio L/R | **não corrigido** (seria mexer na mixagem) | **ponto de escuta do proprietário.** Se incomodar nos fones, dá para aplicar +2 dB no canal esquerdo numa v3 |

## Formatos entregues (`../audio/`, fora do git; checksums em `../audio/SHA256SUMS.txt`)
| Pasta | Formato | Uso |
|---|---|---|
| `master_48k24/` | WAV 48 kHz, 24 bits, estéreo | arquivo mestre (alta resolução) |
| `dist_44k16/` | WAV 44,1 kHz, 16 bits, resampler soxr com dither triangular | **envio à distribuidora** (formato aceito por todas, nível de CD) |
| `mp3/` | MP3 320 kbps, 48 kHz | conferência e envio a quem pedir MP3. **Não usar como master de distribuição** |

**Conferência depois da conversão:** os arquivos 44,1/16 mantêm −14,0 LUFS e −1,5 dBTP (instrumental: −17,1 LUFS e −1,8 dBTP). Os MP3 ficam em −1,5 dBTP; o PT fica em −1,4 dBTP, dentro do limite de ≤ −1.

Reprodução: `bash scripts/distribution/build_single_audio.sh`
