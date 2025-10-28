# f1=lambda a,b:a+b
# print(f1(10,20))


# gst=0.18
# price=[100,200,350,700,560]
# newprice=[]
# for x in price:
#     newprice.append((gst*x)+x)
# print(newprice)
# newprice=map(lambda x:(x*gst)+x,price)
# print(list(newprice))

# age=[12,45,76,23,13,78,40]
# eli_for_vote=list(filter(lambda n:n>18,age))
# print(eli_for_vote)

qty=[12,2,3,4,6,9]
price=[100,222,400,670,567,450]
price_qty=map(lambda x,y:x*y,qty,price)
print(list(price_qty))

