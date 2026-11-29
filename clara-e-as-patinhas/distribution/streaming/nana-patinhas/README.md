# Pacote do single: "Naná Patinhas" (Clara & Paws)

Situação: **pronto para envio, mas NÃO enviado.** Antes, o proprietário precisa confirmar o plano ElevenLabs (Creator ou superior) e escolher a distribuidora.
O vídeo publicado no YouTube **não foi alterado**, e o áudio PT do single é **o mesmo** do vídeo (cópia bit a bit).

| Item | Onde |
|---|---|
| Masters WAV 48 kHz / 24 bits (arquivo mestre) | `audio/master_48k24/` (fora do git; cópia em scratchpad `single_nana/audio/`) |
| **WAV para a distribuidora**, 44,1 kHz / 16 bits com dither | `audio/dist_44k16/` (fora do git; idem) |
| MP3 320 kbps | `audio/mp3/` (fora do git; idem) |
| Checksums SHA-256 | `audio/SHA256SUMS.txt` |
| Avaliação técnica e decisão de remaster | `qc/AVALIACAO_TECNICA.md`, `qc/medicoes.json` |
| Letras finais, como foram cantadas (PT/EN/ES) | `lyrics/*.txt` |
| Capas 3000×3000 (PT/EN/ES/instrumental) | `cover/` (PNG no git; JPG no scratchpad) |
| Metadados e créditos verificáveis | `METADADOS.md` |
| Relatório de direitos (ElevenLabs, Content ID, plataformas) | `DIREITOS.md` |
| Plano de lançamento | `PLANO_LANCAMENTO.md` |
| Guia de cadastro na distribuidora | `GUIA_CADASTRO_DISTRIBUIDORA.md` |

| Faixa | Loudness | True peak | Observação |
|---|---|---|---|
| PT | −14,0 LUFS | −1,5 dBTP | sem remaster |
| EN | −14,0 LUFS | −1,5 dBTP | sem remaster |
| ES | −14,0 LUFS | −1,5 dBTP | sem remaster |
| Instrumental v2 | −17,1 LUFS | −1,8 dBTP | remaster com menos limitação. **Ouvir:** o instrumental pende 4,4 dB para a direita |

Duração: 2:40,76.
Reprodução do áudio: `bash scripts/distribution/build_single_audio.sh`. Capa: `cover/README.md`.
