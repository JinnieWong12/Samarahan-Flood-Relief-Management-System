# Class FloodArea to store flood area related information
# contains functions to iterate through list of floodArea to Find, Register, Approve, Delete, Edit the Flood Areas
# Reece

import os
import user as u 
import supply as s 
import resource_allocation as r_a

# Predefined areas
AREAS = ['Samarahan', 'Asajaya', 'Serian', 'Simunjan']
RESOURCES = ['Food', 'Water', 'Medical kits']

class FloodArea:
    next_area_id = 1
    def __init__(self, name: str, severity: str, n_res: int, res_req: str, appvd: bool=False):
        self.__area_name = name
        self.__severity = severity
        self.__num_residents = n_res
        self.__resources_needed = res_req
        self.__approved = appvd  # Approval status
        id_string = f"F{FloodArea.next_area_id}"
        self.__resourceAllocation = r_a.ResourceAllocation(id_string)
        self.__id = id_string
        FloodArea.next_area_id += 1

    # Getters
    def get_area_name(self) -> str:
        return self.__area_name

    def get_severity(self) -> str:
        return self.__severity

    def get_num_residents(self) -> int:
        return self.__num_residents

    def get_resources_needed(self) -> str:
        return self.__resources_needed

    def get_approved(self) -> bool:
        return self.__approved

    def get_id(self) -> str:
        return self.__id

    def get_resourceAllocation(self) -> r_a.ResourceAllocation:
        return self.__resourceAllocation

    # Setters
    def set_severity(self, severity: str):
        self.__severity = severity

    def set_num_residents(self, num_residents: int):
        self.__num_residents = num_residents

    def set_resources_needed(self, resources_needed: str):
        self.__resources_needed = resources_needed

    def set_approved(self, approved: bool):
        self.__approved = approved

    def __str__(self) -> str:
        approval_status = "approved" if self.__approved else "not approved"
        return f"{self.__area_name},{self.__severity},{self.__num_residents},{self.__resources_needed},{approval_status}"

    def append_supplies(self, supply: s.Supply):
        """Add supplies to the flood area's resource allocation."""
        self.__resourceAllocation.append_supplyList(supply)

    def pop_supplies(self, supply: s.Supply):
        """Remove supplies from the flood area's resource allocation."""
        self.__resourceAllocation.pop_supplyList(supply)

    def append_volunteer(self, volunteer):
        """Add a volunteer to the flood area's resource allocation."""
        self.__resourceAllocation.append_volunteerList(volunteer)

    def pop_volunteer(self, volunteer):
        """Remove a volunteer from the flood area's resource allocation."""
        self.__resourceAllocation.pop_volunteerList(volunteer)

    def view(self):
        print("=====================================")
        print("         Flood Area Details          ")
        print("=====================================")
        print(f"Area ID             : {self.__id}")
        print(f"Name                : {self.__area_name}")
        print(f"Severity            : {self.__severity}")
        print(f"Number of Residents : {self.__num_residents}")
        print(f"Resources Needed    : {self.__resources_needed}")
        self.__resourceAllocation.view()


def initialize_flood_area():
    """Load preset flood-affected areas."""
    # Hardcoded sample data
    flood_areas = [
        FloodArea('Samarahan', 'high', '500', 'food, water, medical kits', appvd=True),
        FloodArea('Asajaya', 'medium', '300', 'food, water', appvd=False),
        FloodArea('Serian', 'low', '150', 'water, medical kits', appvd=False),
    ]
    return flood_areas
    
def get_volunteers_assigned_to_area(area_name, flood_areas):
    for area in flood_areas:
        if area.get_area_name() == area_name:
            return area.get_resourceAllocation().get_volunteerList()

