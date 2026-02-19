from operator import itemgetter
lst=[("Sandwich",200),("Pizza",300),("Burger",150),("Panipuri",100),("Pasta",300)]
print("Orignal list:",lst)
new_lst=[]
new_lst=sorted(lst,key=itemgetter(1,0),reverse=True)
print("Sorted list",new_lst)
