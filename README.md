# Econometria - MPE Insper

Trabalho 1 - Infraestrutura Ferroviaria na Africa

**Autores:** Pedro Alves, Elcio Niwa
**Periodo:** 2o trimestre 2026

## Estrutura do projeto

| Arquivo | Descricao |
|---------|-----------|
| `download_dados.py` | Baixa indicadores do Banco Mundial via API (`wbgapi`) e gera os CSVs |
| `Trabalho_Parte2_Descritiva.ipynb` | Analise descritiva: estatisticas, histogramas, correlacoes e proposta de modelo |

## Como rodar

### 1. Clonar o repositorio

```bash
git clone https://github.com/elcio-niwa/econometria-MPE.git
cd econometria-MPE
```

### 2. Criar ambiente virtual e instalar dependencias

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Isso instala automaticamente todos os pacotes necessarios: `pandas`, `numpy`, `matplotlib`, `seaborn`, `wbgapi` e `jupyter`.

### 3. Baixar os dados do Banco Mundial

```bash
python download_dados.py
```

Esse script acessa a API do Banco Mundial e gera dois arquivos CSV:

- `dados_wb_africa.csv` - todos os paises africanos, todos os anos (1990-2022)
- `dados_rail_africa.csv` - filtrado: apenas pais-ano com dados de malha ferroviaria

### 4. Rodar o notebook da analise descritiva

```bash
jupyter notebook Trabalho_Parte2_Descritiva.ipynb
```

O notebook carrega o arquivo `dados_rail_africa.csv` gerado no passo anterior e produz tabelas, graficos e a proposta de forma funcional do modelo.

## Dependencias

Listadas em `requirements.txt`:

| Pacote | Uso |
|--------|-----|
| `pandas` | Manipulacao de dados |
| `numpy` | Operacoes numericas e transformacoes logaritmicas |
| `matplotlib` | Graficos (histogramas, dispersao, evolucao temporal) |
| `seaborn` | Graficos estatisticos (boxplots, heatmaps) |
| `wbgapi` | Acesso a API do Banco Mundial |
| `jupyter` | Execucao do notebook |
