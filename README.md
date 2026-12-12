# EDROM — Desafio 5: Quatro Robôs

Solução do desafio de coordenação de quatro robôs do processo seletivo EDROM Behaviour.

## Implementação

- Converte as leituras polares dos quatro robôs para coordenadas globais.
- Combina as estimativas com pesos relacionados à confiabilidade observada de cada sensor.
- Usa mediana para identificar leituras discrepantes antes da fusão ponderada.
- Escolhe exatamente um atacante; os outros três são defensores.
- Aplica histerese de 0,25 m para reduzir trocas provocadas por pequenas oscilações.
- Se todos perdem a bola, mantém a última estimativa e o papel atual.

O modelo não usa nenhuma coluna terminada em `_real`; esses campos são apenas gabarito para avaliação.

## Estrutura

```text
modelos/desafio5_quatro.py
graficos/gerar_grafico_desafio5.py
apresentacao/GUIA_APRESENTACAO.md
tests/test_desafio5.py
requirements.txt
README.md
```

## Preparar os arquivos oficiais

O repositório contém somente os arquivos específicos do Desafio 5. Para executar o avaliador oficial, copie do ZIP original para a raiz deste repositório:

- `kit_candidato/conferir.py` para `conferir.py`;
- `kit_candidato/dados/quatro_robos.csv` para `dados/quatro_robos.csv` (crie a pasta `dados`).

## Executar no Windows / PowerShell

Rode um comando por vez:

```powershell
python -m pip install -r requirements.txt
python conferir.py 5
python graficos/gerar_grafico_desafio5.py
python -m unittest discover -s tests -v
```

O gerador cria `graficos/bola_real_vs_estimada.png` e `graficos/erro_por_robo.png`.

## Resultado medido no conjunto fornecido

| Métrica | Resultado |
|---|---:|
| Exatamente um atacante | 100,0% |
| Atacante é o robô mais próximo | 95,2% |
| Trocas de papel | 16,5 por minuto |
| Erro médio da posição estimada | 0,16 m |
| Cobertura da estimativa | 100,0% |

O conjunto contém dois episódios; esses números não garantem o mesmo desempenho em dados novos.

Consulte `apresentacao/GUIA_APRESENTACAO.md` para a matemática, justificativas, limitações e perguntas de entrevista.