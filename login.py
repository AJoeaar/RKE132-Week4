#Ülesandeks on luua lihtne vorm kasutaja andmete kontrollimiseks. Nimelt kasutajanime ja parooli kontroll.
#Kiire kasutus (python3.13 login.py)
# (!=) = ei ole

username = input("Sisesta kasutajanimi:")
password = input("Sisesta parool:")


""" if username == "user":
    if password == "1234":
        print("Welcome!")
    else:
        print("Access denied!")
else:
    print("Access denied!")
 """
#and
""" 
if username =="user" and password == "1234":
    print("Welcome!")
else:
    print("Access denied!") """

#or

if username !="user" or password != "1234":
    print("Access denied!")
    print("Welcome!")
else:
    print("Welcome!")