class Student:
    def __init__(self, sid, name, gpa=0.0):
        self.sid = sid          # public
        self.name = name        # public
        self._credits = 0       # protected
        self.__gpa = gpa        # private

    def get_gpa(self):
        return self.__gpa

    def set_gpa(self, value):
        if not (0.0 <= value <= 4.0):
            raise ValueError("GPA harus antara 0.0 dan 4.0")
        self.__gpa = round(value, 2)

    def add_credits(self, n):
        if n < 0:
            raise ValueError("credits tidak boleh negatif")
        self._credits += n

    # Poin c: Menambahkan method classify()
    def classify(self):
        if self.__gpa >= 3.5:
            return "Cum Laude"
        elif 2.5 <= self.__gpa < 3.5:
            return "Good"
        else:
            return "Remedial"

if __name__ == "__main__":
    s = Student("S100", "Ana", 3.1)
    print("Nama:", s.name)
    print("GPA Awal:", s.get_gpa())
    print("Klasifikasi Awal:", s.classify())

    s.add_credits(3)
    s.set_gpa(3.75)
    print("GPA Setelah Diubah:", s.get_gpa())
    print("Klasifikasi Baru:", s.classify())
    print("Total SKS:", s._credits)