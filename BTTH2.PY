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
    choice = input("""
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình

Nhập lựa chọn: """).strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
        continue

    if int(choice) < 1 or int(choice) > 7:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
        continue

    if choice == "1":
        if len(saving_accounts) == 0:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        else:
            print("\nDanh sách sổ tiết kiệm:")
            stt = 1
            for account in saving_accounts:
                print(
                    str(stt) + ". Mã sổ: " + account["account_id"] +
                    " | Khách hàng: " + account["customer_name"] +
                    " | Số tiền gửi: " + str(account["balance"]) +
                    " | Kỳ hạn: " + str(account["term_months"]) + " tháng" +
                    " | Lãi suất: " + str(account["interest_rate"]) + "%/năm" +
                    " | Trạng thái: " + account["status"]
                )
                stt += 1

    elif choice == "2":
        account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
        customer_name = input("Nhập tên khách hàng: ").strip()
        balance = input("Nhập số tiền gửi: ").strip()
        term_months = input("Nhập kỳ hạn gửi theo tháng: ").strip()
        interest_rate = input("Nhập lãi suất năm: ").strip()

        found_account = None
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found_account = account
                break

        if found_account != None:
            print("Mã sổ tiết kiệm đã tồn tại!")
        elif customer_name == "":
            print("Tên khách hàng không được để trống")
        elif not balance.isdigit() or not term_months.isdigit() or int(balance) <= 0 or int(term_months) <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        elif interest_rate.count(".") > 1 or not interest_rate.replace(".", "").isdigit() or float(interest_rate) <= 0:
            print("Lãi suất không hợp lệ!")
        else:
            saving_accounts.append({
                "account_id": account_id,
                "customer_name": customer_name,
                "balance": int(balance),
                "term_months": int(term_months),
                "interest_rate": float(interest_rate),
                "status": "active"
            })
            print("Mở sổ tiết kiệm thành công!")

    elif choice == "3":
        account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()

        found_account = None
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found_account = account
                break

        if found_account == None:
            print("Không tìm thấy mã sổ tiết kiệm!")
        elif found_account["status"] == "closed":
            print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
        else:
            customer_name = input("Nhập tên khách hàng mới: ").strip()
            balance = input("Nhập số tiền gửi mới: ").strip()
            term_months = input("Nhập kỳ hạn mới theo tháng: ").strip()
            interest_rate = input("Nhập lãi suất năm mới: ").strip()

            if customer_name == "":
                print("Tên khách hàng không được để trống")
            elif not balance.isdigit() or not term_months.isdigit() or int(balance) <= 0 or int(term_months) <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            elif interest_rate.count(".") > 1 or not interest_rate.replace(".", "").isdigit() or float(interest_rate) <= 0:
                print("Lãi suất không hợp lệ!")
            else:
                found_account["customer_name"] = customer_name
                found_account["balance"] = int(balance)
                found_account["term_months"] = int(term_months)
                found_account["interest_rate"] = float(interest_rate)
                print("Cập nhật sổ tiết kiệm thành công!")

    elif choice == "4":
        account_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()

        found_account = None
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found_account = account
                break

        if found_account == None:
            print("Không tìm thấy mã sổ tiết kiệm")
        else:
            found_account["status"] = "closed"
            print("Tất toán sổ tiết kiệm thành công!")

    elif choice == "5":
        account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()

        found_account = None
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found_account = account
                break

        if found_account == None:
            print("Không tìm thấy mã sổ tiết kiệm")
        elif found_account["status"] == "closed":
            print("Không thể thao tác với sổ tiết kiệm đã tất toán")
        else:
            interest = found_account["balance"] * found_account["interest_rate"] / 100 * found_account["term_months"] / 12
            total = found_account["balance"] + interest
            print("Tiền lãi dự kiến:", interest)
            print("Tổng tiền nhận khi đến hạn:", total)

    elif choice == "6":
        account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()

        found_account = None
        for account in saving_accounts:
            if account["account_id"] == account_id:
                found_account = account
                break

        if found_account == None:
            print("Không tìm thấy mã sổ tiết kiệm")
        elif found_account["status"] == "closed":
            print("Không thể thao tác với sổ tiết kiệm đã tất toán")
        else:
            actual_months = input("Nhập số tháng thực gửi: ").strip()

            if not actual_months.isdigit() or int(actual_months) <= 0:
                print("Số tháng thực gửi không hợp lệ!")
            else:
                actual_months = int(actual_months)

                if actual_months < found_account["term_months"]:
                    applied_rate = 0.5
                    print("Khách hàng rút trước hạn")
                else:
                    applied_rate = found_account["interest_rate"]
                    print("Khách hàng đủ điều kiện hưởng lãi đúng hạn")

                interest = found_account["balance"] * applied_rate / 100 * actual_months / 12
                total = found_account["balance"] + interest

                print("Tiền lãi thực nhận:", interest)
                print("Tổng tiền thực nhận:", total)

    elif choice == "7":
        print("Thoát chương trình!")
        break