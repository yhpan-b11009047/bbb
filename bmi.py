
print("bmi<18過輕;>24過重")

while(True):
    while(True):
        h = input("請輸入身高cm：")
        if str.isdigit(h) :
        
            fh = float(h)
            break
        else:
            print("輸入無效！")

    while(True):
        w = input("請輸入體重kg:")
        if str.isdigit(w):
            fw = float(w)
            break
        else:
            print("輸入無效！")

    bmi=fw/((fh/100)*(fh/100))
    print(f"BMI: {bmi:.2f}")

    if bmi < 18.5 :
        print("過輕")
    elif bmi > 24:
        print("過重")
    else:
        print("適中")
    
    again = input("\n是否繼續計算? (y/n): ").strip().lower()
    if again != 'y':
        print("感謝使用！")
        break




