lua_chon = "C"
tong = 0
so_hd = 0
hoa_don_lon = 0

while lua_chon == "C":
    so_hd += 1

    tien = float(input(f"Khách hàng {so_hd} - Nhập giá trị hóa đơn : "))

    tong += tien

    if tien >= 1000000:
        hoa_don_lon += 1

    lua_chon = input("Có muốn nhập tiếp không ? (C/K): ")

print("--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng hóa đơn đã xử lý : {so_hd}")
print(f"Tổng doanh thu ngày hôm nay : {tong} VND")
print(f"Số hóa đơn lớn (>= 1_000_000 VND) : {hoa_don_lon} hóa đơn")
print(f"Tỷ lệ hóa đơn lớn đạt : {(hoa_don_lon / so_hd) * 100}% trên tổng số đơn hàng")