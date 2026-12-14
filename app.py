
PHI_DONG_GOI = 6000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}



def them_vao_gio(ma_mon, so_luong):
    if so_luong <= 0:
        return False

    for item in mon:
        if item["ma"] == ma_mon:
            so_luong_hien_tai = gio_hang.get(ma_mon, 0)

            if so_luong_hien_tai + so_luong > item["con_lai"]:
                return False

            gio_hang[ma_mon] = so_luong_hien_tai + so_luong
            return True

    return False




def xem_gio_hang():
    tong_tien = 0

    if not gio_hang:
        print("Giỏ hàng trống!")
        return 0

    for item in mon:
        ma_mon = item["ma"]

        if ma_mon in gio_hang:
            so_luong = gio_hang[ma_mon]
            thanh_tien = item["gia"] * so_luong

            print("Tên món:", item["ten"])
            print("Số lượng:", so_luong)
            print("Thành tiền:", thanh_tien, "đồng")

            tong_tien += thanh_tien

    print("Tổng tiền:", tong_tien, "đồng")
    return tong_tien

def thanh_toan(tien_khach_dua):
    pass

if __name__ == "__main__":
    print("Đặt món căng tin")
