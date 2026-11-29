# Modelo: pacote de single para as próximas músicas (Aditivo 04 §52, lado musical)

Copie para `distribution/streaming/<slug>/` e preencha. O exemplo pronto é `streaming/nana-patinhas/`.

## 1. Áudio
- [ ] Tomada aprovada pelo proprietário. song_id e plano registrados em `music/compositions/` e `music/masters/*.response.json`.
- [ ] Stems preservados em `music/stems/` (voz e instrumental). Master em WAV.
- [ ] Medir com `scripts/distribution/analyze_master.py`:
  - meta: ~−14 LUFS integrado, ≤ −1 dBTP (casa: −1,5), PLR ≥ 10 dB;
  - sem clipagem; equilíbrio L/R dentro de ±1 dB;
  - sem aspereza (2–5 kHz bem abaixo de 200 Hz–2 kHz);
  - cauda limpa.
- [ ] **Não maximizar.** O loudnorm de 2 passagens só é aceitável se a redução de pico ficar ≤ ~2 dB. Se o modo dinâmico for exigir mais que isso, use ganho linear com limitador sobreamostrado leve, ou um alvo de loudness menor (como no instrumental do Naná).
- [ ] Na **soma de stems (versões EN/ES), somar em ponto flutuante com folga**. O EN do Naná teve 2 amostras clipadas antes do master por somar direto em 24 bits.
- [ ] Linha B (dormir): um instrumental um pouco mais baixo (−16 a −17 LUFS) é aceitável.
- [ ] Gerar 48k/24 (arquivo mestre), 44,1k/16 com dither (envio) e MP3 320 (conferência). Checksums.

## 2. Capa 3000×3000
- [ ] Render nativo (sem upscale), sRGB 8 bits, sem perfil embutido, PNG.
- [ ] Dormir: personagens dormindo, lua, tons azuis suaves. Brincar: personagens alegres com instrumentos, cores vivas.
- [ ] Só título e artista em texto. **Sem logo, URL, data ou preço** (Apple Style Guide §7.3).
- [ ] Conferir em 64 px e 300 px.
- [ ] Uma capa por idioma, se o single for por idioma.

## 3. Letras
- [ ] Texto exatamente como foi cantado (conferir com o plano e com o Whisper).
- [ ] Uma versão por idioma, em `lyrics/<slug>_<lg>.txt`.

## 4. Metadados e créditos
- [ ] Artista: Clara & Paws. Título por idioma, idioma, gênero Infantil, explícito = Não.
- [ ] **Créditos verificáveis:** conferir `intellectual-property/authorship/` e a nota da letra (quem escreveu de fato). **Sem compositor ou intérprete inventado.**
- [ ] AI credits / declaração de IA completa.
- [ ] ISRC e UPC: "a emitir pela distribuidora". Registrar em `music-catalog/` depois.

## 5. Direitos
- [ ] Plano ElevenLabs que permita "Music Streaming Distribution" (Creator ou superior), com print datado.
- [ ] Relatório de originalidade da música (`intellectual-property/originality-reports/`).
- [ ] Content ID desligado.

## 6. Lançamento
- [ ] Data numa sexta-feira, com envio 2 semanas ou mais antes.
- [ ] Pitch no Spotify 7 dias ou mais antes, uma música por vez.
- [ ] Atualizar as playlists próprias (curadoria genuína).
- [ ] Respeitar intervalos razoáveis entre singles: evitar envios em massa.
