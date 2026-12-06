INSERT INTO mahasiswa (nim, nama)
VALUES
('124140009', 'Erlin Agesti Risadi'),
('124140010', 'Andi Saputra');


INSERT INTO matkul (kode, nama, sks)
VALUES
('IF25-22014', 'Pengembangan Aplikasi Web', 3),
('IF25-22015', 'Basis Data', 3),
('IF25-22016', 'Struktur Data', 3),
('IF25-22017', 'Matematika Diskrit', 2);


INSERT INTO krs (mahasiswa_id, matkul_id, semester)
VALUES
(1, 1, 3),
(1, 2, 3),
(1, 3, 3),
(2, 1, 3),
(2, 4, 3);
