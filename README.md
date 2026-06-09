# 🚀 Mission Control AI

**Sistema Inteligente de Monitoramento de Missão Espacial**

---

## 👥 Equipe

| Nome | RM |
|---|---|
| Leonardo Scotti Tobias | 573305 |
| Henrique de Souza Aragão | 570529 |
| Natan Silva da Costa | 573100 |

**Missão:** Artemis Deep Scan  
**Equipe:** Grupo Orion  
**Disciplina:** Pensamento Computacional e Automação com Python  
**Professor:** Lucas Moreira  

---

## 📋 Descrição

O **Mission Control AI** é um sistema em Python que simula o monitoramento inteligente de uma missão espacial experimental. O programa analisa ciclos de monitoramento contendo dados de temperatura, comunicação, bateria, oxigênio e estabilidade, gerando alertas automáticos, classificações de risco e um relatório final da missão.

---

## 🗂️ Estrutura do repositório

```
mission-control-ai/
│
├── README.md
└── mission_control.py
```

---

## ▶️ Como executar

Requisito: Python 3.x instalado (sem bibliotecas externas).

```bash
python mission_control.py
```

---

## 🛰️ Estrutura dos dados

A matriz `dados_missao` contém 6 ciclos, cada um com 5 valores:

```
[temperatura (°C), comunicacao (%), bateria (%), oxigenio (%), estabilidade (%)]
```

| Posição | Informação | Unidade |
|---|---|---|
| 0 | Temperatura interna | °C |
| 1 | Comunicação com a base | % |
| 2 | Sistema de energia (bateria) | % |
| 3 | Suporte de oxigênio | % |
| 4 | Estabilidade operacional | % |

---

## 🔔 Regras de alerta

### Temperatura
| Condição | Classificação |
|---|---|
| < 18 °C | ATENÇÃO |
| 18 °C a 30 °C | NORMAL |
| 30 °C a 35 °C | ATENÇÃO |
| > 35 °C | CRÍTICO |

### Comunicação
| Condição | Classificação |
|---|---|
| < 30% | CRÍTICO |
| 30% a 59% | ATENÇÃO |
| ≥ 60% | NORMAL |

### Bateria
| Condição | Classificação |
|---|---|
| < 20% | CRÍTICO |
| 20% a 49% | ATENÇÃO |
| ≥ 50% | NORMAL |

### Oxigênio
| Condição | Classificação |
|---|---|
| < 80% | CRÍTICO |
| 80% a 89% | ATENÇÃO |
| ≥ 90% | NORMAL |

### Estabilidade
| Condição | Classificação |
|---|---|
| < 40% | CRÍTICO |
| 40% a 69% | ATENÇÃO |
| ≥ 70% | NORMAL |

---

## 🎯 Pontuação de risco

| Classificação | Pontos |
|---|---|
| NORMAL | 0 |
| ATENÇÃO | 1 |
| CRÍTICO | 2 |

**Pontuação máxima por ciclo:** 10 pontos (5 áreas × 2 pontos)

### Classificação do ciclo

| Pontuação | Classificação |
|---|---|
| 0 a 2 | MISSÃO ESTÁVEL |
| 3 a 5 | MISSÃO EM ATENÇÃO |
| 6 a 10 | MISSÃO CRÍTICA |

---

## ⚙️ Funções implementadas

| Função | Descrição |
|---|---|
| `analisar_temperatura()` | Classifica a temperatura e retorna alerta, pontos e descrição |
| `analisar_comunicacao()` | Classifica o sinal de comunicação |
| `analisar_bateria()` | Classifica o nível de bateria |
| `analisar_oxigenio()` | Classifica o nível de oxigênio |
| `analisar_estabilidade()` | Classifica a estabilidade operacional |
| `classificar_ciclo()` | Determina a classificação do ciclo pela pontuação total |
| `gerar_recomendacao()` | Gera recomendação automática com base nos alertas detectados |
| `analisar_tendencia()` | Compara risco do primeiro e último ciclo |
| `identificar_area_mais_afetada()` | Retorna a área com maior pontuação acumulada |
| `gerar_relatorio_final()` | Exibe o relatório consolidado da missão no terminal |
| `executar_sistema()` | Função principal que orquestra toda a execução |

---

## 📊 Saída esperada

O sistema exibe no terminal:
- Análise detalhada de cada ciclo com classificação e recomendação
- Relatório final com médias, tendência, área mais afetada e classificação final