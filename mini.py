from datetime import datetime

vehicles = [
    {
        "id": 1,
        "plate": "29A-12345",
        "type": "Ô tô",
        "entry_time": "2026-06-02 08:15:00"
    },
    {
        "id": 2,
        "plate": "30B-67890",
        "type": "Xe máy",
        "entry_time": "2026-06-02 08:30:00"
    }
]

while True:

    print("""
===============================
QUẢN LÝ BÃI XE - SMART PARKING
===============================
1. Check-in (Đăng ký xe vào)
2. Báo cáo tồn kho
3. Tìm kiếm xe
4. Check-out
5. Thoát chương trình
===============================
""")

    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()

    # VALIDATE MENU
    if choice not in ["1", "2", "3", "4", "5"]:
        print("ERR-01: Chỉ được nhập từ 1 -> 5")
        continue
    if choice == "1":

        plate = input("Nhập biển số xe: ").strip()

        if plate == "":
            print("ERR-02: Biển số không được để trống")
            continue
        duplicate = False

        for v in vehicles:
            if v["plate"].lower() == plate.lower():
                duplicate = True
                break
        if duplicate:
            print("ERR-03: Biển số đã tồn tại trong bãi")
            continue
        while True:
            print("""
                    1. Xe máy
                    2. Ô tô
                    """)
            vehicle_type = input("Nhập loại xe: ").strip()
            if vehicle_type == "1":
                vehicle_type = "Xe máy"
                break
            elif vehicle_type == "2":
                vehicle_type = "Ô tô"
                break
            else:
                print("ERR-04: Chỉ được nhập 1 hoặc 2")

        if len(vehicles) == 0:
            new_id = 1
        else:
            new_id = vehicles[-1]["id"] + 1
        entry_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        new_vehicle = {
            "id": new_id,
            "plate": plate,
            "type": vehicle_type,
            "entry_time": entry_time
        }
        vehicles.append(new_vehicle)
        print("Check-in thành công!")
        print(new_vehicle)

    elif choice == "2":
        if len(vehicles) == 0:
            print("ERR-05: Danh sách bãi xe đang trống")
        else:
            print("-" * 80)
            print(f"{'ID':<5} {'Biển số':<20} {'Loại xe':<15} {'Giờ vào':<25}")
            print("-" * 80)
            for v in vehicles:
                print(
                    f"{v['id']:<5} "
                    f"{v['plate']:<20} "
                    f"{v['type']:<15} "
                    f"{v['entry_time']:<25}"
                )
            print("-" * 80)
    elif choice == "3":
        search_plate = input("Nhập biển số cần tìm: ").strip()
        if search_plate == "":
            print("ERR-06: Không được để trống biển số")
            continue
        found = False
        for v in vehicles:
            if v["plate"].lower() == search_plate.lower():
                print("Thông tin xe:")
                print(v)
                found = True
                break
        if not found:
            print("ERR-07: Không tìm thấy xe")

    elif choice == "4":
        out_plate = input("Nhập biển số xe ra: ").strip()
        if out_plate == "":
            print("ERR-08: Biển số không được để trống")
            continue
        found = False
        for v in vehicles:
            if v["plate"].lower() == out_plate.lower():
                found = True
                while True:
                    out_time = input(
                        "Nhập giờ ra (YYYY-MM-DD HH:MM:SS): "
                    ).strip()
                    if out_time == "":
                        print("ERR-09: Giờ ra không được để trống")
                        continue
                    if len(out_time) != 19:
                        print("ERR-10: Sai định dạng giờ")
                        continue
                    entry = datetime.strptime(
                        v["entry_time"],
                        "%Y-%m-%d %H:%M:%S"
                    )
                    exit_t = datetime.strptime(
                        out_time,
                        "%Y-%m-%d %H:%M:%S"
                    )
                    if exit_t < entry:
                        print("ERR-11: Giờ ra phải >= giờ vào")
                        continue
                    total_hours = (exit_t - entry).seconds / 360
                    if total_hours < 1:
                        total_hours = 1
                    if v["type"] == "Xe máy":
                        fee = int(total_hours * 5000)
                    else:
                        fee = int(total_hours * 10000)
                    print("""
                        =======================
                        THÔNG TIN THANH TOÁN
                        =======================
                        """)
                    print(f"Biển số : {v['plate']}")
                    print(f"Loại xe : {v['type']}")
                    print(f"Giờ vào : {v['entry_time']}")
                    print(f"Giờ ra  : {out_time}")
                    print(f"Số giờ  : {round(total_hours, 2)}")
                    print(f"Phí gửi : {fee:,} VNĐ")
                    vehicles.remove(v)
                    print("Check-out thành công!")
                    break
                break
        if not found:
            print("ERR-12: Không tìm thấy xe trong bãi")
    elif choice == "5":
        print("Đã thoát chương trình")
        break