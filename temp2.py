def get_valid_number():
    while True:
        s = input("請輸入攝氏溫度（輸入 quit 離開）：").strip()
        
        if s.lower() == "quit":
            return None  

        try:
            temp = float(s)
            c_to_f = (temp * 9 / 5) + 32
            return c_to_f 
            
        except ValueError:
            print("錯誤：請輸入正確的數字格式")


f = get_valid_number()

if f is not None:
   
    print(f'華氏 {f:>+6.1f} 度')
else:
    print("程式已正常結束。")