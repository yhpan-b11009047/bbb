# BMI 函式 要有註解
def calculate_bmi(weight, height):  
    """
    計算 BMI（Body Mass Index）值。
    
    參數:
    weight (float): 體重，單位為公斤。
    height (float): 身高，單位為公尺。
    
    回傳:
    float: 計算出的 BMI 值。
    """
    if height <= 0:
        raise ValueError("身高必須大於零")
    if weight <= 0:
        raise ValueError("體重必須大於零")
    bmi = weight / (height ** 2)
    return bmi


def get_bmi_status(bmi):
    """
    根據 BMI 值判斷體型分級。
    
    參數:
    bmi (float): BMI 值
    
    回傳:
    str: 體型分級說明
    """
    if bmi < 18.5:
        return "過輕 🟡"
    elif bmi < 24:
        return "適中 🟢"
    elif bmi < 27:
        return "過重 🟠"
    else:
        return "肥胖 🔴"


def main():
    """主程式 - BMI 計算器"""
    print("=" * 40)
    print("        歡迎使用 BMI 計算器")
    print("=" * 40)
    
    while True:
        try:
            # 輸入驗證
            while True:
                try:
                    weight = float(input("\n請輸入體重（公斤）: "))
                    if weight <= 0:
                        print("❌ 體重必須大於零，請重新輸入")
                        continue
                    break
                except ValueError:
                    print("❌ 輸入無效，請輸入數字")
            
            while True:
                try:
                    height = float(input("請輸入身高（公尺）: "))
                    if height <= 0:
                        print("❌ 身高必須大於零，請重新輸入")
                        continue
                    break
                except ValueError:
                    print("❌ 輸入無效，請輸入數字")
            
            # 計算 BMI
            bmi_value = calculate_bmi(weight, height)
            status = get_bmi_status(bmi_value)
            
            # 顯示結果
            print("\n" + "=" * 40)
            print(f"體重: {weight} kg")
            print(f"身高: {height} m")
            print(f"BMI 值: {bmi_value:.2f}")
            print(f"分級: {status}")
            print("=" * 40)
            
        except ValueError as e:
            print(f"❌ 計算錯誤: {e}")
        
        # 詢問是否繼續
        while True:
            again = input("\n是否繼續計算? (y/n): ").strip().lower()
            if again == 'y':
                break
            elif again == 'n':
                print("\n感謝使用！再見！👋")
                return
            else:
                print("❌ 輸入無效，請輸入 'y' 或 'n'")


# 主程式
if __name__ == "__main__":
    main()


