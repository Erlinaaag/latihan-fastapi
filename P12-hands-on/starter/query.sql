CREATE TABLE matkul (
    id      SERIAL PRIMARY KEY,
    kode    VARCHAR(12) UNIQUE NOT NULL,
    nama    TEXT NOT NULL,
    sks     INT CHECK (sks BETWEEN 1 AND 6) 
);

INSERT INTO matkul (kode, nama, sks)
VALUES ('IF25-22014', 'Pengembangan Aplikasi Web', 3);

SELECT kode, nama FROM matkul
WHERE sks = 3
ORDER BY nama;