# Calculadora de Risco Ético em Sistemas de Saúde

## Sobre o projeto

A Calculadora de Risco Ético é uma aplicação web desenvolvida para auxiliar na identificação de riscos éticos relacionados ao uso da Inteligência Artificial em sistemas de saúde.

O sistema utiliza um questionário, realiza o cálculo da pontuação de risco, apresenta recomendações e disponibiliza um dashboard para análise dos resultados.

## Acesso ao sistema

- Calculadora: https://calculadora-ee.onrender.com/
- Dashboard: https://calculadora-ee.onrender.com/dashboard

## Objetivos

- Identificar possíveis riscos éticos.
- Auxiliar na análise de privacidade e segurança.
- Avaliar transparência e supervisão humana.
- Apresentar recomendações de melhoria.
- Armazenar e analisar os resultados das avaliações.

## Tecnologias utilizadas

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- SQLite
- Git e GitHub
- GitHub Actions
- Render

## Funcionamento do sistema

1. O usuário acessa a calculadora.
2. Responde ao questionário de avaliação.
3. O sistema calcula a pontuação.
4. O risco é classificado.
5. Uma recomendação é apresentada.
6. Os resultados são armazenados no banco de dados.
7. O dashboard apresenta as estatísticas.

## Critérios de avaliação

- Uso de dados sensíveis.
- Transparência da IA.
- Testes contra vieses.
- Segurança dos dados.
- Supervisão humana.

## Metodologia de pontuação

| Resposta | Pontuação |
|----------|-----------|
| Sim | 0 |
| Parcial | 1 |
| Não | 2 |

A pontuação total varia de 0 a 10.

| Pontuação | Classificação |
|-----------|---------------|
| 0 a 3 | Baixo risco |
| 4 a 6 | Médio risco |
| 7 a 10 | Alto risco |

A metodologia pressupõe que as respostas afirmativas
representam a presença de medidas de proteção.
A redação dos critérios ainda precisa ser revisada
para garantir essa interpretação.

## Banco de dados

O sistema utiliza SQLite para armazenar:

- Identificador da avaliação.
- Respostas do questionário.
- Pontuação total.
- Classificação do risco.
- Data da avaliação.

## Dashboard

O painel apresenta:

- Total de avaliações.
- Média das pontuações.
- Quantidade de avaliações de baixo risco.
- Quantidade de avaliações de médio risco.
- Quantidade de avaliações de alto risco.
- Distribuição percentual dos riscos.
- Gráficos de barras atualizados conforme os registros.

## Arquitetura do sistema

Usuário → Interface web → Flask → Cálculo de risco
→ Banco de dados SQLite → Dashboard

## Estrutura do projeto

    calculadora-ee/
    ├── app.py
    ├── database.py
    ├── requirements.txt
    ├── README.md
    ├── templates/
    │   ├── index.html
    │   └── dashboard.html
    ├── static/
    │   └── style.css
    ├── tests/
    │   ├── test_database.py
    │   ├── test_cenarios.py
    │   └── test_dashboard.py
    └── .github/
        └── workflows/
            └── testes.yml

## Testes automatizados

O projeto utiliza unittest e GitHub Actions
para executar testes automatizados.

Resultados da execução de 09/12/2026:

- 11 testes automatizados aprovados.
- 243 combinações de respostas testadas.
- 100% de aprovação na execução.
- Tempo de execução dos testes: 0,268 segundos.

Foram realizados testes de pontuação, classificação,
armazenamento, consultas e funcionamento do dashboard.

## Como executar localmente

Clone o repositório:

    git clone https://github.com/Lucas-adin/calculadora-ee.git

Acesse a pasta:

    cd calculadora-ee

Instale as dependências:

    pip install -r requirements.txt

Execute a aplicação:

    python app.py

Acesse:

    http://127.0.0.1:5000

## Como executar os testes

    python -m unittest discover -s tests -v

## Versionamento e integração contínua

O desenvolvimento utiliza Git e GitHub para
controle de versões, commits, branches e pull requests.

O GitHub Actions automatiza a execução dos testes.

A publicação da aplicação é realizada pelo Render.

## Limitações e melhorias futuras

- Integração com sistemas externos por API.
- Recomendações individualizadas por critério.
- Exportação de relatórios em PDF.
- Revisão da metodologia de pontuação.
- Validação com profissionais especializados.
- Armazenamento persistente em produção.

## Considerações finais

A aplicação demonstra a utilização de tecnologias
de desenvolvimento web, banco de dados, análise de
dados e testes automatizados para apoiar a avaliação
de riscos éticos em sistemas de saúde.

O sistema possui finalidade acadêmica e não
substitui avaliações clínicas ou profissionais
especializados.

## Evidências do desenvolvimento

### 1. Tela inicial da calculadora

Interface principal do sistema, com acesso ao
questionário e ao dashboard de avaliações.

![Tela inicial](1%20tela-inicial.png)

### 2. Questionário de avaliação

Interface responsável pela coleta das respostas
utilizadas no cálculo do risco ético.

![Questionário](2%20questionario.png)

### 3. Dashboard de análise de dados

Painel de monitoramento com indicadores,
média de pontuação e distribuição dos riscos.

![Dashboard](3%20dashboard.png)

### 4. Testes automatizados

Execução de 11 testes automatizados com sucesso
e validação de 243 cenários simulados.

![Testes automatizados](4%20teste%20.png)

### 5. Histórico de desenvolvimento

Registro das alterações e da evolução do
sistema por meio do versionamento no GitHub.

![Histórico de commits](commits.png)
