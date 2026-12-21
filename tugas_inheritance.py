"""
Program Inheritance: Pegawai Administrasi
Perusahaan: PT CICAK CICAK DIDINDING

Struktur:
    Pegawai (parent)
     |-- Kartap      (child) -> Karyawan Tetap
     |-- Karkontrak  (child) -> Karyawan Kontrak
"""


class Pegawai:
    """Parent class."""

    perusahaan = "PT CICAK CICAK DIDINDING"

    def __init__(self, nama, nip, jabatan="Pegawai Administrasi"):
        self.nama = nama
        self.nip = nip
        self.jabatan = jabatan

    def status(self):
        return "Pegawai"

    def hitung_gaji(self):
        return 0

    def tampilkan_data(self):
        print("=" * 50)
        print(f"Perusahaan : {self.perusahaan}")
        print(f"Nama       : {self.nama}")
        print(f"NIP        : {self.nip}")
        print(f"Jabatan    : {self.jabatan}")
        print(f"Status     : {self.status()}")
        print(f"Gaji       : Rp {self.hitung_gaji():,.0f}")


class Kartap(Pegawai):
    """Child class: Karyawan Tetap."""

    def __init__(self, nama, nip, gaji_pokok, tunjangan):
        super().__init__(nama, nip)
        self.gaji_pokok = gaji_pokok
        self.tunjangan = tunjangan

    def status(self):
        return "Karyawan Tetap (Kartap)"

    def hitung_gaji(self):
        return self.gaji_pokok + self.tunjangan


class Karkontrak(Pegawai):
    """Child class: Karyawan Kontrak."""

    def __init__(self, nama, nip, gaji_per_bulan, lama_kontrak):
        super().__init__(nama, nip)
        self.gaji_per_bulan = gaji_per_bulan
        self.lama_kontrak = lama_kontrak  # dalam bulan

    def status(self):
        return f"Karyawan Kontrak (Karkontrak) - {self.lama_kontrak} bulan"

    def hitung_gaji(self):
        return self.gaji_per_bulan


if __name__ == "__main__":
    daftar_pegawai = [
        Kartap("Budi Santoso", "PGW-001", gaji_pokok=5_000_000, tunjangan=1_500_000),
        Kartap("Siti Aminah", "PGW-002", gaji_pokok=5_200_000, tunjangan=1_500_000),
        Karkontrak("Andi Wijaya", "PGW-003", gaji_per_bulan=3_500_000, lama_kontrak=12),
        Karkontrak("Dewi Lestari", "PGW-004", gaji_per_bulan=3_500_000, lama_kontrak=6),
    ]

    print("DATA PEGAWAI ADMINISTRASI")
    for p in daftar_pegawai:
        p.tampilkan_data()
    print("=" * 50)