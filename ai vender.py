# 飲料販賣機類
class VendingMachine:
    def __init__(self):
        """初始化販賣機，設置餘額和飲料庫存"""
        self.balance = 0  # 機器內的餘額（投入但未使用的金錢）
        # 飲料庫存字典，包含價格和數量
        self.inventory = {
            "水": {"price": 20, "quantity": 10},
            "茶": {"price": 25, "quantity": 8},
            "咖啡": {"price": 30, "quantity": 5},
            "果汁": {"price": 35, "quantity": 6},
            "汽水": {"price": 28, "quantity": 7},
        }

    def display_menu(self):
        """顯示飲料菜單和目前餘額"""
        print("\n=== 飲料販賣機 ===")
        # 遍歷所有飲料並顯示價格和庫存狀態
        for name, info in self.inventory.items():
            # 根據數量判斷是否有貨
            stock = "有" if info["quantity"] > 0 else "無"
            print(f"{name}: ${info['price']} ({stock})")
        # 顯示目前投入的金額
        print(f"目前餘額: ${self.balance}")

    def insert_money(self, amount):
        """投入金錢到販賣機"""
        if amount > 0:
            # 增加販賣機餘額
            self.balance += amount
            print(f"已投入 ${amount}，目前餘額: ${self.balance}")
        else:
            # 拒絕非正數金額
            print("請投入正數金額")

    def purchase(self, drink_name):
        """購買飲料並更新庫存和餘額"""
        # 檢查飲料是否存在
        if drink_name not in self.inventory:
            print("此飲料不存在")
            return False

        # 獲取飲料資訊
        drink = self.inventory[drink_name]

        # 檢查飲料是否有庫存
        if drink["quantity"] <= 0:
            print(f"{drink_name}已售完")
            return False

        # 檢查餘額是否充足
        if self.balance < drink["price"]:
            print(f"金額不足，需要 ${drink['price']}，目前餘額: ${self.balance}")
            return False

        # 扣除購買金額並減少庫存
        self.balance -= drink["price"]
        drink["quantity"] -= 1
        print(f"購買成功！獲得 {drink_name}，手持餘額: ${self.balance}")
        return True

    def refund(self):
        """退回餘額"""
        if self.balance > 0:
            # 退回所有餘額
            print(f"退款 ${self.balance}")
            self.balance = 0
        else:
            print("沒有餘額可退款")

    def run(self):
        """運行主程式迴圈"""
        while True:
            # 顯示菜單
            self.display_menu()
            print("\n選項:")
            print("1. 投入金錢")
            print("2. 購買飲料")
            print("3. 退款")
            print("4. 離開")

            # 獲取使用者輸入
            choice = input("請選擇: ").strip()

            # 根據選擇執行相應動作
            if choice == "1":
                # 投入金錢
                try:
                    amount = int(input("投入金額: $"))
                    self.insert_money(amount)
                except ValueError:
                    # 處理非數字輸入
                    print("請輸入有效的金額")

            elif choice == "2":
                # 購買飲料
                drink = input("輸入飲料名稱: ").strip()
                self.purchase(drink)

            elif choice == "3":
                # 退款
                self.refund()

            elif choice == "4":
                # 結束程式
                print("感謝使用！")
                break

            else:
                # 無效選項
                print("無效選項")


# 程式入口點
if __name__ == "__main__":
    # 建立兩台販賣機實例
    machine1 = VendingMachine()  # 機器1
    machine2 = VendingMachine()  # 機器2
    
    print("====== 演示兩台獨立的販賣機 ======\n")
    
    # 機器1：投入100元
    print("[機器1] 投入100元")
    machine1.insert_money(100)
    print(f"機器1餘額: {machine1.balance}\n")
    
    # 機器2：投入50元
    print("[機器2] 投入50元")
    machine2.insert_money(50)
    print(f"機器2餘額: {machine2.balance}\n")
    
    # 看，兩台機器各自獨立！
    print("--- 看，兩台機器的餘額各自獨立 ---")
    print(f"機器1餘額: {machine1.balance}")
    print(f"機器2餘額: {machine2.balance}\n")
    
    # 機器1購買水
    print("[機器1] 購買水")
    machine1.purchase("水")
    print(f"機器1餘額: {machine1.balance}")
    print(f"機器1水的庫存: {machine1.inventory['水']['quantity']}\n")
    
    # 機器2購買水
    print("[機器2] 購買水")
    machine2.purchase("水")
    print(f"機器2餘額: {machine2.balance}")
    print(f"機器2水的庫存: {machine2.inventory['水']['quantity']}\n")
    
    # 看，兩台機器的水庫存也各自獨立！
    print("--- 看，兩台機器的庫存也各自獨立 ---")
    print(f"機器1水的庫存: {machine1.inventory['水']['quantity']}")
    print(f"機器2水的庫存: {machine2.inventory['水']['quantity']}")
