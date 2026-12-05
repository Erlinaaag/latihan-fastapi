async function Tambah(nilai) {
    const res = await fetch("http://127.0.0.8000/matkul", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(nilai),

    });
    if (res.status === 422) {
        const {detail} = await res.json();
        setGalat(detail[0].msg);
        return;
    }  
    if (!res.ok) { setGalat("Gagal menyimpan. Coba Lagi.");
        return;
    }
    setPesan("Mata kuliah tersimpan.");
}