# Guia passo a passo: cadastrar e enviar "Naná Patinhas" à distribuidora

Para o proprietário. **Ninguém do projeto cria contas, paga ou envia nada por você.**
- As telas mudam com frequência: os nomes dos botões abaixo são aproximados. Se algo não bater, siga a tela e anote a diferença aqui.
- As páginas de ajuda marcadas como *extrato de busca* não puderam ser lidas diretamente pela nossa ferramenta. **Confira-as antes de pagar.**

## Passo 0: antes de tudo (obrigatório)
1. **ElevenLabs:** entre em elevenlabs.io, vá em **Subscription** e veja o plano.
   - **Starter:** a distribuição em streaming é **proibida** ("Music Streaming Distribution: Prohibited"). Faça upgrade para **Creator** (ou superior) **antes** do envio.
   - Pelos termos (§1.5), o upgrade passa a valer também para as músicas que já estão na sua conta.
   - Em 2026-11-29, a página de preços mostrava: Creator "$11 first month, then $22 per month", ou anual "$99 for the first year, then $220 a year" (oferta "Until Dec 1").
2. Tire um **print da tela Subscription** com a data e guarde em `intellectual-property/licensing/` (só a imagem, **sem** chaves nem dados de cartão).
3. Confirme que as músicas do Naná ainda aparecem no histórico da ElevenLabs.

## Passo 1: escolher a distribuidora
Recomendação: **DistroKid, plano Musician (US$ 24,99/ano)**. Alternativa: **OFFstep Basic (US$ 18/ano)**. Comparativo em `../../COMPARATIVO_DISTRIBUIDORAS.md`. **Não use CD Baby** (recusa IA) **nem TuneCore** por enquanto.

## Passo 2A: DistroKid
1. Acesse distrokid.com → **Sign up**.
   - Use o seu nome legal e o seu e-mail.
   - Dados fiscais: distribuidoras dos EUA costumam pedir um formulário fiscal para estrangeiros (W-8BEN). **Não verificado** para a DistroKid; preencha só o que a tela pedir, com os seus dados reais.
2. Escolha **Musician** (1 artista). Na hora do pagamento, **não marque extras**, principalmente:
   - **"YouTube Content ID" / "Social Media Pack": NÃO** (ver `DIREITOS.md` §3);
   - "Leave a Legacy", "Store Maximizer" e outros: opcionais, **não necessários**.
3. **Upload** (um single por vez; comece pelo PT):
   - **Artist / band name:** `Clara & Paws` (exatamente assim, nas três faixas).
   - **Number of songs:** 1 (single).
   - **Release date:** `2026-12-18`, ou outra data **com pelo menos 2 semanas de antecedência**.
   - **Record label:** `Clara Kids Studios`, se o campo existir no seu plano.
   - **Lojas:** todas as padrão (Spotify, Apple Music, Amazon, Deezer, YouTube Music, TIDAL etc.).
   - **Cover art:** `cover/nana-patinhas_cover_pt_3000.png`.
   - **Song title:** `Naná Patinhas` (com acento).
   - **Audio file:** `audio/dist_44k16/nana-patinhas_pt_44k16.wav` (no scratchpad `single_nana/audio/dist_44k16/`).
   - **Language:** Portuguese. **Explicit:** No. **Instrumental:** No.
   - **Genre:** Children's Music (secundário: o que houver de mais próximo de "Lullabies").
   - **Songwriter(s):** a DistroKid pede o **nome legal real** de quem escreveu. Leia `METADADOS.md` → "Créditos": preencha com o seu nome **somente** se concordar com a descrição honesta (conceito, título e direção seus; letra escrita com assistente de IA). **Nunca** coloque um nome inventado.
   - **AI credits / "Was AI used?":** **Sim**. Marque:
     - IA na **letra**;
     - IA na **composição musical**;
     - IA no **áudio todo** (vocais e instrumentos).
     - Se perguntar a ferramenta: ElevenLabs Eleven Music.
   - **Lyrics:** cole `lyrics/nana-patinhas_pt.txt`, se houver campo (ou envie depois pelo Spotify/Musixmatch).
   - **ISRC:** deixe a DistroKid gerar. **UPC:** a DistroKid gera.
   - Aceite as declarações só se forem verdadeiras: direitos de distribuição (exigem o plano Creator ou superior da ElevenLabs), sem imitação de artista, sem samples de terceiros.
4. Depois do envio, anote o **ISRC** e o **UPC** em `METADADOS.md` e em `music-catalog/CATALOGO_MUSICAL.md`.
5. Repita para o **EN** ("Nana, Little Paws", idioma English, capa EN, data 2027-01-08) e o **ES** ("Nana, Patitas", idioma Spanish, capa ES, data 2027-01-15). O artista é **sempre** `Clara & Paws`.
   - Na DistroKid, cada envio é um lançamento separado; o plano anual cobre todos.

## Passo 2B: OFFstep (alternativa)
1. offstep.com → criar conta → plano **Basic** (US$ 18/ano, 1 artista).
2. No envio, preencha os mesmos campos do passo 2A.
3. Na **declaração de IA**, escolha **"Fully AI-Generated"**.
   - A ONErpm/OFFstep tem 4 níveis, e a declaração é obrigatória ("mandatory step").
   - Declaração incorreta leva a rejeição imediata (https://blog.onerpm.com/tips-tricks/ai-content-policy/).
4. Lembre-se: YouTube, TikTok e Meta pagam 80% na OFFstep.

## Passo 3: Spotify for Artists (grátis)
1. Quando o lançamento aparecer como "entregue", acesse artists.spotify.com e reivindique o perfil **Clara & Paws**. Algumas distribuidoras oferecem um atalho para isso.
2. Em **Music → Upcoming**, faça o **pitch** de "Naná Patinhas":
   - pelo menos **7 dias antes** (de preferência 2 a 3 semanas);
   - uma música por vez;
   - sem garantia.
3. Preencha gênero, humor (calmo, dormir), instrumentos (piano, ukulele), idioma (português) e uma descrição honesta, mencionando o uso de IA.
4. Perfil:
   - foto: a imagem do canal (`assets/branding/global/profile_800.png`);
   - bio: textos de `METADADOS.md`, incluindo a frase de transparência sobre IA.

## Passo 4: Apple Music for Artists e YouTube
- Apple Music for Artists: reivindique o perfil depois da entrega.
- YouTube Music:
  - a distribuidora gera "faixas de arte" num canal "Clara & Paws – Topic";
  - mais tarde, o canal oficial pode virar **Canal Oficial de Artista** (pedido via distribuidora; requisitos não verificados);
  - **não** ative o Content ID;
  - o vídeo já publicado **não muda**.

## Passo 5: depois do lançamento
- Crie as playlists próprias descritas em `../../ESTRATEGIA_LANCAMENTO.md` §2, com curadoria real.
- Nunca compre plays, seguidores ou playlists.
- Registre os custos pagos (ElevenLabs e distribuidora) em `reports/CUSTOS.md`.
