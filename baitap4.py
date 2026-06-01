# Dữ liệu cấu trúc hệ thống (State): Một list chứa các chuỗi (string) theo định dạng chuẩn "MÃ_ĐƠN_HÀNG - TRẠNG_THÁI". Ban đầu:
# order_list = ["GE001 - PENDING", "GE002 - DELIVERING", "GE003 - CANCELLED"]
# Dữ liệu đầu vào (Input):
# Lựa chọn menu chính và menu con: Kiểu chuỗi (string) nhận từ bàn phím để phòng ngừa lỗi nhập chữ.
# Mã đơn hàng và Trạng thái: Kiểu chuỗi (string), cần làm sạch khoảng trắng và ép in hoa.

# Vị trí đơn hàng cần Sửa/Xóa: Kiểu chuỗi (string), cần kiểm tra xem có chuyển đổi thành số nguyên (int) được không, sau đó đối chiếu với phạm vi danh sách.
# Dữ liệu đầu ra (Output): Danh sách định dạng có số thứ tự, thông báo kết quả hành động (thành công/thất bại kèm thông tin đơn hàng bị tác động), bảng số liệu thống kê.

# Khởi tạo danh sách đơn hàng ban đầu theo đúng cấu trúc nghiệp vụ
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

# VÒNG LẶP CHÍNH CỦA HỆ THỐNG
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")
    print("==================================================")
    
    # Bẫy 4: Nhận lựa chọn menu chính dưới dạng chuỗi để tránh crash
    main_choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    # --- CHỨC NĂNG 1: HIỂN THỊ DANH SÁCH ĐƠN HÀNG ---
    if main_choice == "1":
        if not order_list:
            print("\n[THÔNG BÁO] Danh sách đơn hàng hiện đang trống.")
        else:
            print("\nDanh sách đơn hàng hiện tại:")
            # Sử dụng enumerate để chuyển đổi hiển thị index từ 0 sang số thứ tự tự nhiên (từ 1)
            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")
                
    # --- CHỨC NĂNG 2: CẬP NHẬT DANH SÁCH ĐƠN HÀNG (MENU CON) ---
    elif main_choice == "2":
        while True:
            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")
            print("---------------------------------------")
            
            sub_choice = input("Nhập lựa chọn cập nhật (1-4): ").strip()
            
            # 2.1 Thêm đơn hàng mới
            if sub_choice == "1":
                raw_code = input("Nhập mã đơn hàng mới: ")
                raw_status = input("Nhập trạng thái đơn hàng (PENDING, DELIVERING, COMPLETED, CANCELLED): ")
                
                # Bẫy 1: Chuẩn hóa dữ liệu đầu vào chuỗi
                clean_code = raw_code.strip().upper()
                clean_status = raw_status.strip().upper()
                
                if clean_code == "" or clean_status == "":
                    print("[LỖI] Mã đơn hàng hoặc trạng thái không được bỏ trống!")
                else:
                    new_order = f"{clean_code} - {clean_status}"
                    order_list.append(new_order)
                    print(f"[THÀNH CÔNG] Đã thêm đơn hàng: {new_order}")
            
            # 2.2 Sửa đơn hàng theo vị trí hoặc 2.3 Xóa đơn hàng theo vị trí
            elif sub_choice == "2" or sub_choice == "3":
                action_name = "sửa" if sub_choice == "2" else "xóa"
                input_pos = input(f"Nhập vị trí đơn hàng cần {action_name}: ").strip()
                
                # Bẫy 3: Người dùng nhập chữ hoặc ký tự đặc biệt thay vì số
                if not input_pos.isdigit():
                    print("[LỖI] Vị trí không hợp lệ! Vui lòng nhập một số nguyên dương.")
                    continue
                
                position = int(input_pos)
                
                # Bẫy 2: Người dùng nhập sai vị trí (vượt quá biên danh sách)
                if position < 1 or position > len(order_list):
                    print("[LỖI] Không tồn tại đơn hàng ở vị trí này!")
                    continue
                
                # Tính toán index thực tế trong Python
                target_index = position - 1
                
                # Xử lý riêng cho chức năng SỬA
                if sub_choice == "2":
                    print(f"-> Đang sửa đơn hàng cũ: {order_list[target_index]}")
                    new_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                    new_status = input("Nhập trạng thái mới: ").strip().upper()
                    
                    if new_code == "" or new_status == "":
                        print("[LỖI] Dữ liệu sửa mới không hợp lệ.")
                    else:
                        updated_order = f"{new_code} - {new_status}"
                        order_list[target_index] = updated_order
                        print(f"[THÀNH CÔNG] Đã cập nhật thành: {updated_order}")
                        
                # Xử lý riêng cho chức năng XÓA
                elif sub_choice == "3":
                    removed_order = order_list.pop(target_index)
                    print(f"[THÀNH CÔNG] Đã xóa đơn hàng: {removed_order}")
            
            # 2.4 Quay lại menu chính
            elif sub_choice == "4":
                print("[THÔNG BÁO] Đang quay lại menu chính...")
                break # Thoát khỏi vòng lặp vô hạn của menu con
                
            # Bẫy 4 (trong menu con): Nhập sai lựa chọn menu con
            else:
                print("[LỖI] Lựa chọn không hợp lệ, vui lòng nhập lại!")
                
    # --- CHỨC NĂNG 3: THỐNG KÊ ĐƠN HÀNG THEO TRẠNG THÁI ---
    elif main_choice == "3":
        # Khởi tạo các biến đếm độc lập (Mặc định bằng 0 - giải quyết triệt để Bẫy 5)
        count_pending = 0
        count_delivering = 0
        count_completed = 0
        count_cancelled = 0
        
        # Duyệt và phân tách chuỗi để đếm
        for item in order_list:
            # Tách chuỗi theo ký tự phân tách định dạng " - "
            parts = item.split(" - ")
            if len(parts) == 2:
                status = parts[1]
                if status == "PENDING":
                    count_pending += 1
                elif status == "DELIVERING":
                    count_delivering += 1
                elif status == "COMPLETED":
                    count_completed += 1
                elif status == "CANCELLED":
                    count_cancelled += 1
                    
        # Hiển thị bảng số liệu thống kê
        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print(f"PENDING: {count_pending}")
        print(f"DELIVERING: {count_delivering}")
        print(f"COMPLETED: {count_completed}")
        print(f"CANCELLED: {count_cancelled}")
        print(f"Tổng số đơn hàng: {len(order_list)}")
        print("=============================")
        
    # --- CHỨC NĂNG 4: THOÁT CHƯƠNG TRÌNH ---
    elif main_choice == "4":
        print("\nThoát chương trình. Cảm ơn bạn đã sử dụng hệ thống quản lý Grab Express!")
        break # Kết thúc vòng lặp chính, dừng toàn bộ phần mềm
        
    # --- BẪY 4: NHẬP SAI LỰA CHỌN TRÊN MENU CHÍNH ---
    else:
        print("[LỖI] Lựa chọn không hợp lệ, vui lòng nhập lại!")