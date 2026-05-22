
# câu 1

so_ton_kho = int(input("nhập số lượng tồn kho: "))

if so_ton_kho >= 50:
    print("Tình trạng: Hàng đầy kho")
elif so_ton_kho < 10:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")
else:
    print("Tình trạng: Mức an toàn")

# câu 2

tong_loi = 0

while True:
    hang_loi_quay = int(input("nhập số lượng hàng lỗi của từng quầy: "))

    if hang_loi_quay == -1:
        print("kết thúc")
        break
    else:
        tong_loi += hang_loi_quay
print(f"Tổng số hàng lỗi thu hồi trong ngày là: [{tong_loi}]")

# câu 3

ton_kho = 100

while True:
    so_luong_xuat = int(input("nhập vào số lượng muốn xuất: "))

    if so_luong_xuat < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")
    elif so_luong_xuat > ton_kho:
        print("Kho không đủ hàng, vui lòng nhập lại!")
    else:
        con_lai = ton_kho - so_luong_xuat

        print("=> Xuất kho thành công!")
        print(f"Tồn kho còn lại: [{con_lai}]")
        break

