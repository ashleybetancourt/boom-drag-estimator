# Boom Extension Drag Estimator
# Created by Ashley Betancourt

import math

def get_air_density(altitude_ft):
    altitude_m = altitude_ft * 0.3048
    sea_level_density = 1.225  # kg/m³ at sea level
    scale_height = 8500  # meters
    return sea_level_density * math.exp(-altitude_m / scale_height)

while True:
    print("\n=== Boom Drag Estimator ===")
    
    # Boom length input
    retracted_length_ft = float(input("Enter retracted boom length (in feet): "))
    extension_length_ft = float(input("Enter boom extension length (in feet): "))
    total_length_m = (retracted_length_ft + extension_length_ft) * 0.3048

    # Boom diameter input
    use_default_diameter = input("Use default boom diameter of 0.2 meters? (Y/N): ").strip().lower()
    if use_default_diameter == 'y':
        diameter = 0.2
    else:
        diameter = float(input("Enter boom diameter (in meters): "))

    # Drag coefficient input
    use_default_cd = input("Use default drag coefficient of 1.0? (Y/N): ").strip().lower()
    if use_default_cd == 'y':
        cd = 1.0
    else:
        cd = float(input("Enter drag coefficient: "))

    # Airspeed and altitude input
    speed_knots = float(input("Enter true airspeed (in knots): "))
    speed_mps = speed_knots * 0.514444
    altitude_ft = float(input("Enter altitude (in feet): "))
    rho = get_air_density(altitude_ft)

    # Drag calculation
    area = diameter * total_length_m
    drag = 0.5 * rho * speed_mps**2 * cd * area

    # Output
    print("\n--- Drag Estimation Report ---")
    print(f"Speed: {speed_knots} knots ({speed_mps:.2f} m/s)")
    print(f"Boom Length: {extension_length_ft:.1f} ft ({total_length_m:.2f} m)")
    print(f"Surface Area: {area:.2f} m²")
    print(f"Air Density at {altitude_ft:.0f} ft: {rho:.3f} kg/m³")
    print(f"Estimated Drag Force: {drag:.2f} N\n")

    # Repeat?
    again = input("Would you like to run another calculation? (Y/N): ").strip().lower()
    if again != 'y':
        print("Exiting Boom Drag Estimator. Goodbye!")
        break
