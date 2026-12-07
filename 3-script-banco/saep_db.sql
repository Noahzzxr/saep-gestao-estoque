-- =====================================================================
-- SAEP - Sistema de Gestão de Estoque
-- Script de criação e população do banco de dados
-- SGBD: MySQL 8.0
-- =====================================================================

DROP DATABASE IF EXISTS saep_db;
CREATE DATABASE saep_db CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE saep_db;

-- ---------------------------------------------------------------------
-- Tabela: usuario
-- Usuários do almoxarifado que acessam o sistema.
-- A senha é armazenada como hash SHA-256 (64 caracteres hexadecimais).
-- ---------------------------------------------------------------------
CREATE TABLE usuario (
    id_usuario   INT AUTO_INCREMENT PRIMARY KEY,
    nome         VARCHAR(100) NOT NULL,
    login        VARCHAR(50)  NOT NULL UNIQUE,
    senha        CHAR(64)     NOT NULL,
    criado_em    DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- ---------------------------------------------------------------------
-- Tabela: produto
-- Ferramentas e equipamentos manuais com suas especificações.
-- ---------------------------------------------------------------------
CREATE TABLE produto (
    id_produto      INT AUTO_INCREMENT PRIMARY KEY,
    nome            VARCHAR(100)  NOT NULL,
    categoria       VARCHAR(50)   NOT NULL,
    material        VARCHAR(100)  NOT NULL,
    tamanho         VARCHAR(30)   NULL,
    peso_gramas     DECIMAL(10,2) NULL,
    descricao       VARCHAR(255)  NULL,
    estoque_atual   INT           NOT NULL DEFAULT 0,
    estoque_minimo  INT           NOT NULL DEFAULT 0,
    CONSTRAINT chk_estoque_atual  CHECK (estoque_atual  >= 0),
    CONSTRAINT chk_estoque_minimo CHECK (estoque_minimo >= 0),
    CONSTRAINT chk_peso           CHECK (peso_gramas IS NULL OR peso_gramas > 0)
);

-- ---------------------------------------------------------------------
-- Tabela: movimentacao
-- Histórico de entradas e saídas (responsável, data e tipo).
-- ---------------------------------------------------------------------
CREATE TABLE movimentacao (
    id_movimentacao    INT AUTO_INCREMENT PRIMARY KEY,
    id_produto         INT          NOT NULL,
    id_usuario         INT          NOT NULL,
    tipo               ENUM('ENTRADA','SAIDA') NOT NULL,
    quantidade         INT          NOT NULL,
    data_movimentacao  DATE         NOT NULL,
    registrado_em      DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    observacao         VARCHAR(255) NULL,
    CONSTRAINT chk_quantidade CHECK (quantidade > 0),
    CONSTRAINT fk_mov_produto FOREIGN KEY (id_produto)
        REFERENCES produto (id_produto) ON DELETE CASCADE,
    CONSTRAINT fk_mov_usuario FOREIGN KEY (id_usuario)
        REFERENCES usuario (id_usuario)
);

-- ---------------------------------------------------------------------
-- População
-- Senhas de teste: admin -> admin123 | maria -> maria123 | joao -> joao123
-- ---------------------------------------------------------------------
INSERT INTO usuario (nome, login, senha) VALUES
('Administrador do Almoxarifado', 'admin', SHA2('admin123', 256)),
('Maria Souza',                   'maria', SHA2('maria123', 256)),
('João Pereira',                  'joao',  SHA2('joao123',  256));

INSERT INTO produto (nome, categoria, material, tamanho, peso_gramas, descricao, estoque_atual, estoque_minimo) VALUES
('Martelo de Unha',            'Martelo',         'Cabeça de aço forjado, cabo de madeira',      '27 mm',   600.00, 'Martelo de unha para carpintaria',            40, 15),
('Martelo de Borracha',        'Martelo',         'Cabeça de borracha, cabo de fibra de vidro',  '60 mm',   450.00, 'Martelo para montagem sem marcar a superfície', 8, 10),
('Chave de Fenda Isolada',     'Chave de Fenda',  'Aço cromo-vanádio, cabo isolado 1000 V',      '1/4" x 6"', 120.00, 'Revestimento isolante para eletricista',     25, 20),
('Chave Phillips Imantada',    'Chave de Fenda',  'Aço cromo-vanádio, ponta imantada',           'PH2 x 4"',  95.00, 'Ponta imantada que segura o parafuso',         5, 12),
('Alicate Universal',          'Alicate',         'Aço carbono, cabo emborrachado',              '8"',      320.00, 'Alicate para corte e aperto',                  30, 10);

INSERT INTO movimentacao (id_produto, id_usuario, tipo, quantidade, data_movimentacao, observacao) VALUES
(1, 1, 'ENTRADA', 50, '2026-11-03', 'Lote inicial da produção'),
(1, 2, 'SAIDA',   10, '2026-11-10', 'Pedido para linha de montagem'),
(2, 2, 'ENTRADA', 20, '2026-11-04', 'Lote inicial da produção'),
(2, 3, 'SAIDA',   12, '2026-11-18', 'Envio para filial'),
(3, 1, 'ENTRADA', 25, '2026-11-05', 'Lote inicial da produção'),
(4, 3, 'ENTRADA', 15, '2026-11-06', 'Lote inicial da produção'),
(4, 2, 'SAIDA',   10, '2026-11-20', 'Pedido de cliente'),
(5, 1, 'ENTRADA', 30, '2026-11-07', 'Lote inicial da produção');
