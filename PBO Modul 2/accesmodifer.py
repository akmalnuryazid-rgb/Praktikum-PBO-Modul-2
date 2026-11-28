# Poin a: Class Mahasiswa dengan public, protected, dan private
class Mahasiswa:
    def __init__(self, nim, nama, semester, ipk):
        self.nim = nim              # public
        self.nama = nama            # public
        self._semester = semester   # protected
        self.__ipk = ipk            # private

    # Getter dan Setter untuk protected (_semester)
    def get_semester(self):
        return self._semester

    def set_semester(self, semester_baru):
        if semester_baru <= 0:
            raise ValueError("Semester harus lebih dari 0.")
        self._semester = semester_baru

    # Getter dan Setter untuk private (__ipk)
    def get_ipk(self):
        return self.__ipk

    def set_ipk(self, ipk_baru):
        if not (0.0 <= ipk_baru <= 4.0):
            raise ValueError("IPK harus berada antara 0.0 sampai 4.0.")
        self.__ipk = ipk_baru

if __name__ == "__main__":
    # Poin b: Membuat 2 objek Mahasiswa dan menampilkan datanya
    mhs1 = Mahasiswa("23001", "Budi", 3, 3.40)
    mhs2 = Mahasiswa("23002", "Siti", 5, 3.75)

    print("=== DATA AWAL MAHASISWA ===")
    print(f"NIM: {mhs1.nim} | Nama: {mhs1.nama} | Semester: {mhs1.get_semester()} | IPK: {mhs1.get_ipk()}")
    print(f"NIM: {mhs2.nim} | Nama: {mhs2.nama} | Semester: {mhs2.get_semester()} | IPK: {mhs2.get_ipk()}")

    # Poin c: Mengganti semester dan IPK
    mhs1.set_semester(4)
    mhs1.set_ipk(3.65)

    mhs2.set_semester(6)
    mhs2.set_ipk(3.90)

    print("\n=== DATA SETELAH DIUBAH ===")
    print(f"NIM: {mhs1.nim} | Nama: {mhs1.nama} | Semester: {mhs1.get_semester()} | IPK: {mhs1.get_ipk()}")
    print(f"NIM: {mhs2.nim} | Nama: {mhs2.nama} | Semester: {mhs2.get_semester()} | IPK: {mhs2.get_ipk()}")