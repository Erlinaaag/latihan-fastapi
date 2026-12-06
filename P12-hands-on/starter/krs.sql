CREATE TABLE krs (
    mahasiswa_id INT REFERENCES mahasiswa(id)
                ON DELETE CASCADE,
    matkul_id   INT REFERENCES  matkul(id),
    semester    INT,
    PRIMARY KEY (mahasiswa_id, matkul_id, semester)
);

SELECT m.nama AS nama_mahasiswa, 
        k.nama AS nama_matkul, 
        k.sks
FROM    krs
JOIN    mahasiswa m ON m.id = krs.mahasiswa_id
JOIN    matkul k    ON k.id = krs.matkul_id
WHERE   krs.semester = 3;