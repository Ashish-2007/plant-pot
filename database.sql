-- Run this file once in MySQL to create the database and add the products.
-- Command:  mysql -u root -p < database.sql

CREATE DATABASE IF NOT EXISTS plant_pot_store;
USE plant_pot_store;

CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price INT NOT NULL,
    image VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    message TEXT NOT NULL
);

INSERT INTO products (name, price, image) VALUES
('Small Clay Pot', 150, 'pot1.svg'),
('Round Ceramic Pot', 350, 'pot2.svg'),
('White Plastic Pot', 100, 'pot3.svg'),
('Hanging Pot', 250, 'pot4.svg'),
('Big Garden Pot', 600, 'pot5.svg'),
('Square Cement Pot', 400, 'pot6.svg'),
('Mini Desk Pot', 80, 'pot7.svg'),
('Painted Clay Pot', 300, 'pot8.svg');
