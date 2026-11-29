# Biblioteca de expressões v2 (Aditivo 04, Parte II) — o que existe de verdade

Código: `scripts/blender/v2/motion_v2.py` (`CLARA_EXPR`, `PET_EXPR`, `apply_clara_expr`, `apply_pet_expr`, `mix_expr`).
Folhas renderizadas (Cycles, GPU): `assets/characters/canon/v2/sheets/expressoes_clara.jpg` e `expressoes_bichinhos.jpg`.

## Como funciona
Cada expressão é um conjunto de **valores de controle** do rig v2 (não um desenho): pálpebra superior e inferior, sobrancelhas (altura e ângulo interno), olhar (graus), inclinação da cabeça e pesos das formas da boca. Duas expressões se misturam com `mix_expr(tabela, a, b, k)` — é assim que a Clara passa de "alegria" para "risada" sem salto. O canto (lip-sync) soma por cima: a boca abre conforme a voz e o sorriso fica por baixo.

## Clara — 8 expressões (as do Aditivo 04)

| # | Expressão | Olhos | Sobrancelhas | Boca | Cabeça / olhar |
|---|---|---|---|---|---|
| 1 | **Alegria** | pálpebra inferior sobe (olho sorridente) | levemente altas, internas para cima | sorriso largo, um pouco aberto; bochechas sobem | leve inclinação |
| 2 | **Curiosidade** | abertos | uma só sobe (esquerda) | "o" pequeno | cabeça inclinada 14°, olhar de lado |
| 3 | **Surpresa** | arregalados (pálpebras recolhem) | bem altas | "O" grande; queixo desce | cabeça para trás; brilho do olho maior |
| 4 | **Carinho** | semicerrados e sorridentes | internas para cima | sorriso fechado | inclinada para o lado, olhar para baixo |
| 5 | **Sonolência** | quase fechados (64 %) | caídas | lábios relaxados | cabeça pende para a frente |
| 6 | **Concentração** | um pouco fechados | internas para baixo (franzidas) | lábios apertados | olhar para baixo e de lado |
| 7 | **Encantamento** | bem abertos, brilho 1,6× | altas, internas para cima | "aww" (boca aberta macia) | olhar para cima |
| 8 | **Risada** | fechados em arco (superior + inferior se encontram) | altas | risada aberta (dentes + língua), bochechas e queixo | cabeça para trás |

Extra: `neutro` (base). Usadas em movimento no teste de 17,7 s: alegria (base), curiosidade, carinho, surpresa e risada.

## Bichinhos — 6 expressões

| Expressão | Pálpebras | Mandíbula | Orelhas | Cabeça |
|---|---|---|---|---|
| feliz | abertos, inferior levemente alta | entreaberta (sorriso de cachorro) | para a frente | inclinação leve |
| curioso | bem abertos | fechada | em pé, abertas | inclinação forte (18°) |
| surpreso | arregalados | aberta | para trás e abertas | para trás |
| carinho | semicerrados | quase fechada | caídas para o lado | inclinada |
| sono | quase fechados | fechada | caídas | pende |
| risada | fechados em arco | bem aberta (língua) | um pouco para trás | para trás |

Todos têm **piscar irregular** (com piscada dupla ocasional) e pequenos movimentos de olhar (`blink`, `saccade_gaze`).

## Limites
- Bichinhos não têm sobrancelhas nem boca com formas (só mandíbula): a expressão vem de olhos, orelhas e cabeça.
- Formas de boca da Clara são estilizadas e universais (sem visemas de um idioma), como pede o Aditivo 03.
- Expressões fortes de choro, raiva ou medo **não** foram criadas (fora do tom da marca para 1–3 anos).
