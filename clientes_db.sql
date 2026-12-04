-- 1. Crear la tabla primordial: clientes
CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    documento VARCHAR(20) NOT NULL UNIQUE,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(120) NOT NULL UNIQUE,
    telefono VARCHAR(20),
    ciudad VARCHAR(60)
);

-- 2. Insertar datos de prueba
INSERT INTO clientes (documento, nombre, correo, telefono, ciudad) VALUES
('1028394756', 'Camila Restrepo', 'camila.restrepo@correo.com', '3014589210', 'Medellín'),
('1037482910', 'Mateo Salazar', 'mateo.salazar@correo.com', '3147823456', 'Envigado'),
('80945123', 'Juliana Orozco', 'juliana.orozco@correo.com', '3209184723', 'Itagüí'),
('1019283746', 'Andrés Vélez', 'andres.velez@correo.com', '3116549870', 'Bello'),
('1045678912', 'Valentina Ríos', 'valentina.rios@correo.com', '3173298415', 'Sabaneta');

-- 3. Verificar los registros
SELECT * FROM clientes ORDER BY id;