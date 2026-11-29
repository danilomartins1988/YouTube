# Auditoria visual e do pipeline (Aditivo 04, Partes II–IV, X e XI) — 2026-11-29

Escopo: o vídeo **publicado** "Naná Patinhas" (`output/lote1/nana-patinhas_pt_1080p.mp4`, **não modificado**) e o piloto "Pata Pata Patatá" (`output/pata_pata_patata_pt_1080p.mp4`), conferidos nos arquivos, nos quadros e no código que os gerou (`scripts/blender/cp_chars.py`, `cast5.py`, `cp_motion.py`, `ep2_scene.py`, `lote1_video.py`, `pilot.py`). Nada foi inventado: cada item cita a evidência. Itens que não dá para medir aqui estão marcados como tal.

Evidências (quadros extraídos com ffmpeg, sem retoque), em `reports/auditoria_visual/`:
- `sheet_nana.jpg` — 10 quadros do Naná (3, 15, 25, 40, 60, 75, 95, 110, 130, 150 s).
- `sheet_pilot.jpg` — 9 quadros do piloto (5 a 140 s).
- `nana_t075.jpg`, `piloto_t125.jpg` — quadros inteiros 1080p.
- `audit_crops.jpg` — recortes ampliados dos 5 personagens (linha de cima: piloto 125 s; de baixo: Naná 75 s).

Backup feito antes de qualquer mudança (cópia, nada movido): `assets/characters/canon/v1_backup_2026-11-29/` com scripts, `pilot.blend`, folhas de modelo e `SHA256SUMS.txt`.

## 1. Parte visual

| Item | O que foi verificado | Constatação | Gravidade |
|---|---|---|---|
| **Modelagem** | `cp_chars.py`, recortes | Cada personagem é um **conjunto de primitivas separadas** (elipsoides, cápsulas, tubos) presas a ossos: ~60 peças na Clara, ~40 por animal. Não existe malha contínua. Pernas e braços são **cilindros retos**; joelho, cotovelo, ombro e quadril são "de boneco" (a peça gira dentro da outra). Silhueta lê como **brinquedo de encaixe** | alta |
| **Proporções** | bíblia × cena | Escala da bíblia respeitada (Clara 1,00; Ayra 0,45; Pandora 0,30; Toby 0,27; Milo 0,28). Clara tem cabeça grande e rosto bonito; o corpo é um tubo (sem cintura, mãos em "luva"). Animais com patas compridas e finas demais para filhotes estilizados (Ayra e Milo parecem "em pernas de pau" no piloto 125 s) | média |
| **Rostos** | recortes `audit_crops.jpg` | Olhos = esferas sobrepostas (íris/pupila/2 brilhos emissivos fixos), sem córnea nem reflexo real. **Pálpebras** são semiesferas da cor do pelo que giram: na Ayra aparecem como **anéis em volta dos olhos ("óculos")**; no Milo, com os olhos fechados, viram **duas bolas laranja salientes** (piloto 125 s). Boca da Clara = 3 objetos trocados por escala (sorriso / aberta / "o"); sem bochecha, canto de boca ou pálpebra inferior: o sorriso não chega aos olhos. Os animais só abrem a mandíbula. **Não há biblioteca de expressões**: `face()` tem 5 estados (happy, curious, surprised, focused, affectionate) | alta |
| **Pelo** | código + recortes | "Pelo" = 4–5 cópias da malha empurradas para fora com transparência recortada (*shells*) + textura de bolinhas. Lê como **feltro/flocado**, não como pelo. Pandora = bola branca com borda felpuda; não há volume em camadas. Merle da Ayra é ruído procedural com semente fixa (estável, mas com cara de "mancha de vaca", sem o mesclado do red merle). Toby tem dorso cinza e corpo dourado sem pelo sedoso. Milo tem listras, mas os **bigodes flutuam** fora do focinho no quadro de perfil | alta |
| **Luz** | `ep2_scene.level()` | 1 sol + 1 área de preenchimento + 1 contorno, EEVEE com AO de tela. **Sem luz indireta real** (EEVEE 4.0 sem *irradiance bake*): sombras de contato fracas, rostos "chapados". Transformação de cor **Standard** (sem curva fílmica): verdes saturados e estourados no dia (piloto: luma p95 = 252, quase branco) | alta |
| **Luz noturna (Naná)** | quadros 95–150 s, histograma | Cena escura e **sem contraste**: luma média 80/255, p5 = 59, p95 = 115 no quadro de 75 s; tudo acinzentado. Rostos legíveis só nos planos fechados. Não há grandes áreas pretas (ok), mas o céu é cinza-chapado, não azul de noite | média |
| **Sombras** | quadros | Sombras do sol suaves (cascata 4096), corretas; falta oclusão de contato sob patas e pés (personagens parecem "flutuar" levemente no piloto) | média |
| **Texturas** | código | Grama = ruído de *bump* em plano verde; cenário com materiais lisos de plástico. Personagens com texturas *bakeadas* de 128–512 px. Nenhum tecido com trama (jardineira, bandanas) | média |
| **Cenário** | quadros | Jardim existe (casa, balanço, casinhas, árvores, caminho, bola, blocos), mas em todos os planos **o terço inferior do quadro é grama vazia** (piloto 125 s: ~25–30 % da imagem). Primeiro plano quase nunca usado; fundo com árvores "bolhas" e morros lisos. Sem profundidade em camadas | alta |
| **Movimento** | código `cp_motion.py`, QC do Naná | Animação por **fórmulas na grade de batidas** (senoides somadas: respirar, abanar, pulinho). Há *easing* (`ease`, `bump`), mas não há antecipação, arco, sobreposição real nem peso: o rabo e as orelhas oscilam em fase com o corpo. Rig rígido impede *squash & stretch* e flexão de coluna. Naná v2: diferença média entre quadros 1,39 (meta 0,8–1,5) — ok em quantidade, mas os movimentos são de boneco | alta |
| **Enquadramento / câmera** | medição projetando as malhas na câmera (script `measure_v1.py`, 21 quadros) | Altura na tela (1080 px): **piloto, refrões** — Clara 512–538 px (≈ 48 %), Ayra 240–250 px (23 %), Pandora ~195 px (18 %), **Toby ~160 px (15 %), Milo ~160 px (15 %)**. **Naná** — planos abertos: Toby 122–158 px (11–15 %), Milo 126–174 px; planos fechados chegam a 400–500 px. Rosto de um animal num plano de refrão ≈ **50–60 px**: no celular, cerca de 1 cm. A câmera fica na altura da Clara (0,9–1,3 m), acima dos bichinhos | alta |
| **Sincronia** | QC do piloto/lote 1 | Grade de batidas a ≤ 12 ms; gestos podem adiantar/atrasar 0,1–0,3 s em relação à sílaba em alguns versos (limitação conhecida, documentada) | baixa |
| **Resolução** | código + espectro | Render **nativo 1920×1080** (`resolution_percentage` 100 em `level('L1M')`; quadros de 1080p com 5–7 % da energia acima da frequência de Nyquist do 720p — não é ampliação). 30 fps | ok |
| **Compressão** | ffprobe | H.264 High@5.0, yuv420p, CRF 16, GOP com B-frames; Naná 6,0 Mb/s, piloto 10,6 Mb/s; AAC 256 kb/s. Folga suficiente para a recompressão do YouTube; sem artefatos de bloco visíveis nos quadros conferidos | ok |
| **Eficiência do render** | CUSTOS.md | EEVEE 16 amostras, ~1,2 s/quadro por instância numa RTX A5000 (6 instâncias em paralelo), ninar ~4,5 s/quadro; um vídeo de 2,5 min custa **US$ 0,20–0,70** de GPU. Muito barato — o limite não é o custo de render, é a qualidade dos modelos e da luz | ok |

