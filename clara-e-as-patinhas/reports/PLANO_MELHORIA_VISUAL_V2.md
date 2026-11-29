# Plano de melhoria visual v2 e o que foi implementado (Aditivo 04, Partes II–IV, X–XI) — 2026-11-29

Ponto de partida: `reports/AUDITORIA_VISUAL_PIPELINE.md` (nota visual honesta ~74/100; principais defeitos: personagens de peças rígidas, olhos "de óculos", pelo de feltro, bichinhos pequenos no quadro, luz sem indireta com cor Standard).
Restrição do proprietário: **sem gastos extras** (sem artista 3D, sem nuvem cara). Meios usados: Blender 4.0.2 (GPL), Python/numpy, ffmpeg e uma GPU pequena alugada no RunPod (RTX A4500, US$ 0,19/h).

## 1. Plano (por item do aditivo) e situação

| Item do aditivo | O que foi feito no v2 | Situação |
|---|---|---|
| Modelos com topologia para animar, deformação natural | Malha contínua por remesh volumétrico das peças v1 + volumes novos; pesos de deformação por distância aos ossos + suavização | **feito** (procedural, sem escultor) |
| Silhuetas melhores / "sem formas geométricas" | Bochechas, peito, ombros, coxas; pernas dos animais mais grossas; juntas sem emenda; pelo quebra a silhueta | **feito em parte** — Clara ainda tem pernas-tubo e mãos-luva |
| Olhos (córnea, íris, brilho, pálpebras) | Íris procedural, córnea de vidro com reflexo real, brilho estilizado, pálpebras sup./inf., cílios; olhos dos cães afundados | **feito** |
| Boca, expressões, biblioteca da Clara (8) | 7 formas de boca + bochechas/queixo com drivers; 8 expressões + neutro; 6 expressões dos bichinhos | **feito** (ver `documentation/BIBLIOTECA_EXPRESSOES_V2.md`) |
| Orelhas, caudas, respiração, secundária | Orelhas e cauda em cadeia com molas (sobreposição), respiração, cabelo da Clara com mola | **feito** |
| Pandora pelo volumoso em camadas | 2 sistemas de pelo (subpelo + cobertura ondulada), juba, laço sobre o pelo | **feito** |
| Ayra merle fixo | Padrão merle novo com semente fixa, gravado em `ayra_v2_markings.png` | **feito** (ainda lê "lavado" em alguns ângulos) |
| Toby dourado/cinza-aço, humor gentil | Pelo sedoso caindo, topete em pé, passinhos rápidos e giro "atrapalhado" | **feito** |
| Milo listras + bigodes, movimento felino | Listras da textura v1, bigodes presos ao focinho, bote com rebolado | **feito** (andar felino completo: falta) |
| Materiais (pele SSS, tecido) | Pele com subsuperfície e blush; trama de tecido; cabelo com mechas | **feito** |
| Luz principal/preenchimento/contorno/indireta/AO, DOF, cor | Cycles com GI real; sol + contraluz + preenchimento + luz de beleza + rebatedor quente; DOF f/2,8; Filmic MHC | **feito** |
| Noite aconchegante com rostos legíveis | Lua, céu azul-marinho, varal de luzinhas e lanterna com luz real | **feito** (still de comparação com o Naná) |
| Cenário rico em camadas | Grama de verdade (fios), flores e arbustos no primeiro plano, jardim do piloto ao fundo | **feito em parte** — fundo (casa, árvores) ainda é o do v1 |
| Câmera na altura deles, closes, legível no celular | 4 planos no teste: geral baixo, close médio da Clara, plano na altura dos bichinhos, geral final | **feito** |
| Animação orgânica | Antecipação, easing, arcos, peso (achatar/esticar), sobreposição, idle (ver `BIBLIOTECA_MOVIMENTOS_V2.md`) | **feito** (procedural) |
| Biblioteca de movimentos (15 itens) | 9 testados em movimento, 6 como pose; "correr" falta no v2 | **parcial** |
| 1080p nativo, 30 fps | Render 1920×1080 nativo, 30 fps | **feito** |
| Backup antes de mudar; canon versionado | `canon/v1_backup_2026-11-29/` (+ hashes); v2 em `canon/v2/` com CHANGELOG | **feito** |

## 2. Malhas de IA (TRELLIS) — decisão: **não usar** como base de retopologia nem como escultura
- São "moldes" de triângulos irregulares com cor por vértice, sem UV, sem laços de borda nas articulações e **sem rosto separável** (boca/pálpebras fundidas). O teste anterior já mostrou que o rig automático não levanta a pata (`reports/PERSONAGENS_ROTA.md`).
- Retopologia e pesos à mão de 5 personagens é trabalho de artista (o que o proprietário não autorizou).
- Como referência de escultura, elas puxariam a **identidade** para as imagens de IA (SDXL), que já divergem da bíblia (ex.: proporções e marcações diferentes) — o aditivo pede melhorar sem mudar a identidade.
- Melhor caminho grátis: evoluir os **próprios** bonecos v1 (que o público já viu no Naná) para malha contínua. Foi o que o v2 fez. As malhas TRELLIS continuam úteis só como referência de volume para um futuro artista. Licença (MIT) já verificada; nada delas entrou no v2.

## 3. GPU e custo
- Host anterior com `cuInit 999` e 4090 Secure com driver 595 evitados. Usado **RTX A4500 Community, driver 550.100**; smoke test antes de tudo: `nvidia-smi` + Blender detectou OptiX e CUDA.
- Cycles 1080p, 100 amostras + denoise OptiX: ~40 s/quadro com 1 processo; 2 processos em paralelo no mesmo pod (o limite de 30 GB de RAM derrubou 4 processos).
- Custo e horas reais: ver `reports/CUSTOS.md` e `reports/TESTE_VISUAL_V2.md`.
- **Projeção para um episódio de 2,5 min (4.500 quadros) no padrão v2:** ~45–50 h de GPU A4500 (~38 s/quadro medidos no teste) ≈ **US$ 9–10** por episódio (vs. US$ 0,20–0,70 no v1 EEVEE). Formas de baixar: 64 amostras, 2 GPUs por pod, render de pelo só nos planos próximos.

## 4. O que ainda exigiria investimento (se o proprietário quiser nível "estúdio")
- **Artista 3D (escultura, retopologia, rig facial com blendshapes, mãos e pelo "groomado" à mão)** para os 5 personagens: estimativa de mercado (não é cotação) **US$ 150–600 por personagem** usando o v2 como referência, ou US$ 300–1.500 do zero → **~US$ 0,8 mil–3 mil** para o elenco.
- **Animador** para cenas de atuação (não só dança na batida): ~US$ 30–80 por segundo de animação final, conforme o nível.
- **Cenário**: modelagem do jardim com mais detalhe (folhagem, materiais) — US$ 200–800.
Nada disso foi contratado.
