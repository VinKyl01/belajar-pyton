def info_cuaca():
    print("Hari ini cuaca cerah.")
info_cuaca()

def kuadrat(angka):
    hasil_kuadrat = angka ** 2
    return hasil_kuadrat
print("Hasil",kuadrat(9))


def cek_kelulusan (nilai):
    if nilai >=75:
        print("Nilai anda di atas kkm anda,Lulus")
    else:
        print("Nilai anda di bawah kkm anda,Tidak Lulus")
cek_kelulusan(70)