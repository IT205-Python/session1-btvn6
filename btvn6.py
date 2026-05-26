CURRENT_YEAR = 2026

patient_name = input("Enter patient name: ").strip()
year_born = int(input("Enter year born: "))
days_sick = int(input("Enter days sick: "))
temperature = float(input("Enter temperature: "))
cost_fee = int(input("Enter cost fee: "))

current_age = CURRENT_YEAR - year_born

if patient_name == "":
    print("Invalid patient name")
elif year_born <= 1900 or year_born >= CURRENT_YEAR:
    print("Invalid year born")
elif days_sick <= 0:
    print("Invalid sick day")
elif temperature <= 30 or temperature >= 45:
    print("Invalid temperature")
elif cost_fee <= 0:
    print("Invalid cost fee")
else:
    if temperature > 38 and days_sick > 3:
        status = "Dangerous"
    elif temperature > 38:
        status = "Slightly dangerous"
    elif temperature > 37.5:
        status = "Little dangerous"
    else:
        status = "Normal"

    if status == "Dangerous" and current_age > 60:
        priority_level = "Cấp cứu"
    elif status == "Dangerous":
        priority_level = "Ưu tiên cao"
    else:
        priority_level = "Bình thường"

    total_cost = cost_fee * 1.1
    cost_level = "Cao" if total_cost > 50000 else "Thấp"

    print("\n--- THÔNG TIN BỆNH NHÂN ---")
    print(f"Tên: {patient_name}")
    print(f"Tuổi: {current_age}")
    print(f"Số ngày ốm: {days_sick}")
    print(f"Nhiệt độ: {temperature}")
    print(f"Chi phí khám: {cost_fee} VNĐ")
    print("\n")
    print(f"Tình trạng: {status}")
    print(f"Mức độ ưu tiên: {priority_level}")
    print("\n")
    print(f"Tổng chi phí: {total_cost} VNĐ")
    print(f"Mức chi phí: {cost_level}")