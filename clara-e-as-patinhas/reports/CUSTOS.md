# Custos — Clara e as Patinhas

## Resumo por categoria (até agora)

| Categoria | Item | Custo externo |
|---|---|---|
| Software | Blender 4.0.2 (GPL, apt), FluidSynth 2.3.4 (LGPL), ffmpeg, Python | US$ 0 |
| Som | Soundfont FluidR3_GM (MIT) | US$ 0 |
| Computação | CPU do container (sem GPU, sem nuvem paga) | US$ 0 |
| Assets 3D | Tudo procedural, gerado por script | US$ 0 |
| Fontes | DejaVu (licença livre, já instalada) | US$ 0 |
| Música IA | ElevenLabs Eleven Music: veja o log abaixo | veja abaixo |
| Transcrição | OpenAI Whisper (verificação da letra): veja o log abaixo | veja abaixo |

Preços de referência (consultados em 2026-11-27):
- Eleven Music pela API: **US$ 0,15 por minuto** (https://elevenlabs.io/pricing/api), **~900 créditos por minuto** (https://elevenlabs.io/pricing). Gerar o plano de composição (`/v1/music/plan`) não gasta créditos (https://elevenlabs.io/docs/api-reference/music/create-composition-plan).
- Música de ~2:45 (164,9 s): **~2.473 créditos ≈ US$ 0,41**. Com uma nova tentativa: **~4.946 créditos ≈ US$ 0,82**.
- OpenAI Whisper (`whisper-1`): US$ 0,006 por minuto (https://openai.com/api/pricing/). Uma música de 2:45 custa ≈ US$ 0,017.

## Conta ElevenLabs (informada pelo proprietário)
- Plano visível: **€5/mês (Starter)**, pago e com assinatura própria. O proprietário diz ter um plano superior e ~**150.000 créditos** disponíveis. Não dá para verificar pela API porque a chave não tem `user_read`.
- A assinatura é custo fixo do proprietário e não entra como gasto deste projeto. Abaixo ficam só os créditos consumidos.
- Limite do Starter (https://elevenlabs.io/music-terms, Exhibit A): **17 min de geração por mês**.

## Log de gastos

| Data | Serviço | O que | Créditos | US$ |
|---|---|---|---|---|

_Atualização: o proprietário/coordenador fez a geração Eleven Music fora desta sub-sessão. Os valores exatos estão nas linhas que ele registrou acima. Resumo estimado: **≈4 chamadas** (v1, v2 e 2 inpaints: `inpaint_ayra_v1`, `inpaint_intro_v1`) **≈ até US$ 1,64** (≈ 4 × 2,75 min × US$ 0,15/min, pelo preço de lista da API). Não houve chamada de stems._

| Data | Serviço | O que | Créditos | US$ |
|---|---|---|---|---|
| 2026-11-27 | OpenAI Whisper (`whisper-1`) | 2 transcrições do master final de 2:44,8 (sem prompt e com prompt) | n/a | ≈ 2 × 2,75 min × US$ 0,006 ≈ **US$ 0,033** |

## Computação local (sem custo externo)
| Tarefa | Tempo de CPU (4 núcleos, sem GPU) |
|---|---|
| Render do episódio (4.016 frames, EEVEE 720p, 8 amostras) | ≈6 h (≈43 lotes de 9,5 min), mais ≈20 min para refazer o segmento 14 |
| Model sheets + grupo + proporções | ≈14 min |
| Testes, diagnósticos e stills de validação | ≈1 h |
| Montagem e codificação (1080p, light, teste) | ≈12 min |

**Gasto externo estimado: ≈ US$ 1,64 (Eleven Music, teto estimado; os valores exatos estão no log do proprietário) + ≈ US$ 0,03 (Whisper) ≈ US$ 1,67.** A assinatura ElevenLabs é custo fixo do proprietário.

| Re-render com a música real (3.978 frames) | ≈6 h de CPU |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração v1, 165 s | ~2473 créditos (estimado) | ~US$ 0.41 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração v2, 165 s | ~2473 créditos (estimado) | ~US$ 0.41 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração v2 (voz consistente; melodia mudou, descartada) | ~2473 créditos (estimado) | ~US$ 0.41 |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | inpainting: v1 mantida, só o verso da Ayra regerado (16,7 s gerados + 148 s referenciados) | não informado pela API; estimativa ≤ 2473 créditos | ≤ US$ 0.41 |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | inpainting: v1 mantida, só a introdução (0:08–0:25) regerada | não informado pela API; estimativa ≤ 2473 créditos | ≤ US$ 0.41 |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração cade_achou v1, 125 s | ~1872 créditos (estimado) | ~US$ 0.31 (preço de lista API; débito real no plano do proprietário) |

### Episódio 002 "Cadê? Achou!" (2026-11-27)
| Data | Serviço | O que | Créditos | US$ |
|---|---|---|---|---|
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração completa `cade_achou v1`, 124,8 s, song_id `qF8M4uoLJDxZImEDIrIZ` (linha automática acima) | ~1.872 (estimado) | ~US$ 0,31 |
| 2026-11-27 | OpenAI Whisper (`whisper-1`) | 1 transcrição completa (2,08 min) + 8 trechos curtos de conferência (~1,2 min) | n/a | ≈ 3,3 min × US$ 0,006 ≈ **US$ 0,02** |

**Total do ep. 002 até o ponto de parada: ≈ US$ 0,33** (orçamento: ≤ US$ 1,50). Usada 1 de 3 gerações completas; nenhum inpainting. Nenhuma chamada de stems.
Computação local do ep. 002 até agora: ≈ 40 min de CPU (stills de teste e medição dos níveis de qualidade).
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração pata_chorus A, 23 s | ~341 créditos (estimado) | ~US$ 0.06 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração pata_chorus B, 23 s | ~341 créditos (estimado) | ~US$ 0.06 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração pata_chorus C, 23 s | ~341 créditos (estimado) | ~US$ 0.06 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração pata_chorus D, 23 s | ~341 créditos (estimado) | ~US$ 0.06 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração pata_chorus E, 23 s | ~341 créditos (estimado) | ~US$ 0.06 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração pata_pata_patata pt_v1, 145 s | ~2168 créditos (estimado) | ~US$ 0.36 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração pata_pata_patata pt_v2, 145 s | ~2168 créditos (estimado) | ~US$ 0.36 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração pata_pata_patata pt_v3, 145 s | ~2168 créditos (estimado) | ~US$ 0.36 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração pata_chorus en, 23 s | ~349 créditos (estimado) | ~US$ 0.06 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração pata_chorus es, 23 s | ~349 créditos (estimado) | ~US$ 0.06 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração pata_pata_patata en_v1, 145 s | ~2168 créditos (estimado) | ~US$ 0.36 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração pata_pata_patata es_v1, 145 s | ~2168 créditos (estimado) | ~US$ 0.36 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração pata_pata_patata es_v2, 145 s | ~2168 créditos (estimado) | ~US$ 0.36 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração pata_pata_patata es_v3, 145 s | ~2168 créditos (estimado) | ~US$ 0.36 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-27 | ElevenLabs Eleven Music (music_v2_5) | 1 geração pata_pata_patata es_v4, 145 s | ~2168 créditos (estimado) | ~US$ 0.36 (preço de lista API; débito real no plano do proprietário) |

### Piloto "Pata Pata Patatá" (Aditivo 01/02/03) — 2026-11-27
Linhas automáticas acima ("pata_chorus", "pata_pata_patata"). Resumo e faixa mín./máx. em `reports/CUSTOS_PILOTO_MULTILINGUE.md`: **≈ US$ 1,73–3,35** nesta etapa (orçamento do proprietário: US$ 10). Whisper ≈ US$ 0,07. RunPod: US$ 0 (não usado). Demucs: CPU local.
| 2026-11-27 | RunPod (RTX 4090 Secure, US$ 0,89/h) | Teste de personagens com IA: SDXL (referências) + TRELLIS (imagem→3D), 0,30 h, pod encerrado | — | ~US$ 0,27 |
| 2026-11-27 | RunPod (RTX 4090 Community, US$ 0,34/h) | Pod `hh6mm30w3sfvl6`: smoke test, teste de movimento de 10 s, render completo do ep. 002 (3.019 frames em 16,7 min, 16 instâncias EEVEE em paralelo), encodes. Terminado; `myself.pods` vazio depois | n/a | **0,70 h ≈ US$ 0,24** |

**Ep. 002 total: ≈ US$ 0,57** (música ≈ 0,31 + Whisper ≈ 0,02 + GPU ≈ 0,24).
Observação: neste host da RunPod o CUDA falhou (`cuInit` 999), então o Cycles na GPU não rodou. O EEVEE rodou pelo EGL/software nos 144 núcleos do host: ~4 s/frame por instância, 16 em paralelo, ≈ 3 frames/s no total.
| 2026-11-27 | RunPod (RTX 4090 Secure, US$ 0,89/h) | Piloto "Pata Pata Patatá": teste 5 personagens + render completo universal (4.367 quadros, 30 fps) + encodes PT/EN/ES, 0,75 h, pod encerrado | — | ~US$ 0,67 |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus A, 23 s | ~341 créditos (estimado) | ~US$ 0.06 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus B, 23 s | ~341 créditos (estimado) | ~US$ 0.06 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus A, 22 s | ~324 créditos (estimado) | ~US$ 0.05 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus B, 22 s | ~324 créditos (estimado) | ~US$ 0.05 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus A, 19 s | ~289 créditos (estimado) | ~US$ 0.05 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus B, 19 s | ~289 créditos (estimado) | ~US$ 0.05 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus A, 22 s | ~324 créditos (estimado) | ~US$ 0.05 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus B, 22 s | ~324 créditos (estimado) | ~US$ 0.05 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus A, 27 s | ~411 créditos (estimado) | ~US$ 0.07 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus B, 27 s | ~411 créditos (estimado) | ~US$ 0.07 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus C, 19 s | ~289 créditos (estimado) | ~US$ 0.05 (preço de lista API; débito real no plano do proprietário) |

### Lote 1 (Fase 2) — propostas de refrão, 2026-11-28
Linhas automáticas de geração em `music/masters/lote1/*` (11 tomadas, ~245 s): **≈ 3.670 créditos ≈ US$ 0,61** (preço de lista) + Whisper ≈ US$ 0,03. Teto da etapa US$ 1,50. Resumo: `reports/LOTE1_REFRAOS.md`.
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full pt_v1, 129 s | ~1939 créditos (estimado) | ~US$ 0.32 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full pt_v1, 123 s | ~1845 créditos (estimado) | ~US$ 0.31 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full pt_v1, 161 s | ~2411 créditos (estimado) | ~US$ 0.40 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus en, 13 s | ~189 créditos (estimado) | ~US$ 0.03 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus es, 13 s | ~189 créditos (estimado) | ~US$ 0.03 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus en_ref, 13 s | ~197 créditos (estimado) | ~US$ 0.03 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus en_noref, 10 s | ~152 créditos (estimado) | ~US$ 0.03 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus es, 13 s | ~197 créditos (estimado) | ~US$ 0.03 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus en, 17 s | ~251 créditos (estimado) | ~US$ 0.04 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus es, 17 s | ~251 créditos (estimado) | ~US$ 0.04 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full en_v1, 129 s | ~1939 créditos (estimado) | ~US$ 0.32 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full es_v1, 129 s | ~1939 créditos (estimado) | ~US$ 0.32 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full en_v1, 123 s | ~1845 créditos (estimado) | ~US$ 0.31 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full es_v1, 123 s | ~1845 créditos (estimado) | ~US$ 0.31 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full en_v1, 161 s | ~2411 créditos (estimado) | ~US$ 0.40 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full es_v1, 161 s | ~2411 créditos (estimado) | ~US$ 0.40 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full es_v2, 161 s | ~2411 créditos (estimado) | ~US$ 0.40 (preço de lista API; débito real no plano do proprietário) |

### Lote 1 — músicas completas PT/EN/ES (Au Au Ayra, Miau Miau Milo, Naná Patinhas), 2026-11-28
17 gerações (3 PT completas, 6 refrões EN/ES + 2 tomadas de teste, 6 EN/ES completas, 1 inpainting ES): **≈ US$ 3,72 (preço de lista, ~25.000 créditos)**; teto US$ 4,00. Nota: o inpainting foi contado como música inteira (pior caso). Whisper ≈ US$ 0,10. Detalhes: `reports/LOTE1_REFRAOS.md`.
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus A, 22 s | ~324 créditos (estimado) | ~US$ 0.05 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-28 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus B, 22 s | ~324 créditos (estimado) | ~US$ 0.05 (preço de lista API; débito real no plano do proprietário) |

### Lote 1 — vídeos (Au Au Ayra, Miau Miau Milo, Naná Patinhas), 2026-11-28/29
| Item | Detalhe | Custo |
|---|---|---|
| GPU — 2 pods RTX 4090 Secure (descartados: driver 595 caía para renderização por software) | 0,40 h + 0,79 h | ≈ US$ 1,07 |
| GPU — pod RTX A5000 Community (US$ 0,16/h, 32 núcleos, driver 550) | 7,01 h: render dos 3 vídeos (~1,2 s/quadro por instância, 6 instâncias; ninar ≈ 4,5 s/quadro), correção de quadros de corte, stills de miniatura | ≈ US$ 1,12 |
| **Total GPU do lote 1** | teto US$ 3,00 | **≈ US$ 2,19** |
| Toby "Roda, roda, rodou!" — 2 refrões | ElevenLabs, 2 × 21,6 s (linha automática acima) + Whisper | ≈ US$ 0,12 |
Pod encerrado (terminate) em 2026-11-29.
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full pt_v1, 123 s | ~1845 créditos (estimado) | ~US$ 0.31 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full pt_v2, 123 s | ~1845 créditos (estimado) | ~US$ 0.31 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus en, 13 s | ~189 créditos (estimado) | ~US$ 0.03 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full en_v1, 123 s | ~1845 créditos (estimado) | ~US$ 0.31 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus es, 13 s | ~189 créditos (estimado) | ~US$ 0.03 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full es_v1, 123 s | ~1845 créditos (estimado) | ~US$ 0.31 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus es_v2, 13 s | ~189 créditos (estimado) | ~US$ 0.03 (preço de lista API; débito real no plano do proprietário) |

### Correção do vídeo Naná Patinhas (movimento) + música completa do Toby, 2026-11-29
| Item | Detalhe | Custo |
|---|---|---|
| GPU — pod RTX A4500 Community (US$ 0,19/h, driver 550) | 1,21 h: prévia 5 fps, 2 renders completos (sem motion blur, ~250 quadros/min), stills de miniatura | ≈ US$ 0,23 (teto da correção US$ 0,60) |
| **Total GPU do lote 1** | | **≈ US$ 2,42** |
| ElevenLabs — Toby completo (linhas automáticas acima) | PT v1 + PT v2 (inpainting) + refrão/música EN + refrão/música ES + refrão ES v2 | ≈ US$ 1,33 (teto US$ 1,50) + Whisper ≈ US$ 0,02 |
Pod encerrado (terminate).
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full pt_v1, 110 s | ~1652 créditos (estimado) | ~US$ 0.28 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus en, 12 s | ~174 créditos (estimado) | ~US$ 0.03 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full en_v1, 110 s | ~1652 créditos (estimado) | ~US$ 0.28 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus es, 12 s | ~174 créditos (estimado) | ~US$ 0.03 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração full es_v1, 110 s | ~1652 créditos (estimado) | ~US$ 0.28 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus en_v2, 12 s | ~174 créditos (estimado) | ~US$ 0.03 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus en_v3, 12 s | ~174 créditos (estimado) | ~US$ 0.03 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus en_v4, 12 s | ~174 créditos (estimado) | ~US$ 0.03 (preço de lista API; débito real no plano do proprietário) |
| 2026-11-29 | ElevenLabs Eleven Music (music_v2_5) | 1 geração chorus en_v5, 14 s | ~206 créditos (estimado) | ~US$ 0.03 (preço de lista API; débito real no plano do proprietário) |

## Distribuição em streaming: single "Naná Patinhas" (2026-11-29). Nada foi pago
| Categoria | Item | Custo | Situação |
|---|---|---|---|
| Computação | render da capa 3000×3000 (CPU do container, cerca de 6 min) e processamento de áudio | US$ 0 | feito |
| Licença de música IA | ElevenLabs **Creator**, exigido para "Music Streaming Distribution" (Starter = Prohibited, https://elevenlabs.io/music-terms, atualizado em 09/10/2026). Preço em https://elevenlabs.io/pricing (acesso em 2026-11-29): US$ 11 no 1º mês, depois US$ 22/mês; ou US$ 99 no 1º ano (oferta "Until Dec 1"), depois US$ 220/ano | US$ 0 a 99 | **decisão do proprietário**: o plano atual não foi verificado |
| Distribuição | DistroKid Musician US$ 24,99/ano (recomendada) ou OFFstep Basic US$ 18/ano | US$ 18 a 24,99/ano | **decisão do proprietário** |
| Content ID | não contratar | US$ 0 | recomendação |
Detalhes em `distribution/RESUMO_PROPRIETARIO.md`.

### Roda, Roda, Toby (vídeo) + Pula Pula Pandora (música + vídeo), 2026-11-29
| Item | Detalhe | Custo |
|---|---|---|
| GPU — pod RTX A4500 Community (US$ 0,19/h) | 1,24 h: render Toby (~68 quadros/min, com motion blur), render Pandora (2×: 1ª passada perdida por falta de memória), correção de quadros de corte dos dois, stills de miniatura | ≈ US$ 0,24 (teto US$ 0,80 por vídeo) |
| **Total GPU do lote 1** | | **≈ US$ 2,66** |
| ElevenLabs — Pandora completa (linhas automáticas acima) | PT + EN + ES (110 s cada) + 6 refrões curtos (EN refeito: entrava 1 compasso atrasado) | ≈ US$ 0,98 (teto US$ 1,50) + Whisper ≈ US$ 0,02 |
Pod encerrado (terminate).

### Visual v2 — teste comparativo (Aditivo 04), 2026-11-29
| Item | Detalhe | Custo |
|---|---|---|
| GPU — pod RTX A4500 Community (US$ 0,19/h, driver 550.100; smoke test `nvidia-smi` + OptiX/CUDA OK) | 6,42 h: look-dev (3 quadros × 2), folhas do canon (expressões, poses, line-up, noite), render Cycles de 532 quadros 1080p (~37 s/quadro, 1 processo), encode | **≈ US$ 1,22** (teto US$ 4,00) |
| Perdas incluídas acima | ~0,5 h: processos mortos por falta de RAM (2–4 processos no pod de 30 GB) e uma rodada de quadros refeita após corrigir as pálpebras | — |
Pod encerrado (terminate). Saldo RunPod após o encerramento: US$ 4,88 (inclui gastos de outras tarefas no mesmo período). Nenhum outro serviço pago.
