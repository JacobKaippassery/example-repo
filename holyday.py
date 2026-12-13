def hotel_cost(num_nights):
    price_per_night = 120
    return num_nights * price_per_night


# Calculates hotel cost based on nights
def plane_cost(city_flight):
    if city_flight == "London":
        return 850
    elif city_flight == "Paris":
        return 950
    elif city_flight == "New York":
        return 1150
    elif city_flight == "Dubai":
        return 650
    elif city_flight == "Kochi":
        return 1250
    else:
        return 0


# Returns the flight price based on the destination
def car_rental(rental_days):
    daily_rental_cost = 30
    return rental_days * daily_rental_cost


# Calculates car rental cost based on days
def holiday_cost(num_nights, city_flight, rental_days):
    hotel = hotel_cost(num_nights)
    flight = plane_cost(city_flight)
    car = car_rental(rental_days)
    total = hotel + flight + car
    return total


# Adds all three costs together

# Get user input
print("Available destinations: London, Paris, New York, Dubai, Kochi")

city_flight = input("Which city would you like to visit? ").title()
num_nights = int(input("How many nights will you stay? "))
rental_days = int(input("How many days will you rent a car? "))

# Calculate individual costs
hotel = hotel_cost(num_nights)
flight = plane_cost(city_flight)
car = car_rental(rental_days)

# Calculate total holiday cost
total = holiday_cost(num_nights, city_flight, rental_days)

# Display holiday details
print("\n========== HOLIDAY COST SUMMARY ==========")
print(f"Destination: {city_flight}")
print(f"Number of hotel nights: {num_nights}")
print(f"Hotel cost: ${hotel:.2f}")
print(f"Flight cost: ${flight:.2f}")
print(f"Car rental days: {rental_days}")
print(f"Car rental cost: ${car:.2f}")
print("------------------------------------------")
print(f"Total holiday cost: ${total:.2f}")
print("==========================================")
