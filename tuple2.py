lst=[(1,"Srikant",16),(2,"Jai",17),(3,"Vishnu",15)]
print("Orignal list: ",lst)
l1=[]
l2=[]
l3=[]
for i in lst:
    l1.append(i[0])
    l2.append(i[1])
    l3.append(i[2])

print("List of names=",l2)
print("List of roll no.=",l1)
print("List of age=",l3)    
