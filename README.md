# APP---GOLD
________________________________________
1. Contextualização do Projeto
“Este projeto consiste no desenvolvimento de uma aplicação desktop, construída em Python utilizando o framework Flet, cujo objetivo é registrar iniciativas de preservação marinha. O sistema coleta dados estruturados de diferentes grupos ou indivíduos envolvidos em projetos ambientais e armazena essas informações de forma persistente em um banco de dados SQLite.”
________________________________________
2. Arquitetura Geral da Aplicação
“A arquitetura é baseada em uma abordagem monolítica, com três camadas funcionais bem definidas:
1.	Camada de Interface (UI) – construída com Flet, estruturada em dois painéis: formulário e visualização dos registros.
2.	Camada de Lógica de Aplicação (Handlers) – responsável por validação, formatação, e interação entre UI e banco.
3.	Camada de Persistência (Data Layer) – implementada utilizando SQLite3 como banco local e CSV como mecanismo de exportação.”
________________________________________
 
3. Tecnologias Utilizadas e Justificativas Técnicas
Python
Linguagem escolhida pela produtividade, legibilidade e amplo ecossistema de bibliotecas para prototipação rápida.
Flet
Framework que abstrai o Flutter e permite construção de interfaces reativas em Python.
Principais vantagens:
•	Estrutura declarativa semelhante ao Flutter/React.
•	Facilidade de construção de layouts responsivos.
•	Componentes nativos como Container, TextField, ListView e SnackBar.
SQLite3
•	Banco de dados relacional embarcado.
•	Zero configuração, alta portabilidade.
•	Excelente escolha para aplicações single-user ou desktop.
•	Suporte nativo em Python sem dependências externas.
CSV + módulo csv
•	Formato universal para exportação.
•	Abre diretamente em Excel, LibreOffice e Google Sheets.
Pathlib
•	Manipulação segura e multiplataforma de diretórios.
•	Usado para criação automática da pasta data/ e detecção do arquivo requests.db.
Datetime
•	Inclusão de timestamps para auditoria dos registros.
________________________________________
 
4. Modelo de Dados
“A tabela principal do sistema chama-se requests, contendo os seguintes atributos:”
id INTEGER PRIMARY KEY AUTOINCREMENT
nome TEXT NOT NULL
organizacao TEXT
contato TEXT NOT NULL
local TEXT NOT NULL
latitude REAL
longitude REAL
descricao TEXT
voluntarios INTEGER
data TEXT
“Esse schema foi projetado para permitir extensões futuras sem necessidade de remodelagem completa.”
________________________________________
5. Fluxo de Operação Interno
1. Inicialização
•	A função inicializar_banco() verifica a existência do arquivo requests.db.
•	Se o banco não existir, a tabela é criada automaticamente.
•	Se existir, o sistema valida se todas as colunas estão presentes.
2. Entrada de Dados
•	O usuário preenche o formulário no lado esquerdo da interface.
•	Campos obrigatórios passam por validação.
•	Função on_salvar() organiza os dados e chama inserir_registro().
3. Persistência
•	A inserção ocorre via comando SQL parametrizado:
•	INSERT INTO requests (...) VALUES (...);
•	O commit é realizado imediatamente para garantir durabilidade.
4. Atualização da Interface
•	Após a inserção, a função atualizar_lista() executa:
•	SELECT * FROM requests ORDER BY id DESC;
•	O ListView é regenerado dinamicamente com os registros mais recentes no topo.
5. Exportação
•	A função exportar_csv() percorre todos os registros e gera registros.csv dentro da pasta data/.
________________________________________
 
6. Considerações de Design e Decisões Técnicas
•	SQLite foi escolhido em vez de soluções como MySQL/PostgreSQL por se tratar de um app local e offline.
•	Flet provê uma interface moderna comparável ao Flutter sem exigir conhecimento em Dart.
•	Os formulários utilizam TextField com hints para garantir orientação clara sem poluir visualmente.
•	A interface foi ajustada para:
o	suportar grande quantidade de registros
o	evitar overflow horizontal
o	garantir scroll vertical automático
•	A aplicação foi projetada com isolamento entre UI e banco: nenhuma operação SQL é feita diretamente nos componentes visuais.
________________________________________
7. Possíveis Melhorias Futuras (Visão de Engenharia de Software)
•	Migração para arquitetura MVVM para maior desacoplamento.
•	Implementação de testes unitários para validação das funções de banco.
•	Integração com uma API REST para backup em nuvem.
•	Geolocalização automática através de API externa.
________________________________________
8. Conclusão
“O resultado é uma aplicação robusta, responsiva e extensível, escrita inteiramente em Python. Ela demonstra o uso integrado de interface gráfica moderna, banco de dados relacional, organização modular e boas práticas de arquitetura para aplicações desktop.”
________________________________________


