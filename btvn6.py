
patient_name = input("Enter patient name: ")
year_born = int(input("Enter year born: "))
days_sick = int(input("Enter days sick: "))
temperature = float(input("Enter temperature: "))
cost_fee = int(input("Enter cost fee: "))

current_age = 2026 - year_born
print(f"Tuổi cua bệnh nhân {patient_name} là: {current_age} tuổi")

if patient_name == "":
    print("Please enter all the values")
elif year_born > 1900 and year_born < 2026:
    print(f"Ten: {patient_name}")
    print(f"Tuoi: {current_age}")
elif days_sick > 0:
    print(f"So ngay om: {days_sick}")
elif temperature > 30 and temperature < 45:
    print(f"Nhiet do: {temperature}")
elif cost_fee > 0:
    print(f"Chi phi kham: {cost_fee}")
else:
    print('Invalid values')  


if temperature > 38 and days_sick > 3:
    status = "Dangerous"
elif temperature > 38 :
    status = "Slightly dangerous"
elif temperature > 37.5:
    status = "Little dangerous"
else:
    status = "Normal"

if status == "Dangerous"  :
    if current_age > 60:
        priority_level =  "Cấp cứu"
    else :
        priority_level = "Ưu tiên cao"
else :
    priority_level = "Bình thường"

print(f"Muc do nguy hiem: {status}")
print(f"Muc do uu tien: {priority_level}")



surcharge_cost = cost_fee * 10 / 100
total_cost = surcharge_cost + cost_fee
print(f"Tong chi phi là: {total_cost} VNĐ")

cost_level = "Cao" if total_cost > 50000 else "Thap"
print(f"Muc chi phi: {cost_level}")



