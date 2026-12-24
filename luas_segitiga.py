import sys


def luas_segitiga(alas, tinggi):
    return 0.5 * alas * tinggi


if len(sys.argv) == 3:
    alas, tinggi = float(sys.argv[1]), float(sys.argv[2])
else:
    alas = float(input("Masukkan alas (cm): "))
    tinggi = float(input("Masukkan tinggi (cm): "))

print("Alas   :", alas, "cm")
print("Tinggi :", tinggi, "cm")
print("Hasil perhitungan luas segitiga adalah", luas_segitiga(alas, tinggi), "cm2")