def reassign_volunteers_to_area(assigned_volunteers, new_area_name, flood_areas):
    """Reassign volunteers to a new flood area."""
    # Find the new area object
    new_area = None
    for area in flood_areas:
        if area.name == new_area_name:
            new_area = area
            break

    if not new_area:
        print(f"Error: Could not find the area '{new_area_name}'.")
        return

    # Reassign each volunteer to the new area
    for volunteer in assigned_volunteers:
        # Check if the volunteer is already assigned to the new area
        if volunteer not in new_area.get_volunteers():
            new_area.add_volunteer(volunteer)  # Add volunteer to new area
            print(f"Volunteer {volunteer} has been reassigned to {new_area_name}.")
        else:
            print(f"Volunteer {volunteer} is already assigned to {new_area_name}.")

    # Remove volunteers from the old area after reassignment
    for volunteer in assigned_volunteers:
        volunteer_area = find_area_of_volunteer(volunteer, flood_areas)
        if volunteer_area:
            volunteer_area.get_volunteers().remove(volunteer)
            print(f"Volunteer {volunteer} has been removed from their previous area.")
    
def find_area_of_volunteer(volunteer, flood_areas):
    """Find the flood area where the volunteer is currently assigned."""
    for area in flood_areas:
        if volunteer in area.get_volunteers():
            return area
    return None


def input_with_retry(prompt, validation_func, error_msg):
    """General input function with retry on invalid input."""
    while True:
        try:
            user_input = input(prompt)
            validation_func(user_input)  # Validate the input using the validation function
            return user_input
        except ValueError:
            print(error_msg)

# Use a list to store flood areas in memory


def register_flood_area(flood_areas):
    """Register a new flood-affected area."""
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Register Flood Affected Area")
    print("Select the area:")
    for i, area in enumerate(AREAS, start=1):
        print(f"{i}. {area}")
    choice = input("Enter the number of the area: ")
    try:
        area_index = int(choice) - 1
        if 0 <= area_index < len(AREAS):
            area_name = AREAS[area_index]
        else:
            print("Invalid choice. Registration failed.")
            input("Press Enter to return to the menu...")
            return
    except ValueError:
        print("Invalid input. Registration failed.")
        input("Press Enter to return to the menu...")
        return

    print("Select the severity of the flood:")
    print("1. Low")
    print("2. Medium")
    print("3. High")
    while True:
        severity_choice = input("Enter the number corresponding to the severity: ")
        if severity_choice == '1':
            severity = 'low'
            break
        elif severity_choice == '2':
            severity = 'medium'
            break
        elif severity_choice == '3':
            severity = 'high'
            break
        else:
            print("Invalid choice. Please select a valid severity option.")
    num_residents = input_with_retry("Enter the number of residents affected: ", lambda x: int(x) > 0, "Please enter a valid number of residents.")

    # Resource selection
    resources_needed = []
    print("Enter the numbers corresponding to the resources you want to select.")
    print("Available options:")
    for i, resource in enumerate(RESOURCES, start=1):
        print(f"  {i}. {resource}")
    print("For example:")
    print("- If you want to select 'Food' and 'Water', enter: 1,2")
    print("- If you want to select all resources, enter: 1,2,3")
    print("- Make sure to separate each number with a comma.")
    resource_choices = input("Your choices: ")
    try:
        resource_indexes = [int(choice.strip()) - 1 for choice in resource_choices.split(',')]
        for index in resource_indexes:
            if 0 <= index < len(RESOURCES):
                resources_needed.append(RESOURCES[index])
    except ValueError:
        print("Invalid input. No resources selected.")

    flood_area = FloodArea(area_name, severity, num_residents, ', '.join(resources_needed))

    # Add the newly created flood area to the in-memory list
    flood_areas.append(flood_area)

    print("Flood affected area registered successfully!")
    input("Press Enter to return to the menu...")

