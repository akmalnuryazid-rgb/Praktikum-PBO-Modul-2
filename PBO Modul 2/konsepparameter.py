class Matakuliah:
    def __init__(self, kode, nama):
        self.kode = kode
        self.nama = nama
        self.mahasiswa = []

    def tambah_mahasiswa(self, mhs):
        self.mahasiswa.append(mhs)

    def daftar_mahasiswa(self):
        return [m.nama for m in self.mahasiswa]

    # Poin a: Method jumlah_mahasiswa()
    def jumlah_mahasiswa(self):
        return len(self.mahasiswa)

class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama

if __name__ == "__main__":
    # Poin b: Membuat 2 mata kuliah dan 3 mahasiswa
    mk1 = Matakuliah("TI101", "Pemrograman Dasar")
    mk2 = Matakuliah("TI102", "Pemrograman Berorientasi Objek")

    m1 = Mahasiswa("23001", "Budi")
    m2 = Mahasiswa("23002", "Siti")
    m3 = Mahasiswa("23003", "Andi")

    # Mendaftarkan mahasiswa ke masing-masing mata kuliah
    mk1.tambah_mahasiswa(m1)
    mk1.tambah_mahasiswa(m2)

    mk2.tambah_mahasiswa(m1)
    mk2.tambah_mahasiswa(m2)
    mk2.tambah_mahasiswa(m3)

    # Poin c: Menampilkan daftar mahasiswa dan jumlah mahasiswanya
    print(f"Mata Kuliah: {mk1.kode} - {mk1.nama}")
    print("Daftar Mahasiswa:", mk1.daftar_mahasiswa())
    print("Jumlah Mahasiswa:", mk1.jumlah_mahasiswa())
    print("-" * 40)
    print(f"Mata Kuliah: {mk2.kode} - {mk2.nama}")
    print("Daftar Mahasiswa:", mk2.daftar_mahasiswa())
    print("Jumlah Mahasiswa:", mk2.jumlah_mahasiswa())