def display_option():
     print("-"*23)
     print("Temperature Converter\n\n1. Celsius → Fahrenheit\n2. Fahrenheit → Celsius\n3. Celsius → Kelvin\n4. Kelvin → Celsius\n5. Fahrenheit → Kelvin\n6. Kelvin → Fahrenheit\n7. Exit")
     print("-"*23)
     
def CelsiusToFahrenheit(value):
    return round((value*9/5)+32,2)

def FahrenheitToCelsius(value):
    return round((value-32)*5/9,2)

def CelsiusToKelvin(value):
    return round(value+273.15,2)

def KelvinToCelsius(value):
    return round(value-273.15,2)

def FahrenheitToKelvin(value):
    return round(((value-32)*5/9)+273.15,2)

def KelvinToFahrenheit(value):
    return round(((value-273.15)*9/5)+32,2)

while True:
    display_option()
    operationstr=input("Enter Menue Number:").strip()
    if operationstr.isdigit():
        operation=int(operationstr)
    else:
        print("Invalid Input! Please enter a numeric value.")
        continue
    
    if operation==7:
        print("EXITING.....")
        break
    elif operation==1:
        while True:      
            try:
                 value=round(float(input("Enter Temperature in Celsius: ").strip()),2)
                 break
            except ValueError:
                    print("Invalid Input. Please enter a numeric value.")
        print(f"{value}°C -> {CelsiusToFahrenheit(value)}°F")             
    elif operation==2:
         while True:      
            try:
                 value=round(float(input("Enter Temperature in Fahrenheit: ").strip()),2)
                 break
            except ValueError:
                    print("Invalid Input. Please enter a numeric value.")
         print(f"{value}°F -> {FahrenheitToCelsius(value)}°C")   
    elif operation==3:
         while True:      
            try:
                 value=round(float(input("Enter Temperature in Celsius: ").strip()),2)
                 break
            except ValueError:
                    print("Invalid Input. Please enter a numeric value.")
         print(f"{value}°C -> {CelsiusToKelvin(value)}K")
    elif operation==4:
         while True:      
            try:
                 value=round(float(input("Enter Temperature in Kelvin: ").strip()),2)
                 break
            except ValueError:
                    print("Invalid Input. Please enter a numeric value.")
         print(f"{value}K -> {KelvinToCelsius(value)}°C")
    elif operation==5:
         while True:      
            try:
                 value=round(float(input("Enter Temperature in Fahrenheit: ").strip()),2)
                 break
            except ValueError:
                    print("Invalid Input. Please enter a numeric value.")
         print(f"{value}°F -> {FahrenheitToKelvin(value)}K")    
    elif operation==6:
         while True:      
            try:
                 value=round(float(input("Enter Temperature in Kelvin: ").strip()),2)
                 break
            except ValueError:
                    print("Invalid Input. Please enter a numeric value.")
         print(f"{value}K -> {KelvinToFahrenheit(value)}°F")   
    else:
        print("Invalid Option! Please select a valid menu number between 1 and 7.")        

# °  ->  ALT+0176        