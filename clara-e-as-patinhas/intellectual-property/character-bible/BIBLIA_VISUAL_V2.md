# Bíblia Visual v2 — Clara e as Patinhas (Aditivo 04), 2026-11-29

**Situação:** versão **v2 candidata**. Existe, renderiza e foi testada num trecho de 17,7 s (ver `reports/TESTE_VISUAL_V2.md`). **Ainda não é canon congelado**: pela regra da Bíblia dos Personagens, o canon só vale depois da aprovação do proprietário. O v1 continua intacto (backup em `assets/characters/canon/v1_backup_2026-11-29/`) e o vídeo publicado "Naná Patinhas" não foi tocado.

Identidade de cada personagem: **igual à `BIBLIA_PERSONAGENS.md`** (nomes, espécie, cores, acessórios, olhos, paleta HEX). O v2 muda a *qualidade* (forma, pele, pelo, olhos, rosto, rig, luz), não quem eles são.

## 1. Onde estão os arquivos

| Item | Caminho | Observação |
|---|---|---|
| Construtor do elenco v2 | `scripts/blender/v2/chars_v2.py` (+ `v2lib.py`) | gera os 5 a partir dos bonecos v1 do `rendering/pilot.blend` (só leitura) |
| Elenco v2 (arquivo canônico candidato) | `assets/characters/canon/v2/cast_v2.blend` (41 MB) | **fora do git** (tamanho); recriável com 1 comando, ~3 min |
| Texturas fixas (marcações) | `assets/characters/canon/v2/textures/*_v2_markings.png` (+ orelhas/mandíbula) | merle da Ayra, listras do Milo, dourado/cinza do Toby, branco/creme da Pandora — **semente fixa, nunca regenerar com outra semente** |
| Cena de teste (jardim + elenco + luz + grama) | `rendering/v2_test.blend` (43 MB, fora do git) | `scripts/blender/v2/build_scene_v2.py` |
| Expressões e movimentos | `scripts/blender/v2/motion_v2.py` | ver `documentation/BIBLIOTECA_EXPRESSOES_V2.md` e `documentation/BIBLIOTECA_MOVIMENTOS_V2.md` |
| Folhas (expressões, poses, line-up) | `assets/characters/canon/v2/sheets/` | renderizadas no teste (Cycles) |

Recriar tudo: `blender -b rendering/pilot.blend -P scripts/blender/v2/build_scene_v2.py -- rendering/v2_test.blend assets/characters/canon/v2/cast_v2.blend`

## 2. Como os personagens v2 são construídos

1. **Malha contínua.** As peças v1 (elipsoides/cápsulas) viram *blockout*: cada grupo é unido por remesh volumétrico (voxel 2–3,5 mm) e suavizado. Resultado: pescoço, ombros, cotovelos, joelhos e patas **sem emendas de boneco**. Volumes novos dão silhueta: bochechas (Clara e bichinhos), peito, ombros e coxas dos animais; pernas dos animais 12 % mais grossas (a auditoria achou finas).
   - Clara: 4 malhas — pele (cabeça, pescoço, braços, mãos), jardineira, camiseta, cabelo. Sapatos, bolso, botões e presilha de flor são as peças v1 (copiadas).
   - Bichinhos: 1 malha de corpo (cabeça + pescoço + tronco + pernas + cauda) + orelhas e mandíbula separadas (giram nos seus ossos).
2. **Rig com pele que deforma.** Pesos calculados pela distância aos ossos permitidos para cada região e suavizados na malha. Ossos novos em relação ao v1:
   - Bichinhos: `hips` + `body` (coluna dobra), joelhos `leg_XX_lo`, cauda em cadeia `tail_0..n`, `eye_L/R` (olhar), `lidlo_L/R` (pálpebra inferior), `face` (controle).
   - Clara: `hand_L/R` (punho), `hair_back` (cabelo com movimento secundário), `eye_L/R`, `lidlo_L/R`, `face` (controle com as formas da boca).
3. **Olhos novos.** Globo com íris procedural (gradiente, fibras radiais, anel límbico, pupila — oval vertical no Milo), **córnea de vidro** (reflexos reais das luzes; não faz sombra na íris), brilho estilizado fixo, pálpebra superior e inferior (sem inclinação: a primeira versão dava cara de "bravo" e foi corrigida), cílios com "rabinho" na Clara. Olhos dos cães mais afundados no rosto (o v1 parecia "de óculos").
4. **Boca da Clara.** Malha em grade projetada no rosto, com 7 formas (sorriso, aberta, "o", risada, lábios apertados, "aww", bocejo) + bochechas que sobem e queixo que desce, tudo dirigido pelas propriedades do osso `face` (drivers). Dentes e língua só aparecem quando a boca abre.
5. **Pelo de verdade** (curvas de partícula, renderizadas no Cycles), cor tirada da textura canônica na raiz de cada fio, raiz mais escura e ponta mais clara:

