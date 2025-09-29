a = int(input("zadaj minimum intervalu:"))
b = int(input("zadaj maximum intervalu:"))
if a>b:
    print ("Chyba:minimum nesmie presahovat maximum")
else:
    x = int(input("zadaj cislo na overenie:"))
    if (a<=x) and (x<=b):
        print("cislo ",x," patri do intervalu <",a,",",b,">")
    else:
        print("cislo ",x," NEpatri do intervalu <",a,",",b,">")