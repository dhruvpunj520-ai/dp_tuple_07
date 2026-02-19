name_lst=[("Prince",),("Sparsh",),("Ravi",),("Shaun",),"Priya","Himanshi","Nitya"]
print("Names of boys and girls:",name_lst)
c1=0
c2=0
for name in name_lst:
    if(isinstance (name,tuple)):
        c1=c1+1
    else:
        c2=c2+1
print("Number of girls: ",c2)
print("Number of boys: ",c1)
        
