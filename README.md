# Calculadora Fiscal Pro — Neon Edition

Aplicativo desktop para cálculo automático de tributos sobre notas fiscais de serviço, com interface moderna (tema neon) construída em Python + CustomTkinter.

A ferramenta calcula, a partir do valor bruto do serviço, os tributos **próprios** e **retidos**, retornando o **valor líquido** a receber — automatizando uma tarefa recorrente do dia a dia fiscal/financeiro.

## ✨ Funcionalidades

- Cálculo de **ISS (3%)**, **PIS próprio (1,65%)**, **COFINS próprio (7,6%)**, **IR retido** e **CSRF retido (4,65%)**.
- Alíquota de **IR variável conforme o tipo de cliente**: Privado (1,5%) ou Público (1,2%).
- Cálculo do **valor líquido** (bruto − retenções de IR e CSRF).
- **Parser de valores robusto**: aceita tanto o formato brasileiro (`10.000,00`) quanto o americano (`10,000.00`).
- **Validação de entrada** com tratamento de erro para valores inválidos.
- Formatação de saída em **moeda brasileira (R$)**.
- Interface responsiva com **barra de progresso animada** (execução em thread separada para não travar a UI).

## 🛠️ Tecnologias

- **Python 3**
- **CustomTkinter** (interface gráfica)
- `threading` (animação não bloqueante)

## ▶️ Como executar

```bash
# 1. Instalar a dependência
pip install -r requirements.txt

# 2. Rodar o aplicativo
python calculadora_fiscal_neon.py
```

## 📋 Regras de cálculo

| Tributo | Alíquota | Tipo |
|---|---|---|
| ISS | 3% | Próprio |
| PIS | 1,65% | Próprio |
| COFINS | 7,6% | Próprio |
| IR | 1,5% (Privado) / 1,2% (Público) | Retido |
| CSRF | 4,65% | Retido |

> **Valor Líquido = Valor Bruto − (IR Retido + CSRF Retido)**

## 📌 Observações

Projeto desenvolvido para uso prático no dia a dia, como parte de um portfólio de automações em Python aplicadas à área fiscal/financeira e de dados.

> As alíquotas são parametrizadas no código e podem ser ajustadas conforme a legislação vigente e o enquadramento tributário aplicável.