**Conclusão visual:** a nota honesta ~74/100 do piloto é confirmada. O que mais "denuncia" o nível de protótipo, em ordem: (1) personagens de peças rígidas com membros cilíndricos; (2) olhos/pálpebras que viram óculos ou bolinhas; (3) pelo de feltro; (4) bichinhos pequenos demais no quadro e terço inferior vazio; (5) luz sem indireta com cor Standard (dia estourado, noite cinza).

## 2. Pipeline e infraestrutura

| Recurso | Aqui (container de trabalho) | RunPod (alugado por sessão) |
|---|---|---|
| CPU | 4 vCPU | 16–144 núcleos conforme o host |
| GPU | **nenhuma** | RTX A5000/A4500 Community (US$ 0,16–0,19/h) funcionaram com driver 550; **2 pods RTX 4090 Secure com driver 595 e 1 host do ep. 002 falharam** (`cuInit` 999, EEVEE caiu para software, Cycles não rodou) |
| RAM | 15 GB | 30–60 GB |
| Disco | 252 GB, **91 % usado, ~3,7 GB livres** (o projeto tem ~2,5 GB em MP4 de saída; o scratchpad 3,6 GB) | 30 GB efêmero por pod |
| Blender | 4.0.2 do Ubuntu (apt) — **sem OpenImageDenoise e sem CUDA/OptiX** | 4.0.2 oficial (tarball): OIDN + CUDA/OptiX |
| Tempo típico | EEVEE 720p ~5,3 s/quadro; 1080p ~15 s; Cycles CPU inviável para vídeo | EEVEE 1080p 1,2 s/quadro/instância; ver teste v2 abaixo para Cycles |

**Custos de GPU já gastos:** piloto US$ 0,67; ep. 002 US$ 0,24; lote 1 US$ 2,42 (dos quais **US$ 1,07 perdidos** em hosts com CUDA quebrado). Saldo RunPod em 2026-11-29 antes desta etapa: **US$ 6,25**.

**Gargalos (em ordem de impacto):**
1. **Personagens procedurais rígidos** — é o teto de qualidade; nenhuma luz ou render corrige peças de encaixe. Custo zero para melhorar *dentro* do procedural (malha contínua, skinning, formas faciais), custo real (artista 3D) para chegar a nível de estúdio.
2. **Sem GPU local** — todo look-dev de pelo/luz real (Cycles) precisa de pod; cada iteração tem latência de upload/boot (~5–8 min) e risco de host ruim. Mitigação: smoke test obrigatório (`nvidia-smi` + detecção de dispositivos do Cycles) antes de render; evitar 4090 Secure com driver 595.
3. **Disco local apertado (3,7 GB)** — 1 min de PNG 1080p ≈ 5 GB. Mitigação: renderizar e codificar **no pod**, trazer só o MP4 e alguns PNGs.
4. **Animação por fórmula** — escala bem (um script por música), mas sem curvas de ação (antecipação, sobreposição) parece mecânica. Precisa de uma biblioteca de movimentos com essas regras embutidas.
5. Blender 4.0.2 fixo (versão do piloto): EEVEE Next (4.2) não disponível; ficar no 4.0.2 mantém reprodutibilidade, e o Cycles 4.0 já tem pelo por curvas, AgX e OIDN/OptiX.

## 3. O que não deu para julgar aqui
- Como o vídeo aparece **depois** da recompressão do YouTube (não publicamos nada; o Naná publicado é do proprietário).
- Legibilidade real em celular pequeno: estimada pela altura em pixels, não testada com crianças.
- Retenção/engajamento: sem dados de analytics nesta sessão.
