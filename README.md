# 🏢 Automação de Consulta de CNPJ (API + SQLite + Excel)

Aplicação web desenvolvida em **Python** para automação de consulta cadastral de empresas em tempo real via **API REST (BrasilAPI)**, com tratamento de dados em **JSON**, persistência em banco **SQLite** e exportação automatizada de relatórios em **Excel (`.xlsx`)** e **CSV**.

🚀 **Acesse a aplicação online:** [Abrir Automação de CNPJ](https://automacao-api-cnpj-hh7u2gvxt9mpf56n3afcgi.streamlit.app/)

## 🎯 Funcionalidades
* **Consumo de API Real:** Requisições HTTP (`GET`) na BrasilAPI com validação de formato (Regex) e tratamento de erros de rede ou CNPJs inexistentes.
* **Tratamento de JSON:** Extração e padronização de Razão Social, Nome Fantasia, Situação Cadastral, Município/UF, CNAE Principal e Capital Social.
* **Persistência em Banco de Dados:** Armazenamento automático do histórico de consultas em **SQLite** (`empresas.db`) com registro de data/hora e opção de exclusão.
* **Exportação de Relatórios:** Download instantâneo da base consultada em **CSV** ou **Excel (`.xlsx`)** prontos para análise ou importação em ERPs.

## 🛠️ Tecnologias Utilizadas
* **Python:** Lógica principal e separação em módulos (`app.py`, `api_service.py` e `database.py`).
* **Requests & Regex:** Consumo de API REST e higienização de entradas.
* **SQLite:** Banco de dados relacional leve para histórico local.
* **Pandas & OpenPyXL:** Manipulação de dados e geração de planilhas Excel em memória.
* **Streamlit:** Interface web interativa e deploy em nuvem.

## 📂 Estrutura do Projeto
```text
automacao-api-cnpj/
├── app.py              # Interface web, métricas e exportação CSV/Excel
├── api_service.py      # Integração com a BrasilAPI e tratamento do JSON
├── database.py         # Conexão SQLite e operações de banco de dados
├── empresas.db         # Banco de dados com consultas de exemplo
├── requirements.txt    # Dependências para deploy
└── README.md           # Documentação do projeto