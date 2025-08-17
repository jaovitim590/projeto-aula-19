-- Tabela categorias
CREATE TABLE categorias(
    id INTEGER PRIMARY KEY AUTO_INCREMENT UNIQUE,
    nome VARCHAR(255) NOT NULL UNIQUE
);

-- Tabela produtos
CREATE TABLE produtos (
    id INTEGER PRIMARY KEY AUTO_INCREMENT UNIQUE,
    nome VARCHAR(255) NOT NULL UNIQUE,
    descricao TEXT,
    preco DECIMAL(10,2) NOT NULL CHECK(preco > 0),
    quantidade INTEGER NOT NULL CHECK(quantidade > 0),
    id_categoria INTEGER,
    FOREIGN KEY (id_categoria) REFERENCES categorias(id)
);

-- Tabela usuarios
CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY AUTO_INCREMENT UNIQUE,
    nome VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    cpf VARCHAR(12) NOT NULL UNIQUE,
    telefone VARCHAR(20) UNIQUE,
    ativo BOOLEAN DEFAULT TRUE
);


-- Tabela vendas
CREATE TABLE vendas (
    id INTEGER PRIMARY KEY AUTO_INCREMENT UNIQUE,
    id_produto INTEGER NOT NULL,
    id_usuario INTEGER NOT NULL,
    data_feita DATE NOT NULL,
    quantidade INTEGER NOT NULL,
    FOREIGN KEY (id_produto) REFERENCES produtos(id),
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id)
);