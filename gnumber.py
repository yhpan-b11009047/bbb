import random

def guessAnInt(start=1, end=100): 
    answer = random.randint(start, end)
    count = 0
    print(f"請猜一個 {start} 到 {end} 之間的整數 ")

    while True:
        s = input(f"請輸入數字 ({start}~{end})，或輸入 quit 離開：").strip()     
        if s.lower() == 'quit':
            print(f"答案 {answer}。")
            break       
        try:
            guess = int(s)
            count += 1
            
            if guess < start or guess > end:
                print(f"超出範圍")
                continue           
            if guess == answer:
                print(f"答對了！答案 {answer}，猜了 {count} 次。")
                break
            elif guess < answer:
                print("太小")
                start = guess  
            else:
                print("太大")
                end = guess                 
        except ValueError:
            print("格式錯誤")


guessAnInt()

