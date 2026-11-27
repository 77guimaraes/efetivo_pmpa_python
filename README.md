# 🐍 Tratamento e Extração de Dados — Efetivo PMPA

Conjunto de scripts em Python desenvolvidos para automatizar a extração, padronização e consolidação de dados referentes ao efetivo, unidades operacionais e municípios de atuação da Polícia Militar do Pará (PMPA).

## 🛠️ Tecnologias Utilizadas

- **[Python 3](https://www.python.org/)** — Linguagem principal dos scripts de automação e tratamento de dados.
- **Manipulação e extração de dados** — Bibliotecas voltadas à leitura de arquivos, raspagem de informações e estruturação de planilhas (como `pandas`, `openpyxl` e `pdfplumber`).

## 📂 Estrutura do Projeto

```text
├── extrair_dados.py            # Extração principal dos registros de dados
├── extrair_site_orgaosExec.py  # Coleta de informações de órgãos de execução
├── extrator_UnidadesPMPA.py    # Extração e organização das unidades da PMPA
├── nomes_cidades.py            # Padronização e mapeamento de nomes de municípios
├── preencher_cidades.py        # Cruzamento e preenchimento automático de cidades na base
└── README.md                   # Documentação do projeto
```

## 🚀 Como Executar Localmente

### Pré-requisitos
- [Python 3.x](https://www.python.org/downloads/) instalado na máquina.

### Passo a passo

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/77guimaraes/efetivo_pmpa_python.git](https://github.com/77guimaraes/efetivo_pmpa_python.git)
   cd efetivo_pmpa_python
   ```

2. **(Opcional) Crie e ative um ambiente virtual:**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # Linux / macOS
   source .venv/bin/activate
   ```

3. **Instale as dependências utilizadas nos scripts:**
   ```bash
   pip install pandas openpyxl pdfplumber
   ```
   *(Instale eventuais bibliotecas adicionais importadas no topo de cada script, se necessário).*

4. **Execute o script desejado:**
   ```bash
   python extrair_dados.py
   ```

## 🔒 Privacidade e Dados

Este repositório contém **apenas o código-fonte** dos scripts de extração e tratamento. Bases de dados, planilhas originais e arquivos com informações pessoais ou institucionais não são versionados.

## 👨‍💻 Autor

Desenvolvido por **Irã Guimarães** — [GitHub](https://github.com/77guimaraes) | [LinkedIn](https://www.linkedin.com/in/iraguimaraes/)
