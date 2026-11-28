# ==============================================================================
# a. Program OOP Perpustakaan Sederhana
# ==============================================================================


# ------------------------------------------------------------------------------
# a.1.b Class Buku | a.2 Atribut Class Buku | b.1 Methods Class Buku
# ------------------------------------------------------------------------------
class Buku:
    def __init__(self, judul: str, penulis: str, kode_buku: str, stok: int, lokasi_rak: str):
        # a.2.a Atribut Public: judul, penulis, kode_buku
        self.judul = judul
        self.penulis = penulis
        self.kode_buku = kode_buku
        # a.2.b Atribut Protected: _stok
        self._stok = stok
        # a.2.c Atribut Private: __lokasi_rak
        self.__lokasi_rak = lokasi_rak

    # b.1.a getter lokasi_rak
    def get_lokasi_rak(self) -> str:
        return self.__lokasi_rak

    # b.1.a setter lokasi_rak
    def set_lokasi_rak(self, lokasi_baru: str):
        if not lokasi_baru or not lokasi_baru.strip():
            raise ValueError("Lokasi rak tidak boleh kosong.")
        self.__lokasi_rak = lokasi_baru.strip()

    # b.1.b tambah_stok
    def tambah_stok(self, jumlah: int):
        if jumlah <= 0:
            raise ValueError("Jumlah tambah stok harus lebih dari 0.")
        self._stok += jumlah

    # b.1.b kurangi_stok
    def kurangi_stok(self, jumlah: int):
        if jumlah <= 0:
            raise ValueError("Jumlah kurangi stok harus lebih dari 0.")
        if jumlah > self._stok:
            raise ValueError(f"Stok buku '{self.judul}' tidak mencukupi.")
        self._stok -= jumlah

    def info_buku(self) -> str:
        return (
            f"Kode: {self.kode_buku} | Judul: {self.judul} | Penulis: {self.penulis} | "
            f"Stok: {self._stok} | Lokasi Rak: {self.get_lokasi_rak()}"
        )


# ------------------------------------------------------------------------------
# a.1.d Class Peminjam (Peminjaman) | a.4 Atribut | b.3 Methods
# ------------------------------------------------------------------------------
class Peminjaman:
    def __init__(self, buku: Buku, tanggal_pinjam: str, tanggal_kembali: str, status: str = "Dipinjam"):
        # c.1 Relasi Buku <-> Peminjaman (association): mengacu ke objek Buku
        self.buku = buku
        # a.4 Atribut Class Peminjaman: kode_buku, tanggal_pinjam, tanggal_kembali, status
        self.kode_buku = buku.kode_buku
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = tanggal_kembali
        self.status = status

    # b.3 Method Class Peminjaman: info_peminjaman()
    def info_peminjaman(self) -> str:
        return (
            f"Kode Buku: {self.kode_buku} ({self.buku.judul}) | "
            f"Tgl Pinjam: {self.tanggal_pinjam} | Tgl Kembali: {self.tanggal_kembali} | "
            f"Status: {self.status}"
        )


# ------------------------------------------------------------------------------
# a.1.c Class Anggota | a.3 Atribut Class Anggota | b.2 Methods Class Anggota
# ------------------------------------------------------------------------------
class Anggota:
    def __init__(self, id_anggota: str, nama: str, maks_pinjam: int = 3, status_aktif: bool = True):
        # a.3.a Atribut Public: id_anggota, nama
        self.id_anggota = id_anggota
        self.nama = nama
        # a.3.b Atribut Protected: _maks_pinjam
        self._maks_pinjam = maks_pinjam
        # a.3.c Atribut Private: __status_aktif
        self.__status_aktif = status_aktif
        # a.3.d Atribut Aggregation: daftar_peminjaman | c.2 Relasi Anggota <-> Peminjaman (aggregation)
        self.daftar_peminjaman = []

    # b.2.a getter status
    def get_status(self) -> str:
        return "Aktif" if self.__status_aktif else "Non-Aktif"

    # b.2.a setter status
    def set_status(self, status_baru: bool):
        if not isinstance(status_baru, bool):
            raise ValueError("Status harus bertipe boolean (True/False).")
        self.__status_aktif = status_baru

    # b.2.b pinjam_buku()
    def pinjam_buku(self, buku: Buku, tanggal_pinjam: str, tanggal_kembali: str):
        if not self.__status_aktif:
            print(f"Gagal: Anggota '{self.nama}' tidak aktif.")
            return
        jumlah_dipinjam = sum(1 for p in self.daftar_peminjaman if p.status == "Dipinjam")
        if jumlah_dipinjam >= self._maks_pinjam:
            print(f"Gagal: '{self.nama}' mencapai batas maksimal pinjam ({self._maks_pinjam}).")
            return
        buku.kurangi_stok(1)
        item_pinjam = Peminjaman(buku, tanggal_pinjam, tanggal_kembali, status="Dipinjam")
        # c.2 Relasi Anggota <-> Peminjaman (aggregation)
        self.daftar_peminjaman.append(item_pinjam)
        print(f"Berhasil: '{self.nama}' meminjam buku '{buku.judul}'.")

    # b.2.b kembalikan_buku()
    def kembalikan_buku(self, kode_buku: str):
        for p in self.daftar_peminjaman:
            if p.kode_buku == kode_buku and p.status == "Dipinjam":
                p.status = "Dikembalikan"
                p.buku.tambah_stok(1)
                print(f"Berhasil: '{self.nama}' mengembalikan buku '{p.buku.judul}'.")
                return
        print(f"Gagal: Peminjaman aktif dengan kode '{kode_buku}' tidak ditemukan pada '{self.nama}'.")

    def info_anggota(self) -> str:
        return (
            f"ID Anggota: {self.id_anggota} | Nama: {self.nama} | "
            f"Maks Pinjam: {self._maks_pinjam} | Status: {self.get_status()}"
        )


