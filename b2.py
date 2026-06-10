#Tác dụng lệnh Debug
#Lợi ích:
#Biết chính xác bản ghi nào đang được xử lý.
#Xác định được dữ liệu gây crash.
#Khoanh vùng lỗi nhanh hơn.
#Đây là kỹ thuật Debug cơ bản nhưng rất hiệu quả.

player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)

def process_bonus(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for record in player_records:
        print("Đang xử lý:", record)

        try:
            name = record[0]
            matches = record[1]
            mmr = int(record[2])

            bonus = calculate_bonus(matches, mmr)

            print(f"Tuyển thủ {name} nhận được {bonus} RP")

        except IndexError:
            name = record[0]
            print(f"Tuyển thủ {name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue

        except ValueError:
            name = record[0]
            print(f"Tuyển thủ {name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue

    print("--- HOÀN TẤT ---")

process_bonus(player_records)