| Personagem | Pelagem v2 | Comprimento (escala do modelo) |
|---|---|---|
| Ayra | pelo médio deitado para trás; franja maior no pescoço/peito, atrás das patas traseiras e na cauda; rosto curto | corpo 3 cm, cauda 4,5 cm |
| Pandora | **2 camadas**: subpelo denso em pé + pelo de cobertura longo em tufos ondulados; juba no pescoço; cauda volumosa; laço apoiado *sobre* o pelo | 4 e 6,4 cm |
| Toby | pelo **sedoso caindo para baixo** (cinza-aço no dorso, dourado no resto), barba no focinho, **topete** em pé (sistema próprio) | 5,2 cm |
| Milo | pelo curto e denso, listras da textura, **bigodes presos ao focinho** (os do v1 flutuavam) | 1,3 cm |

6. **Materiais.** Pele da Clara com subsuperfície (SSS) e blush pintado no rosto; jardineira e camiseta com trama de tecido (bump) e *sheen*; cabelo com sulcos de mecha e brilho; pelo com *sheen*.

## 3. Luz, cor e câmera (padrão v2)

- **Motor:** Cycles na GPU (OptiX), 100 amostras adaptativas + denoise OptiX, cabelo/pelo em curvas "thick". Teste: ~30–40 s por quadro 1080p numa RTX A4500.
- **Luz de dia:** sol principal quente (ângulo 3°), contraluz quente (contorno no pelo), preenchimento frio grande, **luz de beleza** suave para rostos e brilho nos olhos, **rebatedor quente** de baixo (tira o verde da grama do rosto), céu como luz ambiente, AO e luz indireta reais do Cycles.
- **Noite (para canções de ninar):** lua fria fraca, céu azul-marinho, varal de luzinhas douradas com luz real, lanterna quente perto do grupo, luz de rosto quente baixa — rostos legíveis sem grandes áreas pretas (still `night_v2`).
- **Cor:** Filmic "Medium High Contrast", exposição −0,5 (AgX foi testado e lavou os amarelos/peles; Standard estourava).
- **Câmera:** sempre na altura dos personagens (0,2 m para os bichinhos, 0,8 m para a Clara); planos médios e closes; profundidade de campo moderada (f/2,8 no plano, foco no personagem principal do plano); cortes na fronteira de compasso.
- **Cenário em camadas:** grama de verdade (fios) no palco, flores e arbustos em primeiro plano (desfocados), personagens no plano médio, jardim do piloto ao fundo (casa, balanço, casinhas, árvores, morros).

## 4. Regras de uso (para os próximos episódios)

1. Episódios **linkam/anexam** `cast_v2.blend` e nunca reconstroem os personagens; poses e expressões ficam no episódio (via `motion_v2.py`).
2. Mudança de forma, pelo, textura ou acessório = nova versão (`_v3`) com registro em `assets/characters/canon/CHANGELOG.md` e autorização do proprietário.
3. As texturas `*_v2_markings.png` são a referência das marcações (Ayra merle fixo, listras do Milo). Não gerar de novo com outra semente.
4. Render v2 = GPU alugada (CPU local inviável para pelo + Cycles). Antes de cada render: smoke test (`nvidia-smi` + detecção OptiX/CUDA no Blender). No máx. **2 processos Blender por pod de 30 GB de RAM** (4 processos estouraram a memória no teste).

## 5. Limitações honestas do v2

- **Continua sendo procedural** (sem escultor humano): rostos e mãos não têm o acabamento de um estúdio. Mãos da Clara seguem "luva" (dedos procedurais ficaram feios e foram retirados). Pernas da Clara ainda são tubos retos sob a jardineira.
- Pesos de deformação automáticos: bons para dança e pulos; em poses extremas (sentar, deitar) a malha pode amassar.
- Boca da Clara é uma "máscara" projetada no rosto (sem cavidade 3D); funciona de frente e 3/4, não de perfil.
- Merle da Ayra melhorou, mas em alguns ângulos ainda lê como manchas claras "lavadas" em vez de mesclado.
- O teste não tem animação facial dos bichinhos além de pálpebras, orelhas, mandíbula e cabeça.
