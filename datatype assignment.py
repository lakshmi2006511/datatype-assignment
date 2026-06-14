a=10
b=3.6
c="dhana"
d=[1,2,3]
e={"name":"dhana"}

print(type(a))
print(type(b))
print(type(c))
print(type(d))
# print(type(e))


import statistics
numbers=[10,20,30,40,50]
print("mean:",statistics.mean(numbers))
print("median:",statistics.median(numbers))
print("standard deviation:",statistics.stdev(numbers))

text=input("enter a sentence:")
words=text.split()
count={}
for word in words:
    count[word]=count.get(word,0)+1
print(count)    



class person:
    def __init__(self,name,age):
      self.name=name
      self.age=age
p1=person("lakshmi",20)
print(p1.name)
print(p1.age)    