# ------------------------------------------------------------------------------
# c.3 Relasi Perpustakaan <-> Buku (composition)
# ------------------------------------------------------------------------------
class Perpustakaan:
    def __init__(self, nama_perpustakaan: str):
        self.nama_perpustakaan = nama_perpustakaan
        # c.3 Composition: koleksi Buku dibuat dan dikelola langsung di dalam Perpustakaan
        self.koleksi_buku = []

    def tambah_buku_ke_perpustakaan(self, judul: str, penulis: str, kode_buku: str, stok: int, lokasi_rak: str) -> Buku:
        buku_baru = Buku(judul=judul, penulis=penulis, kode_buku=kode_buku, stok=stok, lokasi_rak=lokasi_rak)
        self.koleksi_buku.append(buku_baru)
        return buku_baru


# ==============================================================================
# d. Instansiasi & e. Demonstrasi Program dengan print()
# ==============================================================================
if __name__ == "__main__":
    perpustakaan = Perpustakaan("Perpustakaan Utama")

    # d.1 Buat 3 buku
    b1 = perpustakaan.tambah_buku_ke_perpustakaan("Pemrograman Python", "Budi Raharjo", "BK-001", 3, "Rak A1")
    b2 = perpustakaan.tambah_buku_ke_perpustakaan("Algoritma & Struktur Data", "Rinaldi Munir", "BK-002", 2, "Rak A2")
    b3 = perpustakaan.tambah_buku_ke_perpustakaan("Sistem Basis Data", "Abdul Kadir", "BK-003", 4, "Rak B1")

    # d.2 Buat 2 anggota
    agt1 = Anggota("AGT-01", "Ayu")
    agt2 = Anggota("AGT-02", "Rizky")

    # d.3 Anggota 1 pinjam 2 buku
    print("--- d.3 Anggota 1 pinjam 2 buku ---")
    agt1.pinjam_buku(b1, "2026-11-25", "2026-12-02")
    agt1.pinjam_buku(b2, "2026-11-25", "2026-12-02")

    # d.4 Anggota 2 pinjam 1 buku
    print("\n--- d.4 Anggota 2 pinjam 1 buku ---")
    agt2.pinjam_buku(b3, "2026-11-25", "2026-12-02")

    # d.5 Pengembalian buku
    print("\n--- d.5 Pengembalian buku ---")
    agt1.kembalikan_buku("BK-001")

    # e.1 Informasi buku dan stoknya
    print("\n=== e.1 Informasi buku dan stoknya ===")
    for buku in perpustakaan.koleksi_buku:
        print(buku.info_buku())

    # e.2 Informasi anggota
    print("\n=== e.2 Informasi anggota ===")
    for anggota in [agt1, agt2]:
        print(anggota.info_anggota())

    # e.3 Daftar peminjaman masing-masing anggota
    print("\n=== e.3 Daftar peminjaman masing-masing anggota ===")
    for anggota in [agt1, agt2]:
        print(f"Daftar Peminjaman - {anggota.nama} ({anggota.id_anggota}):")
        if not anggota.daftar_peminjaman:
            print("  Tidak ada data peminjaman.")
        else:
            for pinjam in anggota.daftar_peminjaman:
                print(" ", pinjam.info_peminjaman())