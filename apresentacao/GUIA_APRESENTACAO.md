# Guia de apresentação — Desafio 5: Quatro Robôs

## Problema
Quatro robôs observam a bola de posições e orientações diferentes. Cada um fornece distância e ângulo relativos. A equipe precisa estimar uma posição global e escolher exatamente um atacante; os outros três ficam como defensores.

## Transformar para coordenadas globais
Para cada robô, com posição (x, y), orientação theta, distância d e ângulo relativo alpha:

- angulo_global = theta + alpha
- bola_x = x + d * cos(angulo_global)
- bola_y = y + d * sin(angulo_global)

As observações passam a estar no mesmo referencial e podem ser combinadas.

## Confiabilidade observada
No conjunto fornecido, os erros médios individuais foram:

| Robô | Cobertura | Erro médio |
|---|---:|---:|
| R1 | 94,0% | 0,184 m |
| R2 | 72,3% | 0,298 m |
| R3 | 55,8% | 0,345 m |
| R4 | 39,2% | 0,347 m |

O peso de cada observação é proporcional ao inverso do quadrado do erro médio. A mediana das coordenadas define um centro robusto; leituras a mais de 0,65 m desse centro são removidas antes da média ponderada. Se nenhuma leitura está disponível, a última posição estimada é mantida.

## Escolha do atacante
Calcula-se a distância entre cada robô e a bola estimada. O mais próximo é o candidato a atacante. Para evitar oscilações, ele só substitui o atacante atual se estiver pelo menos 0,25 m mais perto. A lista sempre contém um atacante e três defensores.

## Resultado medido
Execução de `python conferir.py 5` no conjunto fornecido:

- Exatamente um atacante: **100,0%**.
- Atacante é o robô mais perto: **95,2%**.
- Trocas de papel: **16,5 por minuto**.
- Erro médio da bola: **0,16 m**.
- Estimativa disponível: **100,0%** do tempo.

A base contém apenas dois episódios. Esses números são uma validação inicial, não uma garantia de generalização.

## Limitações
1. Se todos perderem a bola e ela continuar se movendo, a última posição fica desatualizada.
2. Uma observação correta muito distante das demais pode ser removida pela regra de discrepância.
3. Os pesos foram estimados com poucos dados e podem mudar em outros sensores.
4. A histerese reduz trocas, mas pode atrasar uma troca legítima.
5. A decisão usa proximidade, sem modelar obstáculos, velocidade, orientação ou estratégia tática completa.

## Alternativas
- Menor distância polar: compara números locais sem corrigir posição e orientação.
- Média simples: dá a mesma influência a sensores com erros diferentes.
- Mediana pura: robusta, mas ignora a confiabilidade individual.
- Fusão ponderada com rejeição de discrepantes: escolhida por equilibrar confiabilidade, robustez e explicabilidade.

## Perguntas para a entrevista
**Por que coordenadas globais?** Porque as leituras são relativas a cada robô e precisam compartilhar um referencial.

**Por que R1 tem maior peso?** Nos dados fornecidos, apresentou maior cobertura e menor erro médio; isso não é uma propriedade universal.

**Por que histerese?** Para evitar que pequenas oscilações troquem o atacante repetidamente.

**O que melhoraria?** Estimar confiabilidade online, considerar incerteza por leitura, prever a bola durante perdas de visão e incorporar obstáculos e critérios táticos.

## O que mais foi observado
Mais robôs aumentam a informação disponível, mas não tornam todas as observações igualmente confiáveis. A cobertura e a precisão caem de R1 para R4, então a fusão precisa considerar qualidade, não apenas quantidade.
