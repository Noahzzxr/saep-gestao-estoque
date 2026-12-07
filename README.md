# SAEP – Sistema de Gestão de Estoque

Atividade SAEP: sistema web para o almoxarifado de uma fabricante de ferramentas manuais.
Cadastra produtos, registra entradas e saídas, alerta estoque abaixo do mínimo e guarda o histórico de movimentações.

**Aluno:** Noah Ben Ariel Haddad Ferreira

## Entregas

| Pasta | Entrega |
|---|---|
| [1-requisitos-funcionais](1-requisitos-funcionais/requisitos_funcionais.md) | 01 – Requisitos funcionais |
| [2-der](2-der/der_saep_db.png) | 02 – Diagrama Entidade-Relacionamento |
| [3-script-banco](3-script-banco/saep_db.sql) | 03 – Script de criação e população (`saep_db`) |
| [sistema](sistema/) | 04 a 07 – Login, tela principal, cadastro de produto e gestão de estoque |
| [5-casos-de-teste](5-casos-de-teste/casos_de_teste.md) | 08 – Casos de teste, ferramentas e ambiente |
| [6-requisitos-infraestrutura](6-requisitos-infraestrutura/requisitos_infraestrutura.md) | 09 – Requisitos de infraestrutura |

## Como executar

Requisitos: Python 3.12 e MySQL 8.0.

1. Crie o banco:
   ```
   mysql -u root -p < 3-script-banco/saep_db.sql
   ```
2. Instale as dependências:
   ```
   cd sistema
   pip install -r requirements.txt
   ```
3. Informe a senha do MySQL e rode o sistema (PowerShell):
   ```
   $env:DB_PASSWORD = "sua_senha"
   python app.py
   ```
   Variáveis opcionais: `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_NAME`.
4. Abra http://127.0.0.1:5000 e entre com `admin` / `admin123`.

Outros usuários de teste: `maria` / `maria123`, `joao` / `joao123`.

## Destaques

- Senhas guardadas como hash SHA-256.
- Lista da Gestão de Estoque ordenada com Insertion Sort (`ordenar_por_nome` em `sistema/app.py`), sem diferenciar acentos e maiúsculas.
- Saída maior que o saldo é bloqueada; entrada/saída e atualização do saldo ocorrem na mesma transação.
- Alerta automático (pop-up e faixa) quando algum produto fica abaixo do estoque mínimo.
