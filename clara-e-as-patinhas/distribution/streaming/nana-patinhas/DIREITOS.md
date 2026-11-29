# Relatório de direitos: single "Naná Patinhas" (2026-11-29)

Isto não é parecer jurídico. Fontes oficiais lidas em 2026-11-29.

## 1. Quem fez o quê (registro honesto)
Baseado em `intellectual-property/authorship/CONTRIBUICOES_HUMANAS.md`, na nota da letra em `music/lyrics/lote1/nana-patinhas.md` e nos planos em `music/compositions/lote1/nana-patinhas/`.

| Elemento | Autoria / origem |
|---|---|
| Conceito, título "Naná Patinhas" e gancho "Nana, naná" | **proprietário** (lista de temas do Aditivo 01, item 15) |
| Personagens, marca e direção criativa (ninar, piano e ukulele, 70 BPM, ordem dos personagens) | **proprietário** (brief, aditivos e aprovação do lote) |
| Letra PT e adaptações EN/ES | **escritas com um assistente de IA, sob a direção do proprietário, e aprovadas por ele**. A nota da letra diz "Letra original do assistente sob o briefing do proprietário" |
| Melodia, harmonia, arranjo e interpretação vocal (as gravações) | **geradas por IA: ElevenLabs Eleven Music** (`music_v2_5`). song_ids: PT R36FJ7FdJc1v47YQ2CtI (refrão de referência C78sYznHoPvevnzXFLno), EN Cz0AqMgZUFzpgnO53w2J, ES h1Vaua96KfdHEKymgohn |
| Seleção das tomadas, aprovação e correções (inpainting do ES) | proprietário (aprovação) e assistente (execução) |
| Separação de voz e instrumental, montagem EN/ES e master | ferramentas: Demucs (MIT) e ffmpeg, operados pelo assistente por script |
| Capa | render 3D dos assets procedurais do projeto (Blender, GPL; os renders pertencem ao usuário) e fonte Fredoka (OFL) |

**Consequências:**
- **Não existe compositor nem intérprete humano** a declarar.
- **Não inventar nomes.** O proprietário é a única pessoa envolvida, e o papel dele é concepção, título, direção e aprovação.
- A proteção autoral de obras geradas por IA é **incerta**. Uma licença comercial de uso **não é** titularidade exclusiva garantida.

## 2. ElevenLabs: o plano permite distribuir em streaming?
Fonte: **Eleven Music Terms**, https://elevenlabs.io/music-terms ("Last updated: 09 October 2026"), acesso em 2026-11-29.

| Plano | "Music Streaming Distribution" (Exhibit A) |
|---|---|
| Free | **Prohibited** |
| **Starter** | **Prohibited** |
| **Creator** | **Permitted** |
| Pro, Scale, Business, Enterprise | Permitted |

- **§4.8(g):** "Music Streaming Distribution" é "making Output available on a music streaming platform, or authorizing or enabling any third party to do so". **Mandar para uma distribuidora (DistroKid, ONErpm) conta como distribuição.**
- **§1.5 (upgrade):** "If you upgrade to a higher-priced plan, all future use and all Output in your account at the time of the upgrade are subject to the upgraded plan." Então, **se as tomadas do Naná ainda estiverem na conta**, um upgrade para Creator antes do envio cobre essas músicas já geradas.
- **§1.5 (downgrade ou cancelamento):** "Output remains subject to the plan in effect when that Output was created." Os termos **não** exigem manter o Creator enquanto a faixa estiver no ar.
  - Leitura nossa, **não** garantida: se a faixa ficar coberta pelo Creator no momento do upgrade, voltar ao Starter depois não retira a permissão. Na dúvida, confirme com o suporte da ElevenLabs.