def select_flood_areas(flood_areas):
    """View all flood-affected areas in a formatted table."""
    os.system('cls' if os.name == 'nt' else 'clear')
    print("=========================================")
    print("           Flood Affected Areas          ")
    print("=========================================")
    
    
    if not flood_areas:
        print("No flood-affected areas registered.")
    else:
        # Display in tabular format with better alignment
        print(f"{'No.':<5}{'Area Id':<12}{'Area Name':<20}{'Severity':<10}{'Residents':<12}{'Resources Needed':<30}{'Status':<15}")
        print("=" * 100)
        for i, area in enumerate(flood_areas, start=1):
            # Ensure the resources_needed field fits within the table, truncate if necessary
            resources_needed = area.get_resources_needed().strip()
            if len(resources_needed) > 30:  # Arbitrary truncation for readability
                resources_needed = resources_needed[:30] + '...'
            print(f"{i:<5}{area.get_id():<12}{area.get_area_name():<20}{area.get_severity():<10}{area.get_num_residents():<12}"
                  f"{resources_needed:<30}{'Approved' if area.get_approved() else 'Not Approved':<15}")
        print("=" * 100)
        while True:
            choice = input("Enter the number of the area to select or '0' to return: ")
            if choice == '0':
                return None
            try:
                index = int(choice) - 1
                if 0 <= index < len(flood_areas):
                    return flood_areas[index]
                else:
                    print("Invalid choice. Please select a valid number.")
            except ValueError:
                print("Invalid input. Please enter a number.")
    

def manage_flood_areas(flood_areas):
    """View all flood-affected areas in a formatted table."""
    os.system('cls' if os.name == 'nt' else 'clear')
    print("=========================================")
    print("           Flood Affected Areas          ")
    print("=========================================")
    
    
    if not flood_areas:
        print("No flood-affected areas registered.")
    else:
        # Display in tabular format with better alignment
        print(f"{'No.':<5}{'Area':<20}{'Severity':<10}{'Residents':<12}{'Resources Needed':<30}{'Approval Status':<15}")
        print("=" * 100)
        for i, area in enumerate(flood_areas, start=1):
            # Ensure the resources_needed field fits within the table, truncate if necessary
            resources_needed = area.get_resources_needed().strip()
            if len(resources_needed) > 30:  # Arbitrary truncation for readability
                resources_needed = resources_needed[:30] + '...'
            print(f"{i:<5}{area.get_area_name():<20}{area.get_severity():<10}{area.get_num_residents():<12}"
                  f"{resources_needed:<30}{'Approved' if area.get_approved() else 'Not Approved':<15}")
        print("=" * 100)
    
        while True:
            choice = input("Enter the number of the area to manage or '0' to return: ")
            if choice == '0':
                break  # Exit the menu
            try:
                index = int(choice) - 1
                if 0 <= index < len(flood_areas):
                    manage_area(flood_areas, index)
                    break  # Exit the loop after managing the area
                else:
                    print("Invalid choice. Please select a valid number.")
            except ValueError:
                print("Invalid input. Please enter a number.")
    input("Press Enter to return to the menu...")

def manage_area(flood_areas, index):
    """Manage a specific flood-affected area with detailed options and confirmation prompts."""
    flood_area = flood_areas[index]
    
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("=========================================")
        print(f"        Managing Area: {flood_area.get_area_name()}")
        print("=========================================")
        print(f"Severity: {flood_area.get_severity()}")
        print(f"Residents Affected: {flood_area.get_num_residents()}")
        print(f"Resources Needed: {flood_area.get_resources_needed()}")
        print(f"Approval Status: {'Approved' if flood_area.get_approved() else 'Not Approved'}")
        print("-----------------------------------------")
        
        # Menu options
        print("Options:")
        print("1. Approve")
        print("2. Disapprove")
        print("3. Edit Details")
        print("4. Delete This Area")
        print("0. Return to Previous Menu")
        choice = input("\nEnter your choice: ")

        if choice == '1':
            # Approve the area
            flood_area.set_approved(True)
            # No need to write to a file, just update the list in memory
            print("\nApproval Status: Flood-affected area approved successfully!")
            break

        elif choice == '2':
            # Disapprove the area
            flood_area.set_approved(False)
            # No need to write to a file, just update the list in memory
            print("\nApproval Status: Flood-affected area disapproved successfully!")
            break

        elif choice == '3':
            print("\nEditing Details:")

            severity = input_with_retry("Enter the new severity (low, medium, high): ", lambda x: x in ['low', 'medium', 'high'], "Invalid severity.")
            flood_area.set_severity(severity)

            num_residents = input_with_retry("Enter the new number of affected residents: ", lambda x: int(x) > 0, "Invalid number of residents.")
            flood_area.set_num_residents(num_residents)

            resources_needed = input("Enter the new resources needed: ")
            flood_area.set_resources_needed(resources_needed)

            # No need to write to a file, just update the list in memory
            print("\nDetails updated successfully!")
            break

        elif choice == '4':
            confirm = input("Are you sure you want to delete this area? (yes/no): ").lower()
            if confirm == 'yes':
                # Step 1: Reassign volunteers before deletion
                assigned_volunteers = get_volunteers_assigned_to_area(flood_area.get_area_name(), flood_areas)
                
                if assigned_volunteers:
                    print("This area has volunteers assigned to it.")
                    print("Reassigning volunteers...")
                    # Get the most in need area to reassign volunteers
                    area_most_in_need = find_area_most_in_need(flood_areas)
                    if area_most_in_need:
                        reassign_volunteers_to_area(assigned_volunteers, area_most_in_need.get_area_name())
                        print(f"Volunteers reassigned to {area_most_in_need.get_area_name()}.")
                    else:
                        print("No other areas to reassign volunteers to. Volunteers remain unassigned.")
                
                # Step 2: Delete the flood area from the list
                del flood_areas[index]
                print("\nArea deleted successfully!")
                break

        elif choice == '0':
            break  # Exit the manage area menu
        else:
            print("Invalid choice. Please try again.")         

