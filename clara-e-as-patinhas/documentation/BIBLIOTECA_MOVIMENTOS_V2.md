# Biblioteca de movimentos v2 (Aditivo 04, Parte IV) — o que existe de verdade

Código: `scripts/blender/v2/motion_v2.py` (rig v2). Uso: cada função soma rotações/deslocamentos num acumulador (`Acc`) a cada quadro; a coreografia de um episódio chama as funções na grade de batidas da música (exemplo completo: `scripts/blender/v2/test_chorus.py`).

## Regras de animação embutidas
- **Antecipação:** o pulo agacha 0,18 s antes de sair do chão; a palma abre os braços antes de bater; o giro começa com um contragiro de 18°; o bote do Milo agacha e rebola antes.
- **Easing e arcos:** nada linear; curvas suaves e saída com *overshoot* (`ease_out_back`).
- **Peso:** o corpo estica no ar e **achata ao aterrissar**, com assentamento amortecido (`damped`).
- **Sobreposição:** orelhas, cauda, cabeça dos bichinhos e cabelo da Clara seguem **molas amortecidas** calculadas sobre o movimento do corpo (`spring_track`): chegam depois e balançam.
- **Cauda em cadeia:** a onda do abanar percorre os ossos até a ponta.
- **Idle vivo:** respirar (peito/barriga), piscar irregular, olhares curtos.
- **Contato com o chão:** pisadas terminam exatamente na batida, com pequeno recuo do corpo no contato.

## Lista do Aditivo 04 e situação

Legenda: **Testado** = aparece no teste de 17,7 s; **Pose** = quadro-chave renderizado na folha de poses (`assets/characters/canon/v2/sheets/poses.jpg`), ainda não usado num vídeo; **Falta** = não existe no v2.

| Movimento | Clara | Cachorros / Milo | Situação |
|---|---|---|---|
| Palmas | `clara_arms_clap` + `clara_clap` (abre → bate na sílaba) | Milo: tapinhas de pata no ritmo | **Testado** |
| Bater o pé / pisar | `clara_stamp` | `dog_stamp` (patas da frente; Toby em tempo dobrado) | **Testado** |
| Cabeça (balanço no ritmo, inclinar) | `clara_groove`, expressões | `dog_groove`, expressões | **Testado** |
| Rabo | — | `tail_wag` em cadeia (Milo: lento, em "S") | **Testado** |
| Pular | `hop_profile` + "ta-dá" (`clara_tada`) | `dog_hop` (encolhe as patas no ar, achata ao cair) | **Testado** |
| Girar | — | `spin_angle` (Pandora; Toby com giro "atrapalhado" que balança a cabeça no fim) | **Testado** |
| Bote felino | — | Milo: agacha, rebola o quadril, pula | **Testado** |
| Convite para brincar | — | `play_bow` (Ayra, Toby) | **Testado** |
| Acenar | `clara_wave` | — | Pose |
| Andar | `clara_walk` | `dog_walk` (pares diagonais) | Pose (ciclo existe; falta deslocamento no cenário) |
| Correr | — | — | **Falta** (no v2; o v1 tinha) |
| Sentar | `clara_sit` | `dog_sit` | Pose |
| Deitar | — | `dog_lie` | Pose (still noturno) |
| Abraçar | `clara_hug` | — | Pose |
| Espreguiçar / bocejar | `clara_stretch` + boca `yawn` | — | Pose |
| Dormir | expressão `sonolencia` + sentar | `dog_lie` + `sono` | Pose (still noturno) |
| Esconder | `clara_hide` (mãos nos olhos) | deitar + olhos fechados | Pose |

## Coreografias reutilizáveis (padrões)
- **"Pata, pata, patatá"** (refrões): pisadas nos "pa", agachar no "ta", pulo que aterrissa no "TÁ" (4º tempo), "ta-dá" da Clara, latido feliz (mandíbula) dos bichinhos.
- **"Bate palma, bate o pé"**: duas palmas nas sílabas "pal-ma", convite para brincar dos cães, pulinhos da Pandora, pisada no "pé".
- Variação por personagem: Ayra pula mais alto (atlética), Pandora gira (pulinhos e giros), Toby faz passos rápidos e um giro engraçado, Milo dá o bote.

## Limites
- Movimentos **procedurais** (fórmulas), não *keyframes* de um animador: bons para dança na batida; para atuação/encenação mais rica (histórias) seria preciso animação à mão.
- Sem simulação física de pelo/cabelo (as molas imitam a sobreposição); sem colisão entre personagens.
- Pés/patas não têm IK: em terreno inclinado podem afundar ou flutuar (o palco é plano).
