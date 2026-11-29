# Teste visual comparativo v1 × v2 (Aditivo 04, Parte XI) — 2026-11-29

**Pedido do aditivo:** sequência de 15–20 s, 1080p nativo, 30 fps, com os 5 personagens, pelo, rostos, luz cinematográfica, closes, movimento natural e cenário, comparada lado a lado com o vídeo do Naná. **Não escalar se a melhoria não for perceptível.**
**Nada foi publicado. Nenhum episódio foi re-renderizado.** O Naná publicado não foi tocado.

## O que foi feito
- **Trecho:** refrão final duplo de "Pata Pata Patatá" (master PT aprovado `music/masters/pata_pata_patata_pt_final.wav`), de 1:59,264 a 2:17,0 → **17,7 s, 532 quadros**. São exatamente os mesmos instantes do piloto, então os quadros "antes" e "depois" são comparáveis 1 a 1.
- **Imagem:** 1920×1080 **nativo**, 30 fps, Cycles (GPU, OptiX), 100 amostras + denoise, Filmic MHC. 4 planos: geral baixo (compassos 1–2) → close médio da Clara (3–4, "bate palma") → câmera na altura dos bichinhos (5–6) → geral final (7).
- **Coreografia na batida** (ver `documentation/BIBLIOTECA_MOVIMENTOS_V2.md`): pisadas nos "pa", agachar e pulo que aterrissa no "TÁ", "ta-dá" da Clara, palmas nas sílabas "pal-ma", convite para brincar dos cães, giro da Pandora, giro atrapalhado do Toby, bote do Milo; orelhas/cauda/cabelo com sobreposição; piscar e respirar.
- **Expressões em movimento:** alegria (base, cantando), curiosidade (olha os bichinhos), carinho, surpresa e risada (depois dos "TÁ" fortes); bichinhos: feliz, curioso (Milo), carinho (Pandora olhando a Clara), risada.
- **Lip-sync:** envelope da voz (mesmo arquivo universal do piloto) abrindo a boca com sorriso por baixo.

## Arquivos (fora do git: vídeos)
| Arquivo | Onde |
|---|---|
| Teste v2 (MP4 leve, ≤ 30 MB) | scratchpad `v2_test/teste_v2_pata_refrao_1080p.mp4` |
| Lado a lado piloto × v2 (MP4) | scratchpad `v2_test/comparativo_lado_a_lado.mp4` |
| Pares antes/depois (6 momentos) + Naná noite × v2 noite | scratchpad `v2_test/comparativo_*.jpg` e `reports/teste_v2/` |
| Folha de contato do teste | `reports/teste_v2/folha_contato_v2.jpg` |
| Folhas do canon v2 (expressões, poses, line-up, noite) | `assets/characters/canon/v2/sheets/` |

## Medições objetivas
**Tamanho dos personagens na tela** (altura em px de 1080, malha sem o pelo; v1 medido com o mesmo método nos mesmos instantes do piloto):

| Momento (música) | Plano v2 | Clara v1 → v2 | Ayra | Pandora | Toby | Milo |
|---|---|---|---|---|---|---|
| 2:01,2 ("TÁ" do 1º verso) | geral baixo | 512 → 920 | 245 → 358 | 193 → 277 | 156 → 210 | 154 → 252 |
| 2:05,0 (bate palma) | close da Clara | 523 → rosto ocupa o quadro | 249 → fora | 197 → fora | 162 → fora | 160 → fora |
| 2:10,2 | altura dos bichinhos | 532 → 751 (corpo cortado) | 247 → **662** | 198 → **567** | 168 → **458** | 168 → **385** |
| 2:13,1 | altura dos bichinhos | 535 → 747 | 245 → **673** | 197 → **636** | 169 → **566** | 170 → **469** |
| 2:15,9 | geral final | 538 → 862 | 240 → 384 | 196 → 260 | 170 → 183 | 173 → 254 |

Rosto de um bichinho no plano baixo: ~150–250 px (v1: ~50–60 px). Na Clara em close, os olhos têm ~200 px de largura (v1: ~45 px).

**Movimento** (diferença média entre quadros, 96×54 cinza, mesmo trecho): piloto 0,56 (mediana 0,55) → v2 2,67 (mediana 1,51; inclui os 3 cortes). O v2 se mexe ~3× mais (pulos, pisadas, giros, câmera em movimento) — adequado para música de brincar; para canções de ninar o ritmo teria de ser outro.

**Render:** RTX A4500 Community (driver 550.100, smoke test OK: OptiX + CUDA detectados), ~37 s por quadro (até 48 s nos planos com muito pelo na tela); **1 processo por vez** (2 processos estouraram os 30 GB de RAM do pod e foram mortos). 532 quadros ≈ 5,6 h de GPU; pod inteiro (look-dev, folhas, tentativas) **6,42 h ≈ US$ 1,22**. MP4 final: 1920×1080, 30 fps, 532 quadros, 17,73 s, H.264 CRF 19 (teto 12 Mb/s), AAC 256k, **19,4 MB**.

## Nota pela matriz do Aditivo 04 (só critérios visuais)
A música, a voz, a simplicidade, as versões internacionais e o preparo comercial são **os mesmos** nos dois (mesmo master), então não entram aqui. Pesos do aditivo; nota justificada.

| Critério (peso) | Piloto / Naná (v1) | Teste v2 | Justificativa |
|---|---:|---:|---|
| Carisma dos personagens (15) | 9 | **11,5** | v2: pelo de verdade (Pandora fofa em camadas, Toby sedoso com topete, Milo com bigodes no lugar), olhos com córnea e brilho, expressões legíveis (risada, carinho, surpresa), bichinhos 1,5–4× maiores na tela. Ainda perde pontos: Clara com cara de boneca de vinil (bochechas em "almofada", mãos-luva, pernas-tubo), merle da Ayra com aspecto de manchas lavadas, olhos fechados formam "bolinhas" |
| Animação (10) | 5 | **6,5** | v2: antecipação, pulo que aterrissa no "TÁ", achatar/esticar, orelhas/cauda/cabelo atrasados (molas), giros com contragiro, piscar irregular, pele que dobra. Continua procedural (sem atuação de animador); patas sem IK; Clara tem pouca variação de pose |
| Luz e arte (10) | 6 | **8** | v2: luz indireta real, contraluz no pelo, rostos com luz de beleza, profundidade de campo, grama de fios e primeiro plano; cor Filmic sem estourar. Fundo (casa, árvores, casinhas) ainda é o v1 de primitivas; o still noturno lê mais como "anoitecer" do que noite fechada |
| Sincronia (5) | 4 | **4** | mesma grade de batidas; acentos visuais (pulos, palmas) caem nas sílabas; lip-sync continua estilizado (envelope da voz) |
| Técnica de vídeo (5) | 4 | **4,5** | ambos 1080p nativos e limpos; v2 com denoise sem ruído visível nos quadros conferidos e sem rastro nos cortes; custo de render ~10× maior |
| **Subtotal visual (45)** | **28 (62 %)** | **34,5 (77 %)** | |

**O que não deu para julgar aqui:** reação de crianças de 1–3 anos; legibilidade num celular real; como fica depois da recompressão do YouTube; cintilação fina do pelo em telas grandes (conferida só por amostragem de quadros e pela folha de contato, não por revisão quadro a quadro).

## Veredito honesto
- **A melhoria é perceptível**, sobretudo nos bichinhos (pelo, olhos, tamanho na tela), na luz e no enquadramento — basta ver `comparativo_04_t330.jpg` e `comparativo_05_t416.jpg`. Pelos critérios visuais: **62 % → 77 %**.
- **Não é nível de estúdio competitivo (meta ≥ 90)**. Os limites restantes são de *modelagem* da Clara e de *atuação*, que procedural + GPU barata não resolvem: rosto e mãos precisariam de escultura e rig facial feitos por um artista 3D (~US$ 0,8–3 mil para o elenco, estimativa de mercado, não cotação) e cenas de atuação de um animador.
- **Custo:** o padrão v2 custa ~38 s de GPU por quadro → um episódio de 2,5 min ≈ 45–50 h de RTX A4500 ≈ **US$ 9–10** (v1: < US$ 1). Dá para cair pela metade com 64 amostras e pelo mais leve nos planos abertos.
- **Recomendação:** o proprietário assiste ao `comparativo_lado_a_lado.mp4` e decide: (a) aprovar o v2 como canon e refazer "Pata Pata Patatá" no padrão v2 (~US$ 10 de GPU), (b) pedir uma rodada v2.1 grátis focada na Clara (rosto sem "almofadas", mãos com dedos de verdade, pernas com joelho visível) antes de escalar, ou (c) autorizar artista 3D. Nenhum episódio foi refeito.
