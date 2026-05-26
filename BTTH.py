print("=== CHƯƠNG TRÌNH QUẢN LÝ CHẤM CÔNG NHÂN VIÊN ===\n")

while True:
    # Nhập số lượng nhân viên
    so_luong = int(input("Nhập số lượng nhân viên: "))
    
    print("-" * 50)
    
    # Duyệt qua từng nhân viên bằng vòng lặp for
    for i in range(1, so_luong + 1):
        print(f"\nNhân viên {i}")
        
        # Nhập thông tin
        ten = input("Tên nhân viên: ")
        so_ngay = int(input("Số ngày đi làm: "))
        
        # Hiển thị thông tin
        print("\nThông tin nhân viên:")
        print(f"Tên: {ten}")
        print(f"Số ngày đi làm: {so_ngay}")
        
        # Đánh giá chuyên cần
        if so_ngay >= 20:
            print("Nhân viên chuyên cần tốt")
        else:
            print("Cần cải thiện chuyên cần")
        
        print("-" * 40)
    
    # Hỏi tiếp tục hay không
    tiep_tuc = input("\nTiếp tục chương trình? (y/n): ").strip().lower()
    
    if tiep_tuc == 'n':
        print("\nChương trình kết thúc. Cảm ơn bạn!")
        break
    elif tiep_tuc == 'y':
        print("\n" + "="*60 + "\n")
    else:
        print("Nhập không hợp lệ, chương trình sẽ tiếp tục...")