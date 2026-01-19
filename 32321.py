file=open(r"C:\Users\Sandro\Downloads\1liv25 (1)\5.txt","r")
print(file)
righe = file.readlines()
file.close()
print(righe)
numeri = []
for i in range(len(righe)):
    try:
        num=int(righe[i])
        numeri.append(num)
    except:
        print("the value in", i ,"its not a int |", righe[i])
def media(x):
    somma=0
    for i in range(len(x)):
        somma=x[i]+somma
    med=somma/len(x)
    return med
print("averge", media(numeri))
print("max", max(numeri))
print("min", min(numeri))