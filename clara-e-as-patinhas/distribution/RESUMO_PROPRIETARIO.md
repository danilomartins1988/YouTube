# Resumo para o proprietário: single "Naná Patinhas" no Spotify e outras plataformas (2026-11-29)

## O que já está pronto (nada foi publicado nem pago)
- **Áudio final:**
  - PT, EN e ES **sem remaster**: já estavam em −14 LUFS e −1,5 dBTP, sem distorção, e são o mesmo áudio do vídeo.
  - Instrumental **remasterizado**: estava limitado demais.
  - Arquivos WAV para a distribuidora (44,1 kHz / 16 bits), master em 48 kHz / 24 bits e MP3.
- **Capa oficial 3000×3000:** os cinco dormindo, com a lua, renderizada da mesma cena do vídeo. Uma versão por idioma, mais a do instrumental.
- **Letras finais** nos três idiomas, metadados, créditos honestos, relatório de direitos, plano de lançamento e guia de cadastro passo a passo.
- **Onde estão:**
  - `distribution/streaming/nana-patinhas/`;
  - cópia dos arquivos grandes em `scratchpad/single_nana/`.

## ⚠️ 1. ElevenLabs: confira o seu plano ANTES de qualquer envio
- Pelos **termos de música da ElevenLabs** (https://elevenlabs.io/music-terms, "Last updated: 09 October 2026", lidos em 2026-11-29):
  - **no plano Starter, a distribuição em streaming é PROIBIDA** ("Music Streaming Distribution: Prohibited");
  - ela é **permitida a partir do plano Creator**.
  - Mandar a música para DistroKid, ONErpm ou qualquer distribuidora conta como distribuição.
- **O que fazer:** abra elevenlabs.io → **Subscription** e veja o plano. **Nós não conseguimos verificar**, porque a chave do projeto não tem permissão para ler a conta.
  - **Se for Starter:** faça upgrade para **Creator** antes do envio. Pelos termos (§1.5), o upgrade vale também para as músicas que já estão na sua conta, desde que as tomadas do Naná continuem lá.
  - **Se já for Creator ou superior:** tire um print datado da tela e pode seguir.
- **Preço do Creator** na página https://elevenlabs.io/pricing, lida em **2026-11-29**, em dólar (na sua conta pode aparecer em euro):
  - mensal: **"$11 first month", "Then $22 per month"**;
  - anual: **"Billed yearly, $99 for the first year, then $220 a year"**, uma oferta de Black Friday marcada **"Until Dec 1"**. **Ela termina em 1º de dezembro**, então decida até lá se quiser o anual.
- Os termos dizem que a música feita num plano continua sob as regras daquele plano mesmo se você cancelar depois. **Interpretação nossa, não garantida:** um mês de Creator antes do envio bastaria. Na dúvida, pergunte ao suporte da ElevenLabs.

## 2. Distribuidora: escolha uma
| Opção | Custo | Por que |
|---|---|---|
| **DistroKid Musician** (recomendada) | **US$ 24,99/ano** | aceita música feita com IA, com "AI credits" que aparecem no Spotify, na Apple e no YouTube; fica com 0% do streaming; ISRC e UPC grátis. **Se parar de pagar, as músicas saem das lojas** |
| OFFstep Basic (ONErpm) | **US$ 18/ano** | mais barata e forte no Brasil; aceita IA declarada. Fica com 20% de YouTube, TikTok e Meta |
| CD Baby | — | **não aceita música feita com IA** |
| TuneCore | — | a ElevenLabs não aparece na lista oficial de ferramentas aprovadas. **Não usar por enquanto** |

Comparativo completo: `distribution/COMPARATIVO_DISTRIBUIDORAS.md`.
- Algumas páginas de ajuda (DistroKid, TuneCore, CD Baby) bloquearam a nossa leitura automática.
- Estão marcadas como "verificar manualmente". **Leia essas páginas antes de pagar.**

## 3. Custos (nada foi pago)
| Item | Mínimo | Observação |
|---|---|---|
| ElevenLabs Creator | US$ 0 (se você já tiver) · US$ 11 (1º mês) · US$ 99 (anual, oferta até 1º/12) | só se a sua conta for Starter |
| Distribuidora | US$ 24,99/ano (DistroKid) ou US$ 18/ano (OFFstep) | anual |
| Content ID | **US$ 0: não contratar** | veja abaixo |
| **Total no 1º ano** | **cerca de US$ 18 a 124** | depende do seu plano atual e das escolhas |

## 4. Decisões que são só suas
1. **Plano ElevenLabs:** confirmar e, se preciso, fazer o upgrade (de preferência até 1º/12, se quiser o anual).
2. **Distribuidora:** DistroKid (recomendada) ou OFFstep.
3. **Nome do artista:** proposta **"Clara & Paws"** em todas as plataformas e idiomas, num perfil só. "Clara e as Patinhas" continua nos títulos em português, no YouTube e na bio.
4. **Formato:** proposta de **três singles** (PT em 18/12/2026, EN em 08/01/2027, ES em 15/01/2027). O instrumental fica para um futuro álbum de ninar.
5. **Créditos de autoria (importante):**
   - O registro do projeto mostra que **a letra foi escrita com um assistente de IA, sob a sua direção, e aprovada por você**. **A melodia e a voz foram geradas pela IA da ElevenLabs.** O conceito e o título "Naná Patinhas" são seus.
   - A distribuidora vai pedir um nome legal de compositor. Use o **seu** nome só se concordar com essa descrição, e **marque sempre** os créditos de IA. **Nunca use um nome inventado.**
6. **Content ID do YouTube: recomendamos NÃO ativar.**
   - O YouTube exige direitos exclusivos.
   - Músicas de IA podem coincidir com outras parecidas e gerar reivindicações erradas, inclusive contra o seu próprio vídeo.
   - A DistroKid fica com 20% da receita de vídeos.
   - Reavaliar só quando houver gravações com autoria humana clara.
7. **Ouvir o instrumental:** ele pende 4,4 dB para o lado direito (vem do arranjo gerado). Se incomodar nos fones, dá para corrigir.

## 5. Ordem do que fazer
1. Hoje ou amanhã (até 1º/12): conferir o plano ElevenLabs e decidir o upgrade.
2. Até 04/12: criar a conta na distribuidora e enviar o single PT com data 18/12. Siga `distribution/streaming/nana-patinhas/GUIA_CADASTRO_DISTRIBUIDORA.md`.
3. Até 11/12: no Spotify for Artists, fazer o pitch de "Naná Patinhas". Isso não garante playlist, mas coloca a música no Release Radar de quem segue o perfil.
4. 18/12: lançamento. Depois, EN e ES conforme o plano.

## Políticas importantes (resumo)
- **YouTube:**
  - o vídeo continua "conteúdo para crianças";
  - a divulgação de "conteúdo alterado ou sintético" fica **Sim**, porque a música é de IA;
  - cada vídeo precisa ser realmente diferente, porque o YouTube não monetiza conteúdo "inautêntico" ou com cara de produção em massa.
- **Spotify:**
  - nada de envio em massa ou duplicado;
  - nada de comprar plays ou playlists;
  - não apresentar a Clara & Paws como uma cantora real;
  - royalties só a partir de 1.000 streams por faixa.
- **Expectativa:** a receita inicial de streaming de um artista novo costuma ser baixa. Nada aqui é promessa de ganho.
