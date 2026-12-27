# AgroClima ETL — Previsão climática para a lavoura em Araçatuba/SP

Pipeline ETL em Python que busca a previsão do tempo de 7 dias para Araçatuba (SP) em uma API pública, organiza os dados em camadas **bronze, silver e gold** e gera indicadores úteis para decisões no campo, com foco na cultura da cana-de-açúcar.

## Pergunta do projeto

Como estará o clima em Araçatuba nos próximos 7 dias e o que isso significa para a lavoura?

## Arquitetura

API Open-Meteo → Bronze (JSON bruto) → Silver (CSV limpo) → Gold (indicadores)

| Camada | O que guarda | Formato |
|---|---|---|
| **Bronze** | Resposta bruta da API, sem nenhuma alteração | `data/bronze/clima_araçatuba.json` |
| **Silver** | Tabela limpa e padronizada: `data`, `temp_maxima`, `temp_minima`, `chuva_mm` | `data/silver/clima_araçatuba.csv` |
| **Gold** | Resumo para decisão: temperatura máxima média, chuva total da semana e dia mais quente | `data/gold/resumo_semana_gold.csv` |

## Tecnologias

- **Python 3.14**
- **requests** — consumo de API REST
- **pandas** — transformação e organização dos dados (DataFrame)
- **Open-Meteo API** — fonte pública e gratuita de dados meteorológicos, sem chave de acesso

## Como executar

    python -m venv .venv
    pip install -r requirements.txt
    python src/main.py

## Exemplo de saída

    Projeto AgroClima: Araçatuba, cultura cana-de-açúcar, previsão de 7 dias
    Temperatura máxima média da semana: 39.8 °C
    Chuva total da semana: 1.2 mm
    Dia mais quente: 2027-01-01
    Arquivo silver salvo!
    Bronze e gold, salvos!

## O que o pipeline faz, passo a passo

1. **Configuração** — cidade, cultura e horizonte de previsão definidos em variáveis.
2. **Extração (bronze)** — requisição GET à API Open-Meteo com as coordenadas de Araçatuba, pedindo temperatura máxima, mínima e precipitação diária.
3. **Transformação (silver)** — conversão do JSON em DataFrame pandas e padronização dos nomes das colunas para português.
4. **Indicadores (gold)** — cálculo da temperatura máxima média (`.mean()`), chuva total da semana (`.sum()`) e identificação do dia mais quente (`.idxmax()`).
5. **Persistência** — cada camada salva em sua pasta, em JSON (bronze) e CSV (silver e gold).

## Próximos passos

- [ ] Automatizar a execução diária (agendamento)
- [ ] Adicionar novas cidades e culturas da região
- [ ] Dashboard de visualização dos indicadores
- [ ] Alertas de calor extremo e estiagem para a lavoura
- [ ] Testes automatizados do pipeline

## Autor

**Joao Victor Mendes de Oliveira** — Engenheiro Civil em transição para Engenharia de Dados e IA, com foco em dados para o agronegócio.