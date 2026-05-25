while True:
    s = input("請輸入溫度：").strip()
    if s.lower() == "quit":
        break

    if s.count('.') > 1:                           
        print('只能有一個小數點')
    elif s.isdigit() or s[1:].replace('.','').isdigit():          
        if s[0] == '-' or s[0].isdigit():           
            temp = float(s)
            print(f'攝氏 {temp} 度等於華氏 {(temp*9/5)+32 :+5.1f} 度')
            print(f'華氏 {temp} 度等於攝氏 {(temp-32)*5/9 :+5.1f} 度')
        else:
            print("只能以數字或負號開頭")
    else:
        print("輸入的溫度無法轉換！")