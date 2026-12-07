# ENTREGA 01 – Requisitos Funcionais

**Aluno:** Noah Ben Ariel Haddad Ferreira
**Sistema:** Gestão de Estoque – Fabricante de Ferramentas e Equipamentos Manuais

| Código | Requisito | Descrição |
|---|---|---|
| RF01 | Autenticar usuário | O sistema deve permitir login com usuário e senha cadastrados no banco de dados. |
| RF02 | Informar falha de autenticação | Em caso de usuário ou senha inválidos, o sistema deve exibir mensagem clara e retornar à tela de login. |
| RF03 | Bloquear acesso sem login | O sistema não deve permitir acesso às telas internas sem usuário autenticado, redirecionando para o login. |
| RF04 | Exibir usuário logado | A interface principal deve exibir o nome do usuário autenticado. |
| RF05 | Encerrar sessão (logout) | O sistema deve permitir logout e redirecionar o usuário para a tela de login. |
| RF06 | Navegar entre telas | A interface principal deve dar acesso às telas de Cadastro de Produto e Gestão de Estoque, e cada tela deve permitir voltar à principal. |
| RF07 | Listar produtos | O sistema deve listar os produtos cadastrados em tabela, com nome, categoria, material, tamanho, peso, estoque atual e estoque mínimo. |
| RF08 | Buscar produtos | O sistema deve permitir buscar produtos por nome, categoria ou material. |
| RF09 | Cadastrar produto | O sistema deve permitir cadastrar produto com nome, categoria, material, tamanho, peso, descrição, estoque inicial e estoque mínimo. |
| RF10 | Editar produto | O sistema deve permitir alterar os dados de um produto cadastrado. |
| RF11 | Excluir produto | O sistema deve permitir excluir um produto, pedindo confirmação antes. |
| RF12 | Validar dados do produto | O sistema deve validar campos obrigatórios e valores numéricos (peso > 0, estoques inteiros ≥ 0) e exibir alerta em caso de erro. |
| RF13 | Listar produtos em ordem alfabética | A tela de Gestão de Estoque deve listar os produtos em ordem alfabética usando algoritmo de ordenação (Insertion Sort). |
| RF14 | Registrar entrada | O sistema deve registrar entrada de material, somando a quantidade ao estoque do produto. |
| RF15 | Registrar saída | O sistema deve registrar saída de material, subtraindo a quantidade do estoque e impedindo saída maior que o saldo. |
| RF16 | Registrar data da movimentação | Cada movimentação deve ter a data informada pelo usuário (não pode ser futura). |
| RF17 | Configurar estoque mínimo | Cada produto deve ter um valor de estoque mínimo configurável. |
| RF18 | Alertar estoque abaixo do mínimo | O sistema deve emitir alerta automático quando o estoque de um produto estiver abaixo do mínimo configurado. |
| RF19 | Manter histórico de movimentações | O sistema deve registrar e exibir o histórico com produto, tipo (entrada/saída), quantidade, data e usuário responsável. |
