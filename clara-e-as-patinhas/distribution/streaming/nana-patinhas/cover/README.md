# Capa oficial do single "Naná Patinhas" (3000×3000)

| Arquivo | Uso |
|---|---|
| `nana-patinhas_cover_pt_3000.png` | **capa principal**, para o single em português ("Naná Patinhas") |
| `nana-patinhas_cover_en_3000.png` | single em inglês ("Nana, Little Paws") |
| `nana-patinhas_cover_es_3000.png` | single em espanhol ("Nana, Patitas") |
| `nana-patinhas_cover_instrumental_3000.png` | versão instrumental |
| `*_preview300.png`, `*_preview64.png` | conferência de leitura em tamanho pequeno |

As versões JPG (q95) ficam fora do git, no scratchpad `single_nana/cover/`.

## Como foi feita
- **Render 3D em CPU** (Blender 4.0.2, EEVEE, 48 amostras, 3000×3000 nativo, **sem upscale**, cerca de 6 min).
  - A cena é **a mesma do episódio publicado**: `scripts/blender/lote1_video.py` foi carregado sem alterações, via `scripts/distribution/cover_render.py`.
  - Quadro 4840: os cinco personagens dormindo nas almofadas e a Clara deitada no travesseiro.
  - Ajustes valem **só para a capa**:
    - céu azul-noturno;
    - lua maior, posicionada no céu da capa;
    - exposição +0,4 para os rostos ficarem legíveis à noite.
- **Texto:** só título e artista, na fonte Fredoka 700 (SIL OFL 1.1, já registrada em `licensing/REGISTRO.md`), aplicados por `scripts/distribution/cover_compose.py`.
  - **Sem logotipo, URL, data, preço ou selo**, conforme o Apple Music Style Guide §7.3 (https://help.apple.com/itc/musicstyleguide/, acesso em 2026-11-29: "Art must not contain website addresses, logos, QR codes, release dates").
  - Por isso o ícone de patinha e o "Kids Songs" do logo do canal **não** entram.
- **Nenhuma imagem de terceiros.** Tudo vem dos assets procedurais do projeto e da fonte OFL.

## Requisitos técnicos atendidos
Spotify, "Cover art requirements" (https://support.spotify.com/us/artists/article/cover-art-requirements/, acesso em 2026-11-29):

| Requisito | Situação |
|---|---|
| PNG sem perda | ✓ |
| 1:1, entre 640 e 10000 px | ✓ 3000×3000 |
| sRGB com 24 bits por pixel (RGB 8 bits) | ✓ |
| sem perfil de cor embutido e sem metadado de orientação | ✓ |
| "Don't upscale" | ✓ render nativo |
| Tamanho do arquivo | ~3,4 MB por PNG |

## Leitura em 64 px (medida)
- **Título:** legível em 64 px (creme com contorno azul-escuro e brilho suave sobre o céu escuro).
- **Artista:** legível, ainda que pequeno.
- A lua e a silhueta do grupo são reconhecíveis.
- **Limitação:** em 64 px os personagens viram figuras pequenas.
  - Enquadramentos mais fechados foram testados e cortavam a Ayra e o Milo. Ficou valendo a regra "os cinco na capa".
  - Para capas futuras, a câmera nova (Parte III do Aditivo 04) deve permitir personagens maiores.
- **Brilho médio (luma):** faixa do título 117 e cena 68 (0 a 255), ou seja, noite clara, sem grandes áreas pretas.

## Reprodução
```
SONG=nana-patinhas EXPOSURE_ADD=0.4 SKY="0.05,0.08,0.30,0.30,0.38,0.80" MOON="0.83,0.29,9,0.42" \
THUMB_CAM="-0.05,-1.38,0.36,-0.02,0.4,0.52,23" PNG16=1 \
blender -b rendering/pilot.blend -P scripts/distribution/cover_render.py -- PLATE.png 4840 3000 48
python3 scripts/distribution/cover_compose.py PLATE.png distribution/streaming/nana-patinhas/cover
```
