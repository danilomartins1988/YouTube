# QC: Naná Patinhas 1 Hora (PT), 2026-11-29

Escopo definido pelo proprietário: **repetir o vídeo publicado**, sem música nova, sem cenas novas e **apenas em português** (sem faixas EN/ES). Nada publicado. O vídeo e o kit originais (`youtube-kit/nana-patinhas/`) não foram alterados; o MP4 publicado foi só lido como fonte.

## Entregas (scratchpad da sessão, pasta `nana_1h/`, fora do git)
| Item | Arquivo | Tamanho |
|---|---|---|
| Vídeo 1 h | `nana-patinhas_1h_pt_1080p.mp4`: 1920×1080, 30 fps, H.264 High (CRF 31, preset slow, tune animation, GOP 3 s), AAC 192k 48 kHz | **325 MB** (refeito em CRF 31 + AAC 192k a partir do WAV, para caber no limite de envio; loudness −14,0 LUFS, pico −1,3 dBFS, sem banding visível) |
| Prévia | `nana_1h_preview.mp4`: 60 s, 720p, de 2:21,7 a 3:21,7 (passa pela 1ª emenda) | 4,6 MB |
| Miniaturas | `thumb_1h_pt.jpg` ("1 HORA" + "NANÁ PATINHAS", lua e estrelas) e `thumb_1h_universal_notext.jpg`, 1280×720; cópias em `thumbnails/lote1/nana-patinhas-1h/` | 90 kB / 61 kB |
| Kit | `youtube-kit/nana-patinhas-1h/KIT.md` (só PT) | |
| Scripts | `scripts/lote1/nana_1h/` (`encode_units.sh`, `build_audio.py`, `assemble.sh`, `thumbnail.py`) | |

## Montagem
- 22 repetições de 4.852 quadros (161,733 s) = **106.744 quadros, 59:18,13**. O áudio usa o WAV PT aprovado do Studio cortado em exatamente 7.763.200 amostras por repetição (os 32 amostras a mais eram silêncio), então áudio e vídeo têm o mesmo período, sem deriva acumulada.
- Só duas unidades foram codificadas (cerca de 2 min cada, CPU): `U` (repetição com dissolve smoothstep de 45 quadros, do jardim à noite para o 1º quadro da próxima repetição, durante o silêncio final da música) e `LAST` (fade-out de 6 s em imagem e som). O arquivo final é concatenação sem recodificar (21 × U + LAST) e mux do áudio: cerca de 5 s.
- Emenda de áudio: o fim de cada repetição já é silêncio digital; cada repetição começa com fade-in de 10 ms (o master começa numa amostra diferente de zero).
- Correção feita durante o trabalho: a 1ª montagem perdia 1 quadro por repetição (filtro `fps` no fim do grafo), o que daria 0,7 s de dessincronia no fim. Refeito com `setpts=N/30/TB`; contagem final 106.744 quadros, confirmada.

## Medições (arquivo final, decodificação completa)
| Verificação | Resultado |
|---|---|
| Duração | vídeo 3558,133 s, áudio 3558,133 s (diferença < 1 ms) |
| Loudness integrado | **−14,0 LUFS** (LRA 2,7 LU) |
| Pico real | **−1,4 dBTP** |
| Loudness por repetição (média do short-term) | −14,47 a −14,62 LUFS; máximo short-term −11,2 em todas: idênticas, nenhum salto |
| Sincronia | onset da música por correlação nas repetições 1, 2, 12 e 22: **0,0 ms** de erro; quadro no início das repetições 12 e 22 = quadro 0 da fonte (PSNR 37,6 e 38,9 dB, só perda de compressão) |
| Cliques nas emendas | maior salto entre amostras ±5 ms na emenda: 0,004 (contra 0,146 dentro da música); 1,5 s antes da emenda o pico é −48 dBFS |
| Congelamento (freezedetect −60 dB, > 2 s) | **nenhum** em 59:18 |
| Tela preta (> 0,2 s) | só 0,57 s no fim (3557,5 s em diante), parte do fade-out final, intencional |
| Erros de decodificação | 0 |
| Banding/blocagem | quadro noturno (150 s) comparado com a fonte em 1:1: sem banding visível; não foi preciso grão |
| Tempo de processamento | encode das 2 unidades ≈ 6 min; áudio 1,5 min; montagem 5 s; QC completo 5,3 min. Nenhum serviço pago, nenhuma GPU, **0 créditos ElevenLabs**, nenhum Whisper (não há voz nova) |

## Nota honesta: 70/100 como produto "1 hora para dormir"
O que funciona: música aprovada intacta, volume perfeitamente estável, sincronia exata, emendas sem clique, sem flash e sem tela preta, arquivo leve (325 MB) e montagem reprodutível em minutos.
Fraquezas conhecidas:
1. **É a mesma música 22 vezes.** Não há arco de sono (variações instrumentais mais calmas, final mais suave); o vídeo não "desacelera" ao longo da hora. Risco real com a política de **conteúdo repetitivo** do YouTube para monetização (ver kit, seção 5).
2. **A cada 2:42 a imagem clareia:** o vídeo publicado termina à noite e começa no fim de tarde, então cada emenda é um dissolve de 1,5 s de noite para fim de tarde. É suave, mas para um bebê dormindo com a tela ligada é uma mudança de luz recorrente. Para o uso "tela desligada" não importa.
3. **A música volta logo:** depois de ~1,5 s de silêncio, a próxima repetição começa já no volume normal (como no vídeo original). Não há susto (sem transiente acima do nível da própria música), mas uma pausa maior ou um fade-in mais longo seria mais gentil. Mudar isso alteraria a duração e a sincronia com o vídeo publicado; ficou como está, por decisão de "só repetir".
4. Faixas EN/ES não foram feitas (decisão do proprietário).

## Disco
Espaço livre antes: 1,7 GB. Apagados só intermediários do scratchpad: `v2_test/cmp/` (16 PNG de comparação, 36 MB), `chars/tt/` (48 PNG de turntable TRELLIS, 21 MB) e 8 `chars/*_trellis.ply` de teste (≈ 117 MB). Depois da entrega: 1,2 GB livres. Os intermediários desta tarefa (`nana_1h/work/`: 2 unidades de vídeo e o áudio AAC, 150 MB) ficam guardados para remontar sem recodificar.
