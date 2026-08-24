/*Modelo Físico*/

CREATE DATABASE stack_ia;
USE stack_ia;

/* Lógico_1: */

CREATE TABLE tecnologia (
    id INT PRIMARY KEY auto_increment,
    descricao LONGTEXT NOT NULL,
    link VARCHAR(100) NOT NULL,
    logo VARCHAR(80) NOT NULL,
    fk_categoria_id INT NOT NULL
);

CREATE TABLE categoria (
    id INT PRIMARY KEY auto_increment,
    nome VARCHAR(80) NOT NULL
);
 
ALTER TABLE tecnologia ADD CONSTRAINT FK_tecnologia_2
    FOREIGN KEY (fk_categoria_id)
    REFERENCES categoria (id)
    ON DELETE CASCADE;
