# Metadados por faixa: "Naná Patinhas" (proposta para a distribuidora)

Proposta de **três singles** (PT, EN e ES) do mesmo artista, mais o instrumental depois (motivos em `../../ESTRATEGIA_LANCAMENTO.md`). Os campos seguem o que as distribuidoras costumam pedir. Confirme na tela real, porque os nomes dos campos variam.

**Nunca preencher com valores inventados:**
- **ISRC e UPC:** deixar a distribuidora gerar.
- **Compositor ou intérprete humano** que não existe.

## Campos comuns às quatro faixas
| Campo | Valor proposto | Observação |
|---|---|---|
| Artista principal | **Clara & Paws** | um único perfil global (ver estratégia). Na Apple, "&" de nome de grupo é aceito ("not considered compound artists", Style Guide §2.4) |
| Artistas convidados (feat.) | nenhum | os personagens **não** são artistas separados |
| Selo / label | Clara Kids Studios | se o plano permitir personalizar o selo (não verificado na DistroKid Musician); senão, aceite o padrão |
| Gênero principal | **Infantil** (Children's Music) | |
| Subgênero | Canções de ninar (Lullabies), se existir na lista | o Apple Style Guide §2.2 cita "Lullabies" só como exemplo de nome genérico, não como lista de subgêneros. Escolha na lista da distribuidora |
| Explícito | **Não** | não marcar "Clean": a Apple só usa Clean quando existe versão explícita (§6.2) |
| Ano / ℗ | ℗ 2026 Clara Kids Studios | titular da gravação perante a distribuidora: o proprietário, sob o nome do estúdio. A proteção autoral de saída de IA é incerta (ver `DIREITOS.md`) |
| © (arte da capa) | © 2026 Clara Kids Studios | |
| Data original | 2026-11-29 (vídeo publicado no YouTube) | só se o formulário pedir "data de lançamento original"; senão, deixe em branco |
| Conteúdo gerado por IA (declaração / AI credits) | **Sim**. Letra: escrita com assistente de IA sob a direção humana do proprietário. Música/composição: IA (ElevenLabs Eleven Music). Voz e áudio: IA (ElevenLabs Eleven Music). Mixagem e master: ferramentas automáticas | DistroKid: "AI credits". ONErpm/OFFstep: nível **"Fully AI-Generated"**, porque melodia, voz e letra vieram de prompts, e a contribuição humana foi conceito, direção, seleção e aprovação. Na dúvida, declare **mais** IA, nunca menos |
| Feito para crianças | sim (público de 1 a 3 anos, com os pais) | se a distribuidora tiver um campo "for kids"; não há campo padrão confirmado |
| Content ID do YouTube | **Não** | ver `DIREITOS.md` §3 |
| Preço / territórios | padrão, mundial | |

## Faixa a faixa
| # | Título (exatamente como na capa) | Versão | Idioma da letra (código) | Duração | Arquivo para envio | Capa | Lançamento sugerido |
|---|---|---|---|---|---|---|---|
| 1 | **Naná Patinhas** | original | Português (pt) | 2:41 | `audio/dist_44k16/nana-patinhas_pt_44k16.wav` | `cover/nana-patinhas_cover_pt_3000.png` | **2026-12-18 (sex)** |
| 2 | **Nana, Little Paws** | versão em inglês | Inglês (en) | 2:41 | `audio/dist_44k16/nana-patinhas_en_44k16.wav` | `cover/nana-patinhas_cover_en_3000.png` | 2027-01-08 (sex) |
| 3 | **Nana, Patitas** | versión en español | Espanhol (es) | 2:41 | `audio/dist_44k16/nana-patinhas_es_44k16.wav` | `cover/nana-patinhas_cover_es_3000.png` | 2027-01-15 (sex) |
| 4 | **Naná Patinhas (Instrumental)** | Instrumental | sem letra ("zxx", Apple Style Guide §1.7) | 2:41 | `audio/dist_44k16/nana-patinhas_instrumental_44k16.wav` | `cover/nana-patinhas_cover_instrumental_3000.png` | **adiado**: entra num futuro álbum "Patinhas para Dormir", com outras faixas instrumentais, ou num single em 2027-01-22 |

Notas sobre títulos e versões:
- **EN e ES têm títulos próprios** (adaptações, não traduções literais), e o próprio título já identifica o idioma. **Não** acrescente "(English Version)" ao título, porque o idioma vai no campo de idioma.
  - Se a distribuidora pedir um campo "versão", use "English Version" e "Versión en Español".
- **Instrumental:** use "(Instrumental)" como versão, conforme o Apple Style Guide §3.9 e §3.16 (instrumentais devem ser indicados).
- **Duração exata:** 160,76 s (2:40,76). As lojas costumam arredondar para 2:41.

## Créditos (só verificáveis)
| Papel | Quem | Como preencher |
|---|---|---|
| Intérprete principal | Clara & Paws (nome artístico de uma marca animada; **voz gerada por IA**) | artista principal. **Não** declarar como cantora real |
| Letra (lyricist) | proprietário (concepção, título e direção; letra escrita **com assistente de IA** e aprovada por ele) | DistroKid e outras exigem um nome legal de compositor/letrista. Preencha **com o nome legal do proprietário somente se ele concordar com esta descrição** e **marque as AI credits de letra**. Não invente pseudônimos de compositor |
| Composição musical (melodia) | gerada por IA (ElevenLabs Eleven Music) | marque "AI composed the music" nas AI credits. Se o formulário exigir um nome humano em "composer", use o do proprietário **com a AI credit marcada**, ou pergunte à distribuidora. **Nunca** coloque um nome fictício |
| Produção | proprietário (direção e aprovação), com execução automatizada | opcional |
| Mixagem e master | processos automáticos (ffmpeg e Demucs) | não creditar pessoa |
| Ferramenta de IA | ElevenLabs Eleven Music | campo de texto livre ou AI credits, se houver |

**Publishing / sociedades de gestão (ECAD, ASCAP etc.): não registrar por enquanto.** A TuneCore Publishing, por exemplo, exige composição de autoria humana (extrato de busca, página oficial não acessível diretamente; verificar manualmente). Registrar como obra humana uma melodia gerada por IA seria uma declaração imprecisa. Decidir só com parecer jurídico.

## ISRC e UPC
| Faixa | ISRC | UPC |
|---|---|---|
| todas | **a ser emitido pela distribuidora no envio** | **a ser emitido pela distribuidora** |

Depois do envio, anote aqui e em `music-catalog/CATALOGO_MUSICAL.md`. Se a mesma gravação for relançada num álbum, **reutilize o mesmo ISRC**.

## Textos curtos (perfil, pitch e descrições)
- **PT:** "Uma canção de ninar bem calminha, com piano e ukulele, para a hora de dormir dos bebês. A Clara e seus amiguinhos de quatro patas se aconchegam para sonhar."
- **EN:** "A very gentle piano-and-ukulele lullaby for babies' bedtime. Clara and her four-legged friends snuggle up and drift off to dreams."
- **ES:** "Una canción de cuna muy tranquila, con piano y ukulele, para la hora de dormir de los bebés. Clara y sus amiguitos de cuatro patas se acurrucan para soñar."
- **Transparência** (bio e descrições): "Música e vozes criadas com ferramentas de IA (ElevenLabs Eleven Music), com conceito e direção do criador da Clara & Paws." / "Music and vocals created with AI tools (ElevenLabs Eleven Music); concept and direction by the creator of Clara & Paws."