- **Atribuição:** não é exigida em planos pagos ("No Attribution Required").
- **§4.4:** cada usuário segue as regras de divulgação de IA de cada plataforma. **§3.4:** a ElevenLabs não garante marca d'água ou sinal de proveniência.
- **§2.2:** "as between you and ElevenLabs, you retain any and all rights in and to your Input and Output". Isso vale entre as partes; **não** garante exclusividade perante terceiros.
- **Preço** (https://elevenlabs.io/pricing, acesso em 2026-11-29, em US$, como a página mostra):
  - Creator: "$11 first month, then $22 per month".
  - Anual: "Billed yearly, $99 for the first year, then $220 a year", uma **oferta de Black Friday "Until Dec 1"**.
  - O proprietário pode ver outros valores (em euros) na conta dele.
- **Plano real da conta: NÃO verificado.**
  - O painel mostrou "€5/mês (Starter)", mas o proprietário diz ter um plano superior e cerca de 150 mil créditos. O Creator inclui 121 mil créditos por mês.
  - A API do projeto não lê isso, porque a chave não tem a permissão `user_read`.
  - O proprietário deve abrir **elevenlabs.io → Subscription** e conferir.

### Conclusão
- **Se a conta for Starter: é obrigatório fazer upgrade para Creator (ou superior) ANTES de enviar à distribuidora.** Sem isso, a distribuição em streaming é proibida pelos termos.
- Se a conta já for Creator ou superior: pode distribuir. Guarde um print da página Subscription com a data, como prova.
- **Uso no vídeo do YouTube** (sincronização com o vídeo) é outra questão, coberta por "Media Rights" desde o Starter, com a ressalva "except film, TV, radio" já registrada em `licensing/REGISTRO.md`.

## 3. Content ID do YouTube: **NÃO ativar agora**
- **O YouTube exige direitos exclusivos.** "Content eligible for Content ID" (https://support.google.com/youtube/answer/2605065, acesso em 2026-11-29) exclui, entre outros, material licenciado sem exclusividade, "sound-alike recordings" e "soundbeds or production loops". "How Content ID works" (https://support.google.com/youtube/answer/2797370) exige "exclusive rights to a substantial body of original material".
  - A licença da ElevenLabs não promete que a saída seja única, e a titularidade autoral de obra gerada por IA é incerta.
- **Risco de reivindicações indevidas.** O áudio de IA pode coincidir com músicas parecidas, geradas pela mesma ferramenta para outras pessoas. Uma reivindicação errada atinge terceiros, e "repeatedly make inaccurate claims" pode levar a ter o acesso ao Content ID desativado.
- **Risco para o próprio canal.** O Content ID poderia reivindicar o vídeo publicado do próprio proprietário e vídeos futuros que reusem a trilha.
- **Custo para pouco ganho.** A DistroKid cobra o "Social Media Pack" e fica com 20% da receita de vídeos (contrato §7.a). A OFFstep não inclui Content ID no plano Basic.
- **Quando reavaliar:** se e quando houver gravações com autoria humana clara (por exemplo, uma cantora contratada sobre composição própria), com contrato de exclusividade e parecer jurídico.

## 4. Outras plataformas e políticas (resumo; detalhes em `../../ESTRATEGIA_LANCAMENTO.md`)
- **Spotify:**
  - **"AI credits"** são adicionados pela distribuidora (https://support.spotify.com/us/artists/article/ai-credits/).
  - **"AI Persona"** é um selo para identidades de artista que parecem pessoas reais geradas por IA ("photorealistic") e as tira das recomendações (https://newsroom.spotify.com/2026-08-11/ai-persona-badges-transparency/).
    - "Clara & Paws" é uma marca de animação, não finge ser uma pessoa real. **Não declarar como cantora real.**
  - **Filtro de spam:** nada de envio em massa nem duplicatas (https://newsroom.spotify.com/2026-10-20/prioritizing-human-artistry/).
- **YouTube:** "AI generated music" que é o foco principal do vídeo **exige a divulgação** de "conteúdo alterado ou sintético" (https://support.google.com/youtube/answer/14328491). O kit já marca "Sim".

## 5. Checklist antes de enviar
- [ ] Plano ElevenLabs Creator ou superior confirmado (print da tela Subscription com data).
- [ ] Tomadas do Naná ainda na conta ElevenLabs (song_ids acima), para que o §1.5 se aplique.
- [ ] AI credits/declaração preenchidos: letra (IA, com direção humana), música (IA), voz e áudio (IA).
- [ ] Content ID **desligado** (não comprar o Social Media Pack ou equivalente).
- [ ] Nenhum compositor, intérprete, ISRC ou UPC inventado. ISRC e UPC são emitidos pela distribuidora.
