length_from_meter = {"am(attometers)": 1e18, "fm(femtometers)": 1e15,
                     "pm(picometers)": 1e12, "nm(nanometers)": 1e9,
                     "micm(micrometers)": 1e6,
                     "mm": 1000, "cm": 100, "dm": 10, "m": 1, "dam": 0.1,
                     "hm": 0.01, "km": 0.001,
                     "Mm": 1e-6, "Gm": 1e-9, "Tm": 1e-12, "in": 39.37,
                     "ft": 3.2808, "yd": 1.0936, "mi": 0.000621371}
mass_from_g = {"mg(milligrams)": 1000, "g": 1, "kg": 0.001,
               "lb(pounds)": 0.002205, "oz(ounces)": 0.03527}
speed_from_meter_per_second = {"m/s": 1, "km/s": 0.001, "km/h": 3.6,
                               "cm/s": 100, "mm/s": 1000, "ft/s": 3.28084,
                               "yd/s": 1.09361, "mph(miles per hour)": 2.23694}
area_from_metersquared = {"m2": 1, "cm2": 10000, "mm2": 1000000,
                          "km2": 0.000001, "ha(hectare)": 0.0001,
                          "ft2(square feet)": 10.7639,
                          "yd2(square yards)": 1.19599, "acres": 0.000247105,
                          "mi2": 1.07639e-5, "in2": 1550.003}
volume_from_metercube = {"mL": 1000000, "m3": 1, "cm3": 1000000, "L": 1000,
                         "mm3": 1e9, "km3": 1e-9, "ft3": 35.3147,
                         "yd3": 1.30795, "gallon": 264.172, "in3": 0.00595238}
time_from_hour = {"s": 3600, "min": 60, "h": 1, "day": 0.0416,
                  "week": 0.00595238, "month": 0.00137, "year": 1.14e-4}
energy_from_joul = {"Ws(wattsecond)": 1, "Wh(watthour)": 2.7778e-4,
                    "kWh(kilowatthour)": 2.7778e-7, "cal(calories)": 0.239006,
                    "kcal(kilocalories)": 0.000239006, "joule": 1,
                    "KJ(kilojoules)": 0.001, "mJ(millijoules)": 1000,
                    "micJ(microjoules)": 1e6, "nJ(nanojoules)": 1e9}
power_from_watt = {"kw(kilowatts)": 0.001, "hp(horsepower)": 0.00134102,
                   "joulepersecond": 1, "mW(milliwatts)": 1000,
                   "micW(microwatts)": 1e6, "nW(nanowatts)": 1e9}
pressure_from_pascel = {"pa(pascel)": 1, "kpa(kilopascal)": 0.001,
                        "MPa(megapascal)": 1e-6, "GPa(gigapascal)": 1e-9,
                        "atm(atmospheres)": 9.86923e-6,
                        "mbar(millibar)": 0.01, "bar": 1e-5, "mmHg": 7.5e-3,
                        "psi": 0.000145038}
angle_from_degree = {"degree": 1, "rad": 1.745329251e-2, "rev": 2.7e-3}

data = dict()
print("Welcome to unit converter")


# Normalized measurements map for case-insensitive lookup
measurements = {
    "length": length_from_meter,
    "mass": mass_from_g,
    "speed": speed_from_meter_per_second,
    "area": area_from_metersquared,
    "volume": volume_from_metercube,
    "time": time_from_hour,
    "energy": energy_from_joul,
    "power": power_from_watt,
    "pressure": pressure_from_pascel,
    "angle": angle_from_degree,
}

options = {
    'a': "length",
    'b': "mass",
    'c': "speed",
    'd': "area",
    'e': "volume",
    'f': "time",
    'g': "energy",
    'h': "power",
    'i': "pressure",
    'j': "angle"
}

user = None
u = None
u2 = None
while user != "QUIT" and u != "QUIT" and u2 != "QUIT":
    first_unit = None
    second_unit = None
    name_of_measurement = None
    measurement = None
    measure = None

    for i, j in zip(options.keys(), measurements.values()):
        print(f'{i}. {options[i]}:\n{list(j.items())}\n')

    user = input(
        """What's the meaurement type?
        (choose one of the letters or type 'QUIT' to exit)\n"""
    ).strip()
    if user.upper() == "QUIT":
        break

    while user not in list(options.keys()):
        print(
            """No such option. Check for
            misspelling or choose one of the letters.\n"""
        )
        user = input()

    measure = input("What do you want to measure?\n")
    measurement = measurements[options[user]]
    name_of_measurement = options[user]

    # read a non-negative float
    while True:
        try:
            num = float(input("What's the number?\n"))
            if num < 0:
                print("Please enter a non-negative number.")
                continue
            break
        except ValueError:
            print("Please enter a valid number (e.g. 12.5).")

    print("Available units:", list(measurement.keys()))

    # select first unit
    while True:
        u = input(
            "What's the first unit of measurement?\n"
        ).strip()
        if u not in list(measurement.keys()):
            print("No such option. Check for misspelling.")
        elif u in list(measurement.keys()):
            first_unit = measurement[u]
            break

    # select target unit
    while True:
        u2 = input("What unit do you want to convert it to?\n").strip()
        if u2 not in list(measurement.keys()):
            print("No such option. Check for misspelling.")
        elif u2 in list(measurement.keys()):
            second_unit = measurement[u2]
            break

    mainUnit = num / first_unit
    result = mainUnit * second_unit

    print(f'{result} {u2}')

    # store result
    if name_of_measurement not in list(data.keys()):
        data[name_of_measurement] = {}
    if measure not in list(data[name_of_measurement].keys()):
        data[name_of_measurement][measure] = {}
    data[name_of_measurement][measure][u2] = result

    print(data)
