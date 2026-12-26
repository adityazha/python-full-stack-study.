#practical no: 1
#decesion making

print("simple ai decision making program")
print("-------------------------------")

Temperature = int(input("Enter the temperature (in \u00B0C) : "))

if Temperature > 30 :
    print("it's hot outside , wear pleasent clothes and stay hydrated")
elif Temperature >= 20 and Temperature <=30 :
    print("the weather is pleasant , you can wear comfortable clothes")
else :
    print("it's cold outside , wear warm clothes and stay cozy")