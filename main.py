def temperature_converter():
    print("Temperature Converter")
    print("Available units: C(Celsius), F(Fahrenheit), K(Kelvin")

    from_unit = input("Please enter source unit (C/F/K): ").upper()
    to_unit = input("Enter traget unit (C/F/K): ").upper()

    print ("Enter temperature in", from_unit, ":")
    temp = float(input())

    if from_unit == "C":
        celsius = temp
    elif from_unit == "F":
        celsius = (temp - 32) * 5/9
    elif from_unit == "K":
        celsius = temp - 273.15
    else:
        print("Invalid unit")
        return

    if to_unit == "C":
        result = celsius
    elif to_unit == "F":
        result = (celsius * 9 / 5) + 32
    elif to_unit == "K":
        result = celsius + 273.15
    else:
        print("Invalid unit")
        return

    print()
    print(temp, from_unit, "is equal to", round(result, 2), to_unit)

temperature_converter()
