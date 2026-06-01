# PHÂN TÍCH NGHIỆP VỤ

# Input:
# - Menu lựa chọn (1-7)
# - Mã sổ tiết kiệm (string)
# - Tên khách hàng (string)
# - Số tiền gửi (int)
# - Kỳ hạn gửi (int)
# - Lãi suất năm (float)
# - Số tháng thực gửi (int)

# Output:
# - Danh sách sổ tiết kiệm
# - Thông tin sổ tiết kiệm sau khi thêm/cập nhật
# - Kết quả tất toán sổ
# - Tiền lãi dự kiến và tổng tiền nhận
# - Tiền lãi thực nhận khi rút trước hạn
# - Thông báo lỗi khi dữ liệu không hợp lệ

# GIẢI PHÁP
# - Sử dụng list chứa các dictionary để lưu sổ tiết kiệm.
# - Dùng vòng lặp while True hiển thị menu.
# - Dùng match-case xử lý các chức năng.
# - Chuẩn hóa mã sổ bằng strip() và upper().
# - Kiểm tra dữ liệu bằng try-except và các điều kiện > 0.
# - Tìm kiếm sổ tiết kiệm bằng vòng lặp for.
# - Tất toán bằng cách đổi trạng thái từ active sang closed.
# - Tính lãi theo công thức của đề bài.

# PSEUDOCODE
# Khởi tạo danh sách saving_accounts
# Lặp vô hạn:
# Hiển thị menu
# Nhập lựa chọn
# Nếu chọn 1:
#     Hiển thị danh sách sổ tiết kiệm
# Nếu chọn 2:
#     Nhập thông tin sổ mới
#     Kiểm tra dữ liệu hợp lệ
#     Thêm vào danh sách
# Nếu chọn 3:
#     Nhập mã sổ
#     Tìm sổ
#     Nếu tồn tại và active:
#         Cập nhật thông tin
# Nếu chọn 4:
#     Nhập mã sổ
#     Tìm sổ
#     Đổi trạng thái thành closed
# Nếu chọn 5:
#     Nhập mã sổ
#     Tính lãi dự kiến
#     Hiển thị kết quả
# Nếu chọn 6:
#     Nhập mã sổ và số tháng thực gửi
#     Kiểm tra rút trước hạn
#     Tính lãi theo lãi suất phù hợp
#     Hiển thị kết quả
# Nếu chọn 7:
#     Thoát chương trình
# Ngược lại:
#     Thông báo lựa chọn không hợp lệ

saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    choice = input("""\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình
========================================
Nhập lựa chọn của bạn: """)

    match choice:
        case '1':
            if not saving_accounts:
                print("Danh sách sổ tiết kiệm hiện đang trống")
                continue
            
            for i, item in enumerate(saving_accounts):
                print(
                    f"{i+1}: Mã sổ: {item['account_id']} | "
                    f"Khách hàng: {item['customer_name']} | "
                    f"Số tiền gửi: {item['balance']} | "
                    f"Kỳ hạn: {item['term_months']} tháng | "
                    f"Lãi suất: {item['interest_rate']}%/năm | "
                    f"Trạng thái: {item['status']}"
                )                  
        
        case '2':
            account_id = input('Nhập mã sổ tiết kiệm mới: ').strip().upper()
            
            if any(account['account_id'] == account_id for account in saving_accounts):
                print("Mã sổ tiết kiệm đã tồn tại!")
            else:
                customer_name = input("Nhập tên khách hàng: ").strip().title()

                if not customer_name:
                    print("Tên khách hàng không được để trống")
                    continue
                try:
                    balance = int(input("Nhập số tiền gửi: "))
                    term_months = int(input("Nhập số kì hạn: "))

                    if balance <= 0 or term_months <= 0:
                        print("Số tiền gửi hoặc kì hẳn phải khác âm")
                        continue
                except ValueError:
                    print('Số tiền gửi hoặc kỳ hạn không hợp lệ')
                    continue
                
                try:
                    interest_rate = float(input("Nhập lãi suất: "))

                    if interest_rate <= 0:
                        print("Lãi suất không hợp lệ!")
                        continue

                except ValueError:
                    print("Lãi suất không hợp lệ!")
                    continue

                saving_accounts.append({
                    "account_id": account_id,
                    "customer_name": customer_name,
                    "balance": balance,
                    "term_months": term_months,
                    "interest_rate": interest_rate,
                    "status": "active"
                })

        case '3':
            account_id = input('Nhập mã sổ tiết kiệm cần cập nhập: ').strip().upper()

            if not account_id:
                print("Mã sổ tiết kiệm không được để trống")
                continue

            for account in saving_accounts:
                if account['account_id'] == account_id:
                    if account["status"] == "closed":
                        print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                        break

                    new_customer = input("Nhập tên khách hàng mới: ").strip().title()

                    if not new_customer:
                        print("Tên khách hàng không được để trống")
                        break

                    try:
                        new_price = int(input("Nhập số tiền mới: "))
                        new_term = int(input("Nhập số kì hạn gửi mới: " ))

                        if new_price <= 0 or new_term <= 0:
                            print("Số tiền hoặc kì hạn phải là số nguyên dương")
                            break

                        new_interest_rate = float(input("Nhập lãi suất: "))

                        if new_interest_rate <= 0:
                            print("Lãi suất phải lớn hơn 0")
                            break
                    except ValueError:
                        print("Dữ liệu không hợp lệ")
                        break
                    
                    account["customer_name"] = new_customer
                    account["balance"] = new_price
                    account["term_months"] = new_term
                    account["interest_rate"] = new_interest_rate
                    print("Cập nhập thành công")
                    break
            else:
                print("Không tìm thấy mã sổ tiết kiệm")
        
        case '4':
            account_id = input('Nhập mã sổ tiết kiệm cần tất toán: ').strip().upper()

            for account in saving_accounts:
                if account['account_id'] == account_id:
                    if account['status'] == 'closed':
                        print("Sổ tiết kiệm đã tất toán trước đó")
                    else:
                        account['status'] = 'closed'
                        print("Tất toán sổ tiết kiệm thành công")
                    break

            else:
                print("Không tìm thấy sổ tiết kiệm")

        case '5':
            account_id = input('Nhập mã sổ tiết kiệm cần tất toán: ').strip().upper()

            for account in saving_accounts:
                if account['account_id'] == account_id:
                    if account['status'] == 'closed':
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                        break
                    
                    interest = account['balance'] * account['interest_rate']/100 * account['term_months']/12

                    total = account['balance'] + interest

                    print(f"Tiền lãi dự kiến: {interest:,.0f}")
                    print(f"Tổng tiền nhận khi đến hạn: {total:,.0f}")
                    break
            else:
                print("Không tìm thấy sổ tiết kiệm")

        case '6':
            account_id = input('Nhập mã sổ tiết kiệm cần tất toán: ').strip().upper()

            for account in saving_accounts:
                if account['account_id'] == account_id:
                    if account['status'] == 'closed':
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                        break
                    
                    try:
                        actual_months = int(input("Nhập số tháng thực: "))

                        if actual_months <= 0:
                            print("Số tháng thực gửi không hợp lệ")
                            break
                    except ValueError:
                        print("Dữ liệu không hợp lệ")
                        break
                    
                    if actual_months < account['term_months']:
                        rate = 0.5
                        print('Khách hàng rút trước hạn')
                    else:
                        rate = account['interest_rate']
                        print("Khách hàng đủ điều kiện rút đúng hạn")

                    interest = account['balance'] * rate/100 * actual_months/12

                    total = account['balance'] + interest

                    print(f"Lãi suất áp dụng: {rate}%/năm")
                    print(f"Tiền lãi thực nhận: {interest:,.0f}")
                    print(f"Tổng tiền thực nhận: {total:,.0f}")

                    break
            else:
                print("không tìm thấy sổ tiết kiệm")

        case '7':
            print("Đang thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ yêu cầu chọn lại")