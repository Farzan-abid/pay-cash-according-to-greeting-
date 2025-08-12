#input a greeting from user

greeting=input("Greeting:")

#give 100$ if greeting is hello
if(greeting.upper().strip()=="HELLO"):
    print('$0')
#give 20$ if the first alphabet of greeting is h but the greeting is not hello
elif greeting.upper().strip()[0]=='H' and greeting.upper().strip()!="HELLO":
    print("$20")

#give 20$ dollar if greeting is not hello anf the first alphabet of greeting is not 'h'
else:
    print("$100")