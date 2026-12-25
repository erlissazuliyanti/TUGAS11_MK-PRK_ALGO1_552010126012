with open('nilai.txt','r') as f:
    for baris in f:
        nama,a,b,c = baris.strip().split(',')
        a, b, c = int(a), int(b), int(c)
        rata = (a + b + c) / 3
        print("Nama          :", nama)
        print("Nilai Tugas   :", a)
        print("Nilai UTS     :", b)
        print("Nilai UAS     :", c)
        print("Rata-rata     : %.2f" % rata)
