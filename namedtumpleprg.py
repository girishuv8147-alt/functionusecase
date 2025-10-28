from collections import namedtuple

product=namedtuple('product',['id','name','price'])
p1=product(100,'desktop',56000)
print(p1.name)