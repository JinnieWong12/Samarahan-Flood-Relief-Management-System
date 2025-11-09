# Resource allocation to store and update the amount of resources allocated to each flood area
# contains functions for the administrator to adjust the resource allocations of each flood area
# Alina
import user as u
import supply as s
import os

class ResourceAllocation:
    def __init__(self, floodAreaId):
        self.floodAreaId = floodAreaId
        self.__supplyList = list()
        self.__volunteerList = list()
        self.__total_water = 0.0
        self.__total_food = 0.0
        self.__total_medicalSupplies = 0.0
        self.__total_volunteers = 0

    def get_supplyList(self) -> list:
        return self.__supplyList
    
    def get_volunteerList(self) -> list:
        return self.__volunteerList
    
    def get_total_water(self) -> float:
        return self.__total_water
    
    def get_total_food(self) -> float:
        return self.__total_food
    
    def get_total_medicalSupplies(self) -> float:
        return self.__total_medicalSupplies
    
    def get_total_volunteers(self) -> int:
        return self.__total_volunteers 

    def append_supplyList(self, supply: s.Supply):
        self.__supplyList.append(supply)
        supplyType = supply.get_supply_type()
        qty = supply.get_quantity()
        if supplyType == 'Water':
            self.__total_water += qty
        if supplyType == 'Food':
            self.__total_food += qty
        if supplyType == 'Medical supplies':
            self.__total_medicalSupplies += qty

    def pop_supplyList(self, supply: s.Supply):
        self.__supplyList.remove(supply)
        supplyType = supply.get_supply_type()
        qty = supply.get_quantity()
        if supplyType == 'Water':
            self.__total_water -= qty
        if supplyType == 'Food':
            self.__total_food -= qty
        if supplyType == 'Medical supplies':
            self.__total_medicalSupplies -= qty

    def append_volunteerList(self, volunteer):
        self.__volunteerList.append(volunteer)
        self.__total_volunteers += 1

    def pop_volunteerList(self, volunteer):
        self.__volunteerList.remove(volunteer)
        self.__total_volunteers -= 1
    
    def view(self):
        print("==== Resource Allcated ====")
        print(f"  --> Food            : {self.__total_food}")
        print(f"  --> Water           : {self.__total_water}")
        print(f"  --> Medical Supplies: {self.__total_medicalSupplies}")
        print(f"  Volunteers Assigned : {self.__total_volunteers}")


def manage_resource_allocation(flood_areas):
    """Manage resource allocation between flood areas."""
    os.system('cls' if os.name == 'nt' else 'clear')
    print("=========================================")
    print("           Manage Resource Allocation     ")
    print("=========================================")

    # Display all flood areas and their resource allocations
    if not flood_areas:
        print("No flood-affected areas registered.")
        return

    print(f"{'No.':<5}{'Area':<15}{'Severity':<11}{'Residents':<13}{'Food':<10}{'Water':<10}{'Medical':<10}{'Volunteers':<10}")
    print("=" * 100)
    for i, area in enumerate(flood_areas, start=1):
        resource_allocation = area.get_resourceAllocation()
        print(f"{i:<5}{area.get_area_name():<15}{area.get_severity():<11}"
              f"{area.get_num_residents():<13}{resource_allocation.get_total_food():<10}"
              f"{resource_allocation.get_total_water():<10}"
              f"{resource_allocation.get_total_medicalSupplies():<10}{resource_allocation.get_total_volunteers():<10}")
    print("=" * 100)

    # Select source area to move resources from
    source_choice = input("Select the number of the area to move resources from (or '0' to cancel): ")
    if source_choice == '0':
        return

    try:
        source_index = int(source_choice) - 1
        if not (0 <= source_index < len(flood_areas)):
            print("Invalid choice. Returning to menu.")
            return
    except ValueError:
        print("Invalid input. Returning to menu.")
        return

    source_area = flood_areas[source_index]
    source_allocation = source_area.get_resourceAllocation()

    # Select target area to move resources to
    target_choice = input("Select the number of the area to move resources to: ")
    try:
        target_index = int(target_choice) - 1
        if not (0 <= target_index < len(flood_areas)) or target_index == source_index:
            print("Invalid choice. Returning to menu.")
            return
    except ValueError:
        print("Invalid input. Returning to menu.")
        return

    target_area = flood_areas[target_index]
    target_allocation = target_area.get_resourceAllocation()

    # Move volunteers
    volunteer_choice = input("Enter the name of the volunteer to move (or '0' to skip): ")
    if volunteer_choice != '0':
        # Check if the volunteer exists in the source area
        if volunteer_choice in source_allocation.get_volunteerList():
            # Move the volunteer
            source_allocation.pop_volunteerList(volunteer_choice)
            target_allocation.append_volunteerList(volunteer_choice)
            print(f"Volunteer {volunteer_choice} moved from {source_area.get_area_name()} to {target_area.get_area_name()}.")
        else:
            print("Volunteer not found in the source area.")

    # Move supplies
    supply_choice = input("Enter the type of supply to move (Food, Water, Medical supplies) or '0' to skip: ")
    if supply_choice != '0':
        # Check if the supply exists in the source area
        supply_to_move = None
        for supply in source_allocation.get_supplyList():
            if supply.get_supply_type() == supply_choice:
                supply_to_move = supply
                break

        if supply_to_move:
            # Move the supply
            source_allocation.pop_supplyList(supply_to_move)
            target_allocation.append_supplyList(supply_to_move)
            print(f"Supply {supply_choice} moved from {source_area.get_area_name()} to {target_area.get_area_name()}.")
        else:
            print("Supply not found in the source area.")

    input("Press Enter to return to the menu...")


if __name__ == '__main__':
    import flood_management as fm
    flood_areas = fm.initialize_flood_area()
    manage_resource_allocation(flood_areas)