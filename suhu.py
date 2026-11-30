def cek_suhu(suhu):
    if suhu >= 30:
        return "Panas"
    elif suhu >= 20:
        return "Sejuk"
    else:
        return "Dingin"

print("Hello GitHub!")
print("Suhu 32 derajat:", cek_suhu(32))
print("Suhu 15 derajat:", cek_suhu(15))