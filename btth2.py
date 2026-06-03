atm_vault_balance = 50000000
user_account_balance = 10000000

def display_balances():
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")

def deposit_money(amount):
    global user_account_balance, atm_vault_balance
    if amount <= 0:
        print("Số tiền không hợp lệ")
        return False
    
    user_account_balance += amount
    atm_vault_balance += amount
    return True

def check_withdrawal_rules(amount):
    if amount <= 0:
        return "INVALID_AMOUNT"
    if amount % 50000 != 0:
        return "NOT_MULTIPLE_OF_50K"
    
    fee = 1100
    total_deduction = amount + fee
    
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    
    return "OK"

def execute_withdrawal(amount):
    global user_account_balance, atm_vault_balance
    fee = 1100
    total_deduction = amount + fee
    
    user_account_balance -= total_deduction
    atm_vault_balance -= amount
    
    print("Giao dịch đang xử lý...")
    print(f"Phí giao dịch: {fee:,} VND")
    print(f"Bạn đã rút thành công {amount:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")

def main():
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")
        
        choice = input("Vui lòng chọn giao dịch (1-4): ")
        
        if choice == "1":
            display_balances()
            
        elif choice == "2":
            print("--- NẠP TIỀN ---")
            val = input("Nhập số tiền muốn nạp: ")
            if val.isdigit():
                amount = int(val)
                if deposit_money(amount):
                    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
            else:
                print("Số tiền không hợp lệ")
                
        elif choice == "3":
            print("--- RÚT TIỀN ---")
            val = input("Nhập số tiền cần rút: ")
            if val.isdigit():
                amount = int(val)
                status = check_withdrawal_rules(amount)
                
                if status == "OK":
                    execute_withdrawal(amount)
                elif status == "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: Số dư tài khoản không đủ")
                elif status == "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ")
                elif status == "NOT_MULTIPLE_OF_50K":
                    print("Số tiền rút phải là bội số của 50,000")
                elif status == "INVALID_AMOUNT":
                    print("Số tiền không hợp lệ")
            else:
                print("Số tiền không hợp lệ")
                
        elif choice == "4":
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")

if __name__ == "__main__":
    main()