import os


STORY = """Ronde Terakhir Bono

Pak Darman memulai ronda pukul sepuluh malam, seperti dua belas tahun terakhir. Di sampingnya Bono, anjing penjaga berbulu kelabu, berjalan pelan dengan moncong yang sudah memutih.

Gudang itu sunyi. Senter Pak Darman menyapu tumpukan kardus dan pagar kawat, sementara langkah Bono makin pendek. Di sudut terjauh, Bono berhenti. Ia berbaring, napasnya berat, menatap Pak Darman seperti meminta izin.

Pak Darman duduk di lantai dingin. Ia ingat anak anjing kecil yang mengikutinya pulang dari pasar, dua belas tahun lalu — hewan pertama yang memilihnya, bukan sebaliknya.

Menjelang subuh, Pak Darman mengangkat Bono ke pundaknya. Anjing tua itu terlelap di punggung tuannya, sementara cahaya subuh mulai memerah di balik gerbang gudang.

Ronde terakhir Bono bukan berjalan. Ronde terakhirnya dipanggul pulang."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(STORY)
    with open(entry_path, encoding="utf-8") as fh:
        saved = fh.read()
    assert saved == STORY, "entry.txt differs from STORY"
    assert 1 <= len(saved) <= 1000, "story outside the 1-1000 character gate"
    print(f"Wrote {len(saved)} characters to {entry_path}")


main()
