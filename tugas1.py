nilai_ujian = 80
nilai_absensi = 90

lulus1 = nilai_absensi >=85
lulus = nilai_ujian >=75
print("Apakah lulus? nilai absen", lulus1)
print("Apakah lulus? nilai ujian", lulus)
print("")
lulus2 = nilai_ujian >=75 and nilai_absensi >=85
print("Apakah lulus?", lulus2)