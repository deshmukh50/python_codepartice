#print - output
print("welcome to cca")
print("we are learing python")

#varibles -store
a="radhika"
b=10
c=10.5
d=True

#scanf - input function
username=input("enter your name:")
print("hello"+ username)

#arithmetic operator
print(2+3)
print(2-2)
print(2*2)
print(3/2)
print(3//2)
print(3%2)
print(3**2)

#comparison operator
print(2==3)
print(2!=2)
print(2>2)
print(3<2)
print(3>=2)
print(3<=2)

#logical operator
print(2==2 and 3==3)
print(2==2 or 3==2)
print(not(2==2))

#membership operator
print("r" in "radhika")
print("r" not in"radhika")

#identity operator
x=10
y=10
print(x is y)
print(x is not y)

#build data type of python
#list
fruits=["apple","mango","kiwi","banana"]
print(fruits)

#list length
fruits=["apple","mango","kiwi","banana"]
print(len(fruits))

#list constructor
fruits=list(("apple","mango","kiwi","banana"))
print(fruits)

#access list items
fruits=["apple","mango","kiwi","banana","orange"]
print(fruits[1])
print(fruits[1:5])
print(fruits[4:])
print(fruits[:4])

#change list items
#change the rang of items values
fruits=["apple","mango","kiwi","banana","orange","pineapple"]
fruits[3:6]=["grapes","watermelone","strawberry"]
print(fruits)

#insert items
fruits=["apple","mango","kiwi","banana","pineapple"]
fruits.insert(4,"watermelone")
print(fruits)

#add list items
#append method
fruits=["apple","mango","kiwi","banana","pineapple"]
fruits.append("watermelone")
print(fruits)

#extend method
fruits=["apple","mango","kiwi","banana","pineapple"]
num=[1,2,3,4]
fruits.extend(num)
print(fruits)

#remove method
fruits=["apple","mango","kiwi","banana","pineapple"]
fruits.remove("mango")
print(fruits)

#pop method
fruits=["apple","mango","kiwi","banana","pineapple"]
fruits.pop(1)
print(fruits)

#delete keyword
fruits=["apple","mango","kiwi","banana","pineapple"]
del fruits[2]
print(fruits)

#deleting a list
fruits=["apple","mango","kiwi","banana","pineapple"]
del fruits
print(fruits)

#clear method
fruits=["apple","mango","kiwi","banana","pineapple"]
fruits.clear()
print(fruits)

#sort list
fruits=["apple","mango","kiwi","banana","pineapple"]
fruits.sort()
print(fruits)

#reverse sorting
fruits=["apple","mango","kiwi","banana","pineapple"]
fruits.sort(reverse=True)
print(fruits)

#copy list
fruits=["apple","mango","kiwi","banana","pineapple"]
newlist= fruits.copy()
print(newlist)

#join list
list1=["apple","mango","kiwi","banana","pineapple"]
list2=[1,2,3,4,5]
list3=list1+list2
print(list3)

#tuple
fruits=["apple","mango","kiwi","banana","pineapple"]
print("fruits")

#tuple length
fruits=("mango","grapes","banana","kiwi","pineapple")
print(len(fruits))

#tuple constructor
fruits=tuple(("mango","grapes","banana","kiwi","pineapple"))
print(fruits)

#access tuple items
fruits=tuple(("mango","grapes","banana","kiwi","pineapple"))
print(fruits[2])
print(fruits[1:5])
print(fruits[:5])
print(fruits[1:])

#update tuple
fruits=("mango","grapes","banana","pineapple")
x=list(fruits)
x[1]="kiwi"
y=tuple(x)
print(y)

#inserting item into a tuple
fruits=("mango","grapes","banana","pineapple")
x=list(fruits)
x.insert(2,"kiwi")
y=tuple(x)
print(y)

#unpack tuple
fruits=("mango","grapes","banana")
(orange,yellow,green)=fruits
print(orange)
print(yellow)
print(green)

#using astresks
fruits=("mango","papya","grapes","banana")
(*orange,yellow,green)=fruits
print(orange)
print(yellow)
print(green)

#join tuple
#method1
fruits=("mango","papya","grapes","banana")
(*orange,yellow,green)=fruits
print(orange)
print(yellow)
print(green)

#method2
t1=("a","b","c")
t2=(1,2,3)
#convert tuple into list
l1=list(t1)
l2=list(t2)
#used extended method 2 connect 2 list stored it inside l
l1.extend(l2)
#convert extended list into tuple
x=tuple(l1)
print(x)

#sets
fruits={"mango","pineapple","kiwi"}
print(fruits)

#set length
fruits={"mango","pineapple","kiwi","watermelon"}
print(len(fruits))

#set constructor
num={1,2,3,4}
fruits={"mango","pineapple","kiwi","watermelon"}
print(num)
print(fruits)

#Access set items
fruits={"mango","pineapple","kiwi","watermelon"}
print(fruits)
for x in fruits:
    print(x)

#check set or not membership operator
fruits={"mango","pineapple","kiwi","watermelon"}
print("kiwi" in fruits)
print("mango"not in fruits)

#add set items
fruits={"mango","pineapple","kiwi","watermelon"}
fruits.add("grapes")
print(fruits)

#add sets
fruits={"mango","pineapple","kiwi","watermelon"}
num={1,2,3,4}
fruits.update(num)
print(fruits)

#remove sets items
fruits={"mango","pineapple","kiwi","watermelon"}
fruits.remove("mango")
print(fruits)

#discard method
fruits={"mango","pineapple","kiwi","watermelon"}
fruits.discard("mango")
print(fruits)

#pop method
fruits={"mango","apple","kiwi","watermelon"}
fruits.pop()
print(fruits)

#clear method
fruits={"mango","apple","kiwi","watermelon"}
fruits.clear()
print(fruits)

#delete method
fruits={"mango","apple","kiwi","watermelon"}
del fruits
print(fruits)

#join sets
#union method
set1={"a","b","c"}
set2={1,2,3}
set3=set1.union(set2)
print(set3)

#or operator
set1={"a","b","c"}
set2={1,2,3}
set3=set1|set2
print(set3)

#join multiple sets
set1={"a","b","c"}
set2={1,2,3}
set3={"kiwi","banana","drangnafruit"}
set4=set1.union(set2,set3)
print(set4)

#update method
#intersection method
set1={"a","b","e"}
set2={"a","b","c","d","e"}
set3=set1.intersection(set2)
print(set3)

#python dictionary
stud1={
    "name":"radhika",
    "age": 19,
    "marks" : 98,
    "grade":"a",
}
print(stud1)

#accesing dictionary items values
stud1={
    "name":"radhika",
    "age": 19,
    "marks" : 98,
    "grade":"a",
}
print(stud1["age"])

#dictionary length
stud1={
    "name":"radhika",
    "age": 19,
    "marks" : 98,
    "grade":"a",
}
print(len(stud1))

#dictionary length
stud1={
    "name":"radhika",
    "age": 19,
    "marks" : [78,73,67,89,60],
    "grade": {
        "class7":"A",
        "class8":"B",
        "class9":"C",
        "class10":"D"
    }
}
print(stud1["grade"]["class"])

#dictionary constructor
car= dict(brand="ford",model="musting",year=1964)
print(car)

#get method
car= dict(brand="ford",model="musting",year=1964)
x=car.get("brand")
print(x)

#keys method
stud1={
    "name":"radhika",
    "age": 19,
    "marks" : [78,73,67,89,60],
    "grade": {
        "class7":"A",
        "class8":"B",
        "class9":"C",
        "class10":"A"
    }
}
x=stud1.keys()
print(x)

#value method
stud1={
    "name":"radhika",
    "age": 19,
    "marks" : [78,73,67,89,60],
    "grade": {
        "class7":"A",
        "class8":"B",
        "class9":"C",
        "class10":"A"
    }
}
x=stud1.values()
print(x)

#items method
stud1={
    "name":"radhika",
    "age": 19,
    "marks" : 98,
    "grade": "A"
    
}
x=stud1.items()
print(x)

#change dictionary items
car={
    "brand":"ford",
    "mpdel": "mustang",
    "year" : 1984
    
}
car["year"]=1994
print(car)

#update dictionary/ methods
car={
    "brand":"ford",
    "mpdel": "mustang",
    "year" : 1984
    
}
car.update({"color":"red"})
print(car)

#add dictionary items
car={
    "brand":"ford",
    "model": "mustang",
    "year" : 1984
    
}
car["color"]="red"
print(car)

#remove dictionary items
car={
    "brand":"ford",
    "model": "mustang",
    "year" : 1984
    
}
car.pop("model")
print(car)

#pop items method
car={
    "brand":"ford",
    "model": "mustang",
    "year" : 1984
    
}
car.popitem()
print(car)

#delete keyword
car={
    "brand":"ford",
    "model": "mustang",
    "year" : 1984
    
}
del car["brand"]
print(car)

#clear method
car={
    "brand":"ford",
    "model": "mustang",
    "year" : 1984
    
}
car.clear()
print(car)

#copy method
car={
    "brand":"ford",
    "model": "mustang",
    "year" : 1984
    
}
x=car.copy()
print(x)

#control statements
#if/else
age=int(input("enter your age"))

if age>=18:
    print("you can vote")
else:
    print("you can vote")

#control statements
#if/elif/else
age=int(input("enter your age"))

if age>=60:
    print("Rs.600")
elif age>=20:
    print("Rs.400")    
else:
    print("Rs.200")   

#nested if,else

#multiple if
age=int(input("enter your age"))

if age>=60:
 print("Rs.600")
if age>=40:
 print("Rs.600")
if age>=20:
 print("Rs.600")
if age<20:
 print("Rs.600")

#15-4-25
#expection only
try:
    print(x)
except:
    print("variable x is not defined")
    
#multiple expection
try:
    print(x)
except NameError:
    print("variable x is not defined")
except:
    print("something else went wrong") 