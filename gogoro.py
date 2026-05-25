class Transport:
    def __init__(self, time):
        self.time = time

    def compute_time(self):
        # 計算超過 6 分鐘的部分
        if self.time > 6:
            return self.time - 6
        else:
            return 0

    def compute_price(self):
        # 空函數，留給子類別覆蓋
        pass

class Wemo(Transport):
    def __init__(self, time, age):
        super().__init__(time)
        self.age = age

    def compute_price(self):
        extra_time = self.compute_time()
        if self.age <= 24:
            # 前6分鐘9元，之後每分鐘1.5元
            return 9 + extra_time * 1.5
        else:
            # 前6分鐘15元，之後每分鐘2.5元
            return 15 + extra_time * 2.5

class Goshare(Transport):
    def __init__(self, time, motorcycle_type):
        super().__init__(time)
        self.motorcycle_type = motorcycle_type

    def compute_price(self):
        extra_time = self.compute_time()
        if self.motorcycle_type.lower() == "viva":
            # 前6分鐘15元，之後每分鐘2.5元
            return 15 + extra_time * 2.5
        elif self.motorcycle_type.lower() == "gogoro2":
            # 前6分鐘25元，之後每分鐘2.5元
            return 25 + extra_time * 2.5
        else:
            return 0.0

def main():
    while True:
        try:
            time_input = int(input("請輸入預計使用時間(分鐘)： "))
            brand = input("您想使用哪款機車?'Wemo'或'Goshare'： ").strip()

            vehicle = None # 用來存放多型的物件

            if brand.lower() == 'wemo':
                age = int(input("你現在幾歲?： "))
                vehicle = Wemo(time_input, age)
            elif brand.lower() == 'goshare':
                m_type = input("你想騎那款Gogoro? 'Viva'或'Gogoro2'： ").strip()
                vehicle = Goshare(time_input, m_type)
            
            if vehicle:
                # 這裡體現了多型：不論 vehicle 是 Wemo 還是 Goshare，都呼叫同樣的方法
                print(f"所需費用： {vehicle.compute_price():.1f}")
            else:
                print("輸入的品牌無效。")

        except ValueError:
            print("請輸入正確的數字格式。")

        cont = input("繼續玩嗎？若想繼續玩，請按'y'或'Y': ")
        if cont.lower() != 'y':
            break

if __name__ == "__main__":
    main()