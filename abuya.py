import time
import os

os.system("cls" if os.name == "nt" else "clear")

judul = "🎵 Kita Menanam Singkong 🎵"

print("=" * len(judul))
print(judul)
print("=" * len(judul))

time.sleep(5)

lirik = [
    ("Siapa yang asal usulnya singkong?", 0.8),
    ("Siapa asal usulnya ubi?", 1),
    ("Kata tadi Imron,", 1),
    ("masalah ibu,", 0.5),
    ("di situ ada rumput.", 0.8),
    ("Siapa asal usulnya rumput, kok tiba-tiba datang.", 0.1),
    ("Data apa?", 0.1),
    ("mendata.", 0.2),
    ("Tertib.", 0.1),
    ("Betul nggak 👍", 0.1),
    ("Siapa yang menertibkan itu rumput?", 0.5)
]

for teks, durasi in lirik:

    if teks == "Siapa asal usulnya rumput, kok tiba-tiba datang.?":
        kecepatan_ketik = 0.04
    else:
        kecepatan_ketik = 0.1
    if teks == "Siapa yang menertibkan itu rumput?":
        kecepatan_ketik = 0.06
    else:
        kecepatan_ketik = 0.1

    for huruf in teks:
        print(huruf, end="", flush=True)
        time.sleep(kecepatan_ketik)

    print()

    time.sleep(durasi)

    if teks == "Siapa asal usulnya ubi?":
        time.sleep(0.5)
    else:
        time.sleep(0.2)

print("\n🎶 Mama Gufron 🎶")