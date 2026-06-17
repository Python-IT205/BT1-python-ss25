class BankAccount:
    # 1. Class Attributes
    bank_name = "Vietcombank"
    transaction_fee = 2000

    # 2. Instance Attributes & Initialization
    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self._account_name = ""  # Khởi tạo biến ẩn tạm thời cho property
        self.account_name = account_name  # Kích hoạt setter để chuẩn hóa tên
        self.__balance = 0  # Private attribute (Tính đóng gói)

    # 3. Tính Đóng Gói (Encapsulation)
    @property
    def balance(self):
        """Getter cho balance - Chỉ cho phép đọc số dư"""
        return self.__balance

    @property
    def account_name(self):
        """Getter cho account_name"""
        return self._account_name

    @account_name.setter
    def account_name(self, name):
        """Setter cho account_name: Xử lý khoảng trắng và IN HOA, chặn chuỗi rỗng"""
        cleaned_name = name.strip()
        if not cleaned_name:
            print("Tên tài khoản không được để trống")
            return
        self._account_name = cleaned_name.upper()

    # 4. Class Method & Static Method
    @staticmethod
    def validate_account_number(account_number):
        """Kiểm tra số tài khoản phải gồm đúng 10 chữ số"""
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        """Cập nhật phí giao dịch cho toàn hệ thống, chặn phí âm"""
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            print(f"Phí giao dịch hiện tại vẫn là {cls.transaction_fee:,} VND")
            return False
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")
        return True

    # 5. Instance Methods
    def deposit(self, amount):
        """Nạp tiền vào tài khoản (Bẫy số tiền <= 0)"""
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư mới: {self.balance:,} VND")

    def withdraw(self, amount):
        """Rút tiền từ tài khoản (Bẫy số tiền <= 0 và bẫy số dư không đủ)"""
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        
        total_deduction = amount + BankAccount.transaction_fee
        if self.__balance < total_deduction:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            print(f"Số dư mới: {self.balance:,} VND")
            return

        self.__balance -= total_deduction
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
        print(f"Số dư mới: {self.balance:,} VND")

    def display_info(self):
        """In thông tin chi tiết tài khoản hiện tại"""
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


def main():
    # Khởi tạo tài khoản hiện tại ban đầu là None
    current_account = None

    # Hệ thống Menu CLI chạy liên tục
    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        # CHỨC NĂNG 1: MỞ TÀI KHOẢN MỚI
        if choice == "1":
            print("\n--- MỞ TÀI KHOẢN MỚI ---")
            while True:
                acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
                if BankAccount.validate_account_number(acc_num):
                    break
                print("Số tài khoản không hợp lệ!")
                print("Số tài khoản phải gồm đúng 10 chữ số.\n")
            
            acc_name = input("Nhập tên chủ tài khoản: ")
            # Khởi tạo đối tượng BankAccount mới
            current_account = BankAccount(acc_num, acc_name)
            
            # Kiểm tra bẫy nếu người dùng nhập tên trống ngay từ lúc tạo tài khoản
            if current_account.account_name == "":
                print("Mở tài khoản thất bại do tên không hợp lệ. Vui lòng thử lại!")
                current_account = None
            else:
                print("Mở tài khoản thành công!")
                print(f"Số tài khoản: {current_account.account_number}")
                print(f"Tên chủ tài khoản: {current_account.account_name}")

        # BẪY DỮ LIỆU: KIỂM TRA ĐÃ TẠO TÀI KHOẢN CHƯA CHO CÁC CHỨC NĂNG 2, 3, 4
        elif choice in ["2", "3", "4"] and current_account is None:
            print("\nHệ thống chưa có thông tin tài khoản")
            print("Vui lòng mở tài khoản ở Chức năng 1 trước.")

        # CHỨC NĂNG 2: XEM THÔNG TIN TÀI KHOẢN
        elif choice == "2":
            print("\n--- THÔNG TIN TÀI KHOẢN ---")
            current_account.display_info()

        # CHỨC NĂNG 3: GIAO DỊCH NẠP / RÚT TIỀN
        elif choice == "3":
            print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
            print("1. Nạp tiền")
            print("2. Rút tiền")
            tx_type = input("Chọn loại giao dịch (1-2): ").strip()
            
            if tx_type not in ["1", "2"]:
                print("Lựa chọn loại giao dịch không hợp lệ.")
                continue
                
            try:
                amount = int(input("Nhập số tiền giao dịch: ").strip())
            except ValueError:
                print("Số tiền nhập vào phải là ký tự số hợp lệ.")
                continue

            if tx_type == "1":
                current_account.deposit(amount)
            elif tx_type == "2":
                current_account.withdraw(amount)

        # CHỨC NĂNG 4: CẬP NHẬT TÊN CHỦ TÀI KHOẢN
        elif choice == "4":
            print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
            new_name = input("Nhập tên mới: ")
            
            # Lưu lại tên cũ để kiểm tra xem setter có từ chối chuỗi rỗng hay không
            old_name = current_account.account_name
            current_account.account_name = new_name
            
            if current_account.account_name != old_name:
                print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")

        # CHỨC NĂNG 5: ĐỔI PHÍ GIAO DỊCH HỆ THỐNG
        elif choice == "5":
            print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
            print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
            try:
                new_fee = int(input("Nhập phí giao dịch mới: ").strip())
            except ValueError:
                print("Phí giao dịch phải là một số nguyên hợp lệ.")
                continue
            
            # Gọi Class Method để cập nhật dữ liệu tầng Class
            BankAccount.update_transaction_fee(new_fee)

        # CHỨC NĂNG 6: THOÁT CHƯƠNG TRÌNH
        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break

        else:
            print("\nLựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 6.")


if __name__ == "__main__":
    main()