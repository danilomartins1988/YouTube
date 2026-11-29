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

**Render:** RTX A4500 (driver 550, OptiX), ~37–48 s por quadro (pior nos planos com muito pelo na tela), 1 processo por vez (2 processos estouram os 30 GB de RAM do pod). Total do teste: _ver abaixo_.

## Nota pela matriz do Aditivo 04 (só critérios visuais)
A música, a voz, a simplicidade, as versões internacionais e o preparo comercial são **os mesmos** nos dois (mesmo master), então não entram aqui. Pesos do aditivo; nota justificada.

| Critério (peso) | Piloto / Naná (v1) | Teste v2 | Justificativa |
|---|---:|---:|---|
| Carisma dos personagens (15) | 9 | _ | _ |
| Animação (10) | 5 | _ | _ |
| Luz e arte (10) | 6 | _ | _ |
| Sincronia (5) | 4 | _ | _ |
| Técnica de vídeo (5) | 4 | _ | _ |
| **Subtotal visual (45)** | **28 (62 %)** | _ | |

## Veredito honesto
_(preenchido após assistir ao vídeo final)_
