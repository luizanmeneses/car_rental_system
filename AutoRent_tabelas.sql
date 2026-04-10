CREATE TABLE viatura (
id INTEGER PRIMARY KEY AUTOINCREMENT, 
marca VARCHAR (30) NOT NULL, 
modelo VARCHAR (30) NOT NULL, 
numero_assentos INTEGER  NOT NULL, 
matricula VARCHAR (30) NOT NULL, 
valor_dia DECIMAL (6,2) NOT NULL, 
estado VARCHAR (30) NOT NULL, 
disponibilidade VARCHAR (30) NOT NULL
);

CREATE  TABLE clientes (
NIF VARCHAR (30) PRIMARY KEY, 
nome_completo VARCHAR (100) NOT NULL, 
data_nascimento DATE  NOT NULL, 
sexo VARCHAR (30) NOT NULL, 
telemovel VARCHAR (30) NOT NULL, 
email VARCHAR (30) NOT NULL, 
cota_mensal DECIMAL (7,2) NOT NULL
);

CREATE TABLE alugueres (
id INTEGER PRIMARY KEY AUTOINCREMENT, 
viatura INTEGER REFERENCES viatura (id), 
clientes VARCHAR (30) REFERENCES clientes (NIF), 
data_inicio DATE NOT NULL, 
data_fim DATE NOT NULL, 
valor_total DECIMAL (7,2) NOT NULL,
estado VARCHAR (30) NOT NULL
); 

INSERT INTO viatura (marca, modelo, numero_assentos, matricula, valor_dia, estado, disponibilidade) VALUES 
('Renault', 'Clio', 5, '00-AA-01', 35.00, 'Seminovo', 'Disponível'),
('Peugeot', '308', 5, '11-BB-22', 40.00, 'Novo', 'Disponível'),
('Volkswagen', 'Golf', 5, '22-CC-33', 45.00, 'Usado', 'Alugada'),
('Ford', 'Focus', 5, '33-DD-44', 38.00, 'Seminovo', 'Disponível'),
('Fiat', 'Punto', 5, '44-EE-55', 30.00, 'Mau estado', 'Disponível'),
('Toyota', 'Corolla', 5, '55-FF-66', 42.00, 'Seminovo', 'Alugada'),
('BMW', 'Serie 1', 5, '66-GG-77', 55.00, 'Novo', 'Disponível'),
('Mercedes', 'Classe A', 5, '77-HH-88', 60.00, 'Novo', 'Disponível'),
('Citroen', 'C3', 5, '88-II-99', 33.00, 'Usado', 'Disponível'),
('Opel', 'Astra', 5, '99-JJ-00', 37.00, 'Seminovo', 'Alugada');

INSERT INTO clientes (nif, nome_completo, data_nascimento, sexo, telemovel, email, cota_mensal) VALUES
('123456789', 'Ana Rita Silva', '1990-05-12', 'Feminino', '912345678', 'ana.silva@gmail.com', 1500),
('234567890', 'Bruno da Silva Costa', '1985-08-23', 'Masculino', '913456789', 'bruno.costa@gmail.com', 990),
('345678901', 'Carla Fernandes Mendes', '1992-11-30', 'Feminino', '914567890', 'carla.mendes@hotmail.com', 1800),
('456789012', 'David Pereira Melo Rocha', '1988-03-15', 'Masculino', '915678901', 'david.rocha@hotmail.com', 2250),
('567890123', 'Eduarda Lima Lopes ', '1995-07-07', 'Feminino', '916789012', 'eduarda.lima@gmail.com', 1650),
('678901234', 'Filipe Correia Martins', '1983-12-01', 'Masculino', '917890123', 'filipe.martins@gmail.com', 3000),
('789012345', 'Gabriela Ferreira Nunes', '1991-09-19', 'Feminino', '918901234', 'gabriela.nunes@gmail.com', 1350),
('890123456', 'Henrique Barros Gomes Almeida', '1986-06-25', 'Masculino', '919012345', 'henrique.almeida@gmail.com', 1150),
('901234567', 'Maria Isabel Ferreira', '1993-04-10', 'Feminino', '920123456', 'isabel.ferreira@hotmail.com', 850),
('012345678', 'João Pedro Pinto', '1989-01-05', 'Masculino', '921234567', 'joao.pinto@gmail.com', 1000);

INSERT INTO alugueres (viatura, clientes, data_inicio, data_fim, valor_total, estado) VALUES 
(1, '123456789', '2025-11-01', '2025-11-06', 175, 'terminado'),
(5,'234567890','2025-11-03', '2025-11-06',90, 'terminado' ),
(7,'345678901','2025-11-02', '2025-11-09',385,'terminado' ),
(8,'456789012','2025-11-05', '2025-11-07',120,'terminado' ),
(2,'567890123','2025-11-01', '2025-11-05',160,'terminado' ),
(3,'678901234','2025-11-10', '2025-11-13',135,'terminado' ),
(6,'789012345','2025-11-12', '2025-11-16',168,'terminado' ),
(4,'890123456','2025-11-15', '2025-11-17',76,'terminado' ),
(10,'901234567', '2025-11-18', '2025-11-23',185,'cancelado' ),
(9,'012345678','2025-12-20', '2025-12-23',99,'previsto' );

SELECT * from clientes;
SELECT * from viatura;
SELECT * from alugueres;

DELETE FROM alugueres WHERE id = 22; --14, 15, 18, 19, 21
