parking_lot = [
    {
        "id": 1,
        "plate": "79A-12345",
        "type": 1,
        "entry_time": 7
    },
    {
        "id": 2,
        "plate": "51F-88888",
        "type": 2,
        "entry_time": 8
    },
    {
        "id": 3,
        "plate": "43H-56789",
        "type": 1,
        "entry_time": 9
    }
]

next_id = 4

MOTORBIKE_PRICE = 5000
CAR_PRICE = 20000

ERRORS = {
    "ERR_01": "[Lỗi]: Xe với biển số này đã tồn tại trong bãi!",
    "ERR_02": "[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!",
    "ERR_03": "[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!",
    "ERR_04": "[Lỗi]: Không tìm thấy biển số [{}] trong hệ thống!",
    "ERR_05": "[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!",
    "ERR_EMPTY": "[Lỗi]: Không được để trống dữ liệu!",
    "ERR_EMPTY_PARKING": "[Thông báo: Bãi xe hiện đang trống!]",
    "ERR_TIME": "[Lỗi]: Giờ phải nằm trong khoảng 0-24!",
    "ERR_INT": "[Lỗi]: Vui lòng nhập số nguyên!",
    "ERR_PLATE": "[Lỗi]: Biển số không đúng định dạng!"
}

while True:
    print("\n========== SMART PARKING SYSTEM ==========")
    print("1. Check-in xe")
    print("2. Báo cáo tồn kho")
    print("3. Tìm kiếm xe")
    print("4. Check-out xe")
    print("5. Thoát")
    print("==========================================")

    choice = input("Nhập lựa chọn: ").strip()

    match choice:

        case "1":
            while True:
                plate = input("Nhập biển số xe: ").strip().upper()

                if plate == "":
                    print(ERRORS["ERR_EMPTY"])
                    continue

                if len(plate) != 9:
                    print(ERRORS["ERR_PLATE"])
                    continue

                if not plate[0].isdigit() or not plate[1].isdigit():
                    print(ERRORS["ERR_PLATE"])
                    continue

                if not plate[2].isalpha():
                    print(ERRORS["ERR_PLATE"])
                    continue

                if plate[3] != "-":
                    print(ERRORS["ERR_PLATE"])
                    continue

                is_valid = True

                for i in range(4, 9):
                    if not plate[i].isdigit():
                        is_valid = False
                        break

                if not is_valid:
                    print(ERRORS["ERR_PLATE"])
                    continue

                is_exist = False

                for vehicle in parking_lot:
                    if vehicle["plate"].upper() == plate:
                        is_exist = True
                        break

                if is_exist:
                    print(ERRORS["ERR_01"])
                    continue

                break

            while True:
                vehicle_type = input("Nhập loại xe (1-Xe máy | 2-Ô tô): ").strip()

                if vehicle_type == "":
                    print(ERRORS["ERR_EMPTY"])
                    continue

                if not vehicle_type.isdigit():
                    print(ERRORS["ERR_02"])
                    continue

                vehicle_type = int(vehicle_type)

                match vehicle_type:
                    case 1:
                        break
                    case 2:
                        break
                    case _:
                        print(ERRORS["ERR_02"])

            while True:
                entry_time = input("Nhập giờ vào (0-24): ").strip()

                if entry_time == "":
                    print(ERRORS["ERR_EMPTY"])
                    continue

                if not entry_time.isdigit():
                    print(ERRORS["ERR_INT"])
                    continue

                entry_time = int(entry_time)

                if entry_time < 0 or entry_time > 24:
                    print(ERRORS["ERR_TIME"])
                    continue

                break

            parking_lot.append({
                "id": next_id,
                "plate": plate,
                "type": vehicle_type,
                "entry_time": entry_time
            })

            next_id += 1

            print(f"[Thành công]: Xe {plate} đã được đăng ký vào bãi!")

        case "2":
            id_header = "ID"
            plate_header = "Biển số xe"
            type_header = "Loại xe"
            entrytime_header = "Giờ vào"

            if len(parking_lot) == 0:
                print(ERRORS["ERR_EMPTY_PARKING"])
                continue

            print("\n--- DANH SÁCH XE TRONG BÃI HIỆN TẠI ---")

            header = f"{id_header:^5} | {plate_header:^15} | {type_header:^10} | {entrytime_header:^8}"
            header_len = len(header)

            print(header)
            print("=" * header_len)

            for vehicle in parking_lot:
                if vehicle["type"] == 1:
                    type_name = "Xe máy"
                else:
                    type_name = "Ô tô"

                print(f"{vehicle['id']:^5} | {vehicle['plate']:^15} | {type_name:^10} | {str(vehicle['entry_time']) + 'h':^8}")

            print("=" * header_len)

        case "3":
            if len(parking_lot) == 0:
                print(ERRORS["ERR_EMPTY_PARKING"])
                continue

            while True:
                search_plate = input("Nhập biển số cần tìm: ").strip().upper()

                if search_plate == "":
                    print(ERRORS["ERR_EMPTY"])
                    continue

                break

            found = False

            for vehicle in parking_lot:
                if vehicle["plate"].upper() == search_plate:
                    found = True

                    print("\n========== THÔNG TIN XE ==========")
                    print(f"ID         : {vehicle['id']}")
                    print(f"Biển số    : {vehicle['plate']}")

                    if vehicle["type"] == 1:
                        print("Loại xe    : Xe máy")
                    else:
                        print("Loại xe    : Ô tô")

                    print(f"Giờ vào    : {vehicle['entry_time']}h")
                    print("Trạng thái : Parked")
                    print("==================================")

                    break

            if found == False:
                print(ERRORS["ERR_04"].format(search_plate))

        case "4":
            if len(parking_lot) == 0:
                print(ERRORS["ERR_EMPTY_PARKING"])
                continue

            plate_input = input("Nhập biển số xe cần ra: ").strip().upper()

            if plate_input == "":
                print(ERRORS["ERR_EMPTY"])
                continue

            found_index = -1

            for i in range(len(parking_lot)):
                if parking_lot[i]["plate"].upper() == plate_input:
                    found_index = i
                    break

            if found_index == -1:
                print(ERRORS["ERR_04"].format(plate_input))
                continue

            entry_time = parking_lot[found_index]["entry_time"]
            vehicle_type = parking_lot[found_index]["type"]

            print(f"Tìm thấy xe: {plate_input}")

            if vehicle_type == 1:
                print("Loại xe: Xe máy")
            else:
                print("Loại xe: Ô tô")

            print(f"Giờ vào: {entry_time}h")

            while True:
                exit_input = input("Nhập giờ ra (0-24): ").strip()

                if exit_input == "":
                    print(ERRORS["ERR_EMPTY"])
                    continue

                if not exit_input.isdigit():
                    print(ERRORS["ERR_INT"])
                    continue

                exit_time = int(exit_input)

                if exit_time < 0 or exit_time > 24:
                    print(ERRORS["ERR_TIME"])
                    continue

                if exit_time < entry_time:
                    print(ERRORS["ERR_03"])
                    print(f"Giờ vào của xe là: {entry_time}h")
                    continue

                break

            hours_parked = exit_time - entry_time

            if hours_parked == 0:
                hours_parked = 1
                print("(Xe gửi dưới 1 giờ, tính phí tối thiểu 1 giờ)")

            if vehicle_type == 1:
                total_fee = hours_parked * MOTORBIKE_PRICE
                type_name = "Xe máy"
                price = MOTORBIKE_PRICE
            else:
                total_fee = hours_parked * CAR_PRICE
                type_name = "Ô tô"
                price = CAR_PRICE

            print("\n---------- HÓA ĐƠN ----------")
            print(f"Biển số    : {plate_input}")
            print(f"Loại xe    : {type_name}")
            print(f"Giờ vào    : {entry_time}h")
            print(f"Giờ ra     : {exit_time}h")
            print(f"Số giờ gửi : {hours_parked} giờ")
            print(f"Đơn giá    : {price} đ/giờ")
            print(f"Tổng tiền  : {total_fee} đ")
            print("------------------------------")

            parking_lot.pop(found_index)

            print(f"[Thành công]: Xe {plate_input} đã ra khỏi bãi!")

        case "5":
            print("Đã thoát chương trình.")
            break

        case _:
            print(ERRORS["ERR_05"])