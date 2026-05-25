


name = input("請輸入姓名")
year = int(input("請輸入年齡"))
print(f"{name}明年{year+1}歲")

n = int(input("請輸入整數"))
if n % 2 == 1 :
    print("odd")
else:
    print("even")


sum = 0
i = 1
while True:
     
    sum = sum + i
    i+=1
    if i == 101:
        break
print(sum)


for i in range(1,21):
    if i % 3 == 0 :
        print(i, end=' ')
    

fruits = ['apple', 'banana', 'cherry']
fruits.append('orange')
fruits[1]= 'mango'
print(fruits)


scores = { 'math':95,'english':60}
scores['science']=50
scores['math']= 40
for k,v in scores.items():
    print(f'科目{k}成績{v}')

def  is_adult(age):
     return age>=18

class rectangle:
    def __init__(self,width,length):
        self.width= width
        self.length= length
    def area(self):
        return self.length*self.width
    
rec = rectangle(5,10)
print(rec.area())

try:
    a =float(input()) 
    b = float(input()) 
    print(a/b)
except ValueError:
    print("error")
except ZeroDivisionError:
    print("error")

data=[1,2,3,4,5,6,7,8,9,10]
result = [i**2 for i in data if i%2 ==0]
print(result)

def calculate_total(*args, **kwargs):
    sum = 0
    for i in args:
        sum = sum + i
    dis = kwargs.get('discount',1.0)

    return sum* dis
print(calculate_total(1,2,3,4,5,discount=0.5))


students = [('Alice', 95), ('Bob', 88), ('Charlie', 95), ('David', 82)]
sorted_students=sorted(students,key=lambda x:( -x[1],x[0]))
print(sorted_students)


class Employee:
    def __init__(self,name,  base_salary):

        self.name= name
        self.base_salary= base_salary
    
  
    def get_pay(self):
        return self.base_salary
class Manager(Employee):
     def __init__(self,name,  base_salary,bonus):
         super().__init__(name,  base_salary)
         self.bonus= bonus
     def get_pay(self):
         return super().get_pay() + self.bonus
ma = Manager('m',100,50)
print(ma.name,ma.get_pay())
e = Employee('e',100)
print(e.name,e.get_pay())

while True:
    try:
        i = int(input())
        break
    except ValueError:
        print(" ValueError")