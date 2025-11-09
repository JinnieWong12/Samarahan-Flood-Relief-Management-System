# class of supply to record information of donated supplies
# Raphael
import os

class Supply:
    next_supply_id = 1

    def __init__(self, s_type: str, qty: float, dist: float, cost_per_km: float = 5.0, cost_per_kg: float = 3.0):
        self.__floodAreaId  = None
        self.__supply_type = s_type
        self.__quantity = qty  # Weight of the supply in kg
        self.__donor_id = None
        self.__id = f"S{Supply.next_supply_id}"
        Supply.next_supply_id += 1
        self.__distance = dist  # Distance for transportation in km
        self.__baseCostPerKm = cost_per_km
        self.__costPerKg = cost_per_kg
        self.__totalTransportationCost = self.calculate_transportation_cost()

    def set_floodAreaId(self, floodAreaId: str):
        self.__floodAreaId = floodAreaId

    def set_donor_id(self, donor_id: str):
        self.__donor_id = donor_id

    def set_distance(self, distance: float):
        self.__distance = distance
        self.__totalTransportationCost = self.calculate_transportation_cost()

    def calculate_transportation_cost(self) -> float:
        return (self.__baseCostPerKm * self.__distance) + (self.__costPerKg * self.__quantity)

    def display_supply_info(self):
        """Display supply and transportation details."""
        print("Supply Details:")
        print(f"ID: {self.__id}")
        print(f"Type: {self.__supply_type}")
        print(f"Quantity: {self.__quantity} kg")
        print(f"Donor ID: {self.__donor_id}")
        if self.__distance > 0:
            print("Transportation Details:")
            print(f"Distance: {self.__distance} km")
            print(f"Base Cost per km: {self.__baseCostPerKm}")
            print(f"Cost per kg: {self.__costPerKg}")
            print(f"Total Transportation Cost: {self.__totalTransportationCost:.2f}")

    def get_floodAreaId(self) -> str: 
        return self.__floodAreaId

    def get_supply_id(self) -> str:
        """Get the ID of the supply."""
        return self.__id

    def get_supply_type(self) -> str:
        """Get the type of the supply."""
        return self.__supply_type

    def get_quantity(self) -> float:
        """Get the quantity of the supply."""
        return self.__quantity

    def get_totalTransportationCost(self) -> float:
        return self.__totalTransportationCost

    def view(self):
        print("=" * 30)
        print(f"{'Supply Details':^30}")
        print("=" * 30)
        print(f"Supply ID      : {self.__id}")
        print(f"Flood Area     : {self.__floodAreaId}")
        print(f"Supply Type    : {self.__supply_type}")
        print(f"Supply Quantity: {self.__quantity}kg")
        print(f"Donor ID       : {self.__donor_id}")
        print(f"Distance Transported: {self.__distance}") 
        print(f"Cost per km    : RM {self.__baseCostPerKm} per km")
        print(f"Cost per kg    : RM {self.__costPerKg} per kg")
        print(f"Transport Cost : RM {self.__totalTransportationCost}")

def register_donated_supply(donor, floodArea):
    s_type = get_supply_type()
    s_qty = get_supply_quantity()
    """floodAreaId, base_cost_per_km, cost_per_kg"""
    distance, baseCostPerKm, costPerKg = get_transportation_details(s_qty)

    supply = Supply(s_type, s_qty, distance, baseCostPerKm, costPerKg)
    donor_id = donor.getId()
    supply.set_donor_id(donor_id)
    supply.set_floodAreaId(floodArea.get_id())
    donor.append_donations(supply)
    floodArea.append_supplies(supply)
    os.system('cls')
    supply.view()
    input("Press enter to continue....")
    return supply

def get_supply_type():
    print("Enter the supply type:")
    print("1. Water")
    print("2. Food")
    print("3. Medical Kit")
    while True:
        choice = input("Please enter the number corresponding to your choice: ")
        
        # Validate the supply type choice
        if choice == '1':
            return 'water'
        elif choice == '2':
            return 'food'
        elif choice == '3':
            return 'medical kit'
        else:
            print("Invalid supply type. Please enter 1, 2, or 3.")

def get_supply_quantity():
    while True:
        try:
            supply_quantity = int(input("Enter the supply quantity (in kg): "))
            return supply_quantity  # Return the valid quantity
        except ValueError:
            print("Invalid quantity. Please enter an integer.")

def get_numeric_input(prompt, allow_float=False, min_value=None):
    while True:
        try:
            value = float(input(prompt)) if allow_float else int(input(prompt))
            if min_value is not None and value < min_value:
                print(f"Value must be at least {min_value}. Please try again.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

# Function to get transportation details
def get_transportation_details(quantity):
    print("Please provide transportation details:")
    
    # Get distance
    distance = get_numeric_input("Enter the distance (in km): ", allow_float=True, min_value=0)
    
    # Get base cost per km
    baseCostPerKm = get_numeric_input("Enter the base cost per km: ", allow_float=True, min_value=0)
    
    # Get cost per kg
    costPerKg = get_numeric_input("Enter the cost per kg: ", allow_float=True, min_value=0)
    
    # Calculate total transportation cost
    totalTransportationCost = (baseCostPerKm * distance) + (costPerKg * quantity)
    
    print("\nTransportation details:")
    print(f"Distance                 : {distance} km")
    print(f"Base cost per km         : {baseCostPerKm}")
    print(f"Quantity                 : {quantity} kg")
    print(f"Cost per kg              : {costPerKg}")
    print(f"Total transportation cost: {totalTransportationCost}\n")
    
    return distance, baseCostPerKm, costPerKg

def initialized_donation(donor, supply, floodArea):
    donor_id = donor.getId()
    supply.set_donor_id(donor_id)
    supply.set_floodAreaId(floodArea.get_id())
    donor.append_donations(supply)
    floodArea.append_supplies(supply)

def initialize_supplies(Donors, FloodArea):
    """distance, baseCostPerKm, costPerKg"""
    initialized_donation(Donors[0], Supply("Food", 100.0, 25.0, 3.0, 0.5), FloodArea[0])
    initialized_donation(Donors[0], Supply("Water", 200.0, 13.0, 2.8, 0.3), FloodArea[1])
    initialized_donation(Donors[1], Supply("Medical supplies",50.0, 10.0, 2.0, 0.4), FloodArea[0])
    initialized_donation(Donors[1], Supply("Food", 100.0, 10.0, 2.0, 0.4), FloodArea[2])
    initialized_donation(Donors[2], Supply("Water", 200.0, 10.0, 2.0, 0.4), FloodArea[1])
    initialized_donation(Donors[3], Supply("Medical supplies",50, 10.0, 2.0, 0.4), FloodArea[2])
    initialized_donation(Donors[3], Supply("Food", 100, 10.0, 2.0, 0.4), FloodArea[1])
    initialized_donation(Donors[4], Supply("Water", 200, 10.0, 2.0, 0.4), FloodArea[0])
    initialized_donation(Donors[4], Supply("Medical supplies",50, 10.0, 2.0, 0.4), FloodArea[0])

    
if __name__ == "__main__":
    class Donor:
        def __init__(self, donor_id):
            self.__donor_id = donor_id
            self.__donations = []

        def getId(self):
            return self.__donor_id

        def append_donations(self, supply):
            self.__donations.append(supply)

    class FloodArea:
        def __init__(self, area_id):
            self.__area_id = area_id
            self.__supplies = []

        def get_id(self):
            return self.__area_id

        def append_supplies(self, supply):
            self.__supplies.append(supply)

    # Initialize donors and flood areas
    donors = [Donor(f"D{idx + 1}") for idx in range(5)]
    flood_areas = [FloodArea(f"FA{idx + 1}") for idx in range(3)]

    # Initialize supplies with predefined data
    initialize_supplies(donors, flood_areas)

    # Register a new donated supply
    while True:
        os.system('cls')
        print("\nRegister a new donated supply:")
        donor = donors[0]  # Example: selecting the first donor
        flood_area = flood_areas[0]  # Example: selecting the first flood area
        registered_supply = register_donated_supply(donor, flood_area)

        # Display the registered supply information
        print("\nRegistered Supply Information:")
        registered_supply.display_supply_info()
        exit = input("Press enter to continue (0 to exit)... ")
        if exit == '0':
            break