def view_flood_areas(flood_areas):
    """View all flood-affected areas in a formatted table."""
    os.system('cls' if os.name == 'nt' else 'clear')
    print("=========================================")
    print("           Flood Affected Areas          ")
    print("=========================================")
    
    
    if not flood_areas:
        print("No flood-affected areas registered.")
    else:
        # Display in tabular format with better alignment
        print(f"{'No.':<5}{'Area':<20}{'Severity':<10}{'Residents':<12}{'Resources Needed':<30}{'Approval Status':<15}")
        print("=" * 100)
        for i, area in enumerate(flood_areas, start=1):
            # Ensure the resources_needed field fits within the table, truncate if necessary
            resources_needed = area.get_resources_needed().strip()
            if len(resources_needed) > 30:  # Arbitrary truncation for readability
                resources_needed = resources_needed[:30] + '...'
            print(f"{i:<5}{area.get_area_name():<20}{area.get_severity():<10}{area.get_num_residents():<12}"
                  f"{resources_needed:<30}{'Approved' if area.get_approved() else 'Not Approved':<15}")
        print("=" * 100)
    
    input("Press Enter to return to the menu...")

def find_area_most_in_need(flood_areas):
    """Find the flood area with the highest need for volunteers, considering existing volunteers."""
    max_need_score = 0
    area_most_in_need = None
    
    for area in flood_areas:
        # Assign a need score based on severity and number of residents
        severity_score = {'low': 1, 'medium': 2, 'high': 3}
        severity = area.get_severity()
        num_residents = int(area.get_num_residents())
        approval_status = area.get_approved()
        num_volunteers = area.get_resourceAllocation().get_total_volunteers()  # Get the number of volunteers
        
        # Calculate a need score.
        # Higher score means more need; approved areas are less in need of immediate volunteer help.
        need_score = (severity_score[severity] * num_residents) - num_volunteers if not approval_status else 0
        
        # Track the area with the highest need score
        if need_score > max_need_score:
            max_need_score = need_score
            area_most_in_need = area
    
    return area_most_in_need

def find_area_by_id(floodAreaId, FloodAreas):
    for area in FloodAreas:
        if area.get_id() == floodAreaId:
            return area
    return None

def main(floodAreas):
    """Main menu to interact with the system."""
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("=====================================")
        print("       Flood Relief Management       ")
        print("=====================================")
        print("1. View Flood Affected Areas")
        print("2. Register New Flood Area")
        print("3. Manage Flood Areas")
        print("0. Exit")
        choice = input("\nEnter your choice: ")

        if choice == '1':
            view_flood_areas(floodAreas)
        elif choice == '2':
            register_flood_area(floodAreas)
        elif choice == '3':
            manage_flood_areas(floodAreas)
        elif choice == '0':
            break
        else:
            print("\nInvalid choice. Please try again.")
            input("Press Enter to continue...")

if __name__ == '__main__':
    floodAreas = initialize_flood_area()
    main(floodAreas)


