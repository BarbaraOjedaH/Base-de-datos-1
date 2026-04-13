DROP TABLE IF EXISTS Resolucion CASCADE;
DROP TABLE IF EXISTS Solicitud_funcionalidad CASCADE;
DROP TABLE IF EXISTS Solicitud_error CASCADE;
DROP TABLE IF EXISTS Solicitud CASCADE;
DROP TABLE IF EXISTS Solicitante CASCADE;
DROP TABLE IF EXISTS Usuario CASCADE;
DROP TABLE IF EXISTS Ingeniero CASCADE;
DROP TABLE IF EXISTS Topico CASCADE;
DROP TABLE IF EXISTS Creacion_solicitud CASCADE;
DROP TYPE IF EXISTS desarrollo CASCADE;

DO
$$
DECLARE
    r RECORD;
BEGIN
    FOR r IN (SELECT tablename FROM pg_tables WHERE schemaname = 'public') LOOP
        EXECUTE 'TRUNCATE TABLE ' || quote_ident(r.tablename) || ' RESTART IDENTITY CASCADE;';
    END LOOP;
END;
$$;

CREATE TYPE desarrollo AS ENUM ('Web', 'Movil');

CREATE TABLE Solicitud (
    id_solicitud CHAR(10) PRIMARY KEY,
	titulo VARCHAR(100) NOT NULL,
    estado_solicitud VARCHAR(50) NOT NULL,
	fecha_publicacion DATE NOT NULL
);

CREATE TABLE Solicitante (
    id_solicitante CHAR(10) PRIMARY KEY,
	nombre VARCHAR(50) NOT NULL,
	email VARCHAR(100) NOT NULL
);

CREATE TABLE Ingeniero (
    rut_ingeniero CHAR(10) PRIMARY KEY
) INHERITS (Solicitante);

CREATE TABLE Resolucion (
    id_solicitud CHAR(10),
	rut_ingeniero CHAR(10),
	FOREIGN KEY (id_solicitud) REFERENCES Solicitud(id_solicitud),
	FOREIGN KEY (rut_ingeniero) REFERENCES Ingeniero(rut_ingeniero)
);

CREATE TABLE Solicitud_funcionalidad (
    ambiente_desarrollo desarrollo,
    resumen_solicitud VARCHAR(150) NOT NULL,
	criterios_aceptacion VARCHAR(300) NOT NULL
) INHERITS (Solicitud);

CREATE TABLE Solicitud_error (
    descripcion VARCHAR(200) NOT NULL
) INHERITS (Solicitud);

CREATE TABLE Usuario (
    rut_usuario CHAR(10) PRIMARY KEY
) INHERITS (Solicitante);

CREATE TABLE Creacion_solicitud (
    id_solicitud CHAR(10) NOT NULL,
    id_solicitante CHAR(10) NOT NULL,
    PRIMARY KEY (id_solicitud),
    FOREIGN KEY (id_solicitud) REFERENCES Solicitud(id_solicitud),
    FOREIGN KEY (id_solicitante) REFERENCES Solicitante(id_solicitante)
);

CREATE TABLE Topico (
	id_solicitud CHAR(10) NOT NULL,
	rut_ingeniero CHAR(10) PRIMARY KEY,
    FOREIGN KEY (id_solicitud) REFERENCES Solicitud(id_solicitud),
    FOREIGN KEY (rut_ingeniero) REFERENCES Ingeniero(rut_ingeniero),
	especialidad VARCHAR(100) NOT NULL
);


