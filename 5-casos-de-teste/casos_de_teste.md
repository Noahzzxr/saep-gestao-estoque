# ENTREGA 08 – Descritivo de Casos de Teste de Software

**Aluno:** Noah Ben Ariel Haddad Ferreira

## 8.1 Casos de Teste

Massa de dados: script `3-script-banco/saep_db.sql` (usuário `admin`, senha `admin123`).

| ID | Requisito | Pré-condição | Passos | Resultado esperado |
|---|---|---|---|---|
| CT01 | RF01 | Banco populado | Informar `admin` / `admin123` e clicar em Entrar | Abre a tela principal |
| CT02 | RF02 | Banco populado | Informar `admin` / `errada` e clicar em Entrar | Mensagem "Usuário ou senha inválidos. Tente novamente." na tela de login |
| CT03 | RF02 | — | Clicar em Entrar com campos vazios | Navegador bloqueia envio (campos obrigatórios) |
| CT04 | RF03 | Sem login | Acessar `/produtos` direto pela URL | Volta ao login com "Faça login para acessar o sistema." |
| CT05 | RF04 | Logado como admin | Abrir tela principal | Exibe "Administrador do Almoxarifado" no topo e na saudação |
| CT06 | RF05 | Logado | Clicar em Sair | Volta ao login com "Você saiu do sistema."; `/principal` passa a pedir login |
| CT07 | RF06 | Logado | Clicar nos cartões Cadastro de Produto e Gestão de Estoque e em "Voltar à tela principal" | Navega entre as telas corretamente |
| CT08 | RF07 | Logado | Abrir Cadastro de Produto | Tabela mostra os 5 produtos do script |
| CT09 | RF08 | Logado | Buscar "fenda" | Mostra só "Chave de Fenda Isolada" e "Chave Phillips Imantada" (categoria Chave de Fenda) |
| CT10 | RF08 | Logado | Buscar "xyz" | Mostra "Nenhum produto encontrado." |
| CT11 | RF09 | Logado | Cadastrar "Serrote Ágil", Serrote, Aço, peso 350,5, estoque 3, mínimo 5 | Mensagem de sucesso e produto aparece na tabela |
| CT12 | RF10 | Produto existe | Clicar Editar, mudar o nome e salvar | Mensagem "Produto atualizado com sucesso." e nome novo na tabela |
| CT13 | RF11 | Produto existe | Clicar Excluir e confirmar | Mensagem "Produto excluído." e produto some da tabela |
| CT14 | RF11 | Produto existe | Clicar Excluir e cancelar | Nada é alterado |
| CT15 | RF12 | Logado | Cadastrar com nome "ab", categoria vazia, mínimo "x" | Alerta com os erros; nada é gravado |
| CT16 | RF12 | Logado | Cadastrar com peso "-5" | Alerta "Peso deve ser um número maior que zero." |
| CT17 | RF13 | Logado | Abrir Gestão de Estoque | Produtos em ordem alfabética: Alicate Universal, Chave de Fenda Isolada, Chave Phillips Imantada, Martelo de Borracha, Martelo de Unha |
| CT18 | RF14 | Logado | Entrada de 10 un. em Martelo de Unha | Estoque passa de 40 para 50; mensagem de sucesso |
| CT19 | RF15 | Logado | Saída de 5 un. em Martelo de Unha | Estoque diminui 5; mensagem de sucesso |
| CT20 | RF15 | Logado | Saída de 999 un. em Alicate Universal | Mensagem "Saída maior que o estoque disponível (30)."; estoque não muda |
| CT21 | RF16 | Logado | Registrar movimentação com data futura | Mensagem "A data da movimentação não pode ser futura." |
| CT22 | RF17 | Logado | Editar estoque mínimo de um produto para 50 | Valor salvo e exibido na tabela |
| CT23 | RF18 | Dados do script | Abrir Gestão de Estoque | Alerta automático listando Martelo de Borracha e Chave Phillips Imantada; linhas destacadas |
| CT24 | RF18 | Alicate com 30 un., mínimo 10 | Saída de 25 un. | Mensagem "ALERTA: Alicate Universal está com 5 un., abaixo do mínimo de 10." |
| CT25 | RF19 | Movimentação feita | Ver Histórico de movimentações | Mostra data, produto, tipo, quantidade e nome do responsável logado |

## 8.2 Ferramentas e Ambientes de Teste

| Item | Descrição |
|---|---|
| Tipo de teste | Funcional (caixa-preta) manual pela interface + teste automatizado das rotas |
| Ferramenta automatizada | Flask test client (`app.test_client()`) executando os casos CT02, CT04, CT05, CT06, CT09, CT11–CT13, CT15, CT17, CT20, CT21, CT23 e CT24 |
| Navegadores | Google Chrome e Microsoft Edge (versões atuais) |
| Banco de dados | MySQL Server 8.0.45, banco `saep_db` recriado pelo script antes de cada rodada |
| Ferramenta de BD | MySQL Workbench 8.0 CE para conferir as tabelas após cada movimentação |
| Sistema operacional | Windows 11 Education |
| Linguagem / framework | Python 3.12.10, Flask 3.1, PyMySQL 1.1 |
| Servidor | Servidor de desenvolvimento do Flask em `http://127.0.0.1:5000` |
