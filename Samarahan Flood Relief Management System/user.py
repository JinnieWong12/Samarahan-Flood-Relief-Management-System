# Classes of users and methods for validating their informations are stored here 
# Login and Registers are stored here
# Chai Ming Yang

import supply as s
import flood_management as fm
import re
from datetime import datetime
import os

def validate_email(email):
    email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(email_regex, email) is not None

def validate_password(password):
    if len(password) < 8:
        return "Password must be at least 8 characters long."
    if not re.search(r"[A-Z]", password):
        return "Password must contain at least one uppercase letter."
    if not re.search(r"[a-z]", password):
        return "Password must contain at least one lowercase letter."
    if not re.search(r"[0-9]", password):
        return "Password must contain at least one digit."
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return "Password must contain at least one special character."
    if re.search(r"(.)\1{2,}", password):
        return "Password cannot contain three consecutive identical characters."
    return None

def validate_name(name):
    if not name.strip():
        return "Name cannot be empty."
    if not re.match(r"^[A-Za-z\s'-]+$", name):
        return "Name can only contain letters, spaces, apostrophes, and hyphens."
    if len(name) > 100:
        return "Name cannot exceed 100 characters."
    return None

def validate_ic(ic):
    if '-' in ic:
        return "IC number should not contain dashes."
    if len(ic) != 12 or not ic.isdigit():
        return "IC number must be 12 digits long and contain only numbers."
    try:
        datetime.strptime(ic[:6], "%y%m%d")
    except ValueError:
        return "Invalid date in IC number."
    return None



class User:
    def __init__(self, role: str, email: str, password: str):
        self._role = role
        self._email = email
        self._password = password
    
    def getRole(self) -> str:
        return self._role
    
    def getEmail(self) -> str:
        return self._email

    def login(self, email: str) -> bool:
        if email != self.getEmail():
            quit("login error")
        for attempt in range(3,1,-1):  # Fixed to 3 attempts
            password = input("Password: ")
            
            if password == self._password:
                return True  # Login successful

            print(f"Incorrect Password, {attempt-1} attempts left")
            choice = input("Enter any key to continue trying [ Cancel Login (0) ]: ")
            if choice == '0':
                print("Login Cancelled")
                return False    

        print("Maximum attempts reached. Please try again later.")
        return False  # If max attempts reached

class Volunteer(User):
    next_volunteer_id = 1  # Class attribute for the next volunteer ID

    def __init__(self, email: str, password: str, name: str, ic: str, skill: str):
        super().__init__('Volunteer', email, password)
        self.__name = name
        self.__ic = ic
        self.__skill = skill
        self.__id = f"V{Volunteer.next_volunteer_id}"  # Unique ID for volunteer
        self.__assignedLocation = None
        Volunteer.next_volunteer_id += 1

    def getName(self) -> str:
        return self.__name
    def getIc(self) -> str:
        return self.__ic
    def getSkill(self) -> str:
        return self.__skill
    def getId(self) -> str:
        return self.__id
    def getAssignedLocation(self):
        return self.__assignedLocation

    def setSkill(self, skill: str):
        self.__skill = skill
    def setAssignedLocation(self, location):
        self.__assignedLocation = location

    @classmethod
    def register(cls):
        while True:
            print("==== Volunteer Registration ====")
            email = input("Email   : ")
            if not validate_email(email):
                print("Invalid Email format.")
                continue
            break

        while True:
            password = input("Password (8 characters long, 1 upper & 1 lower case letter) : ")
            error = validate_password(password)
            if error:
                print(error)
                continue
            break

        while True:
            name = input("Name    : ")
            error = validate_name(name)
            if error:
                print(error)
                continue
            break

        while True:
            ic = input("IC      : ")
            error = validate_ic(ic)
            if error:
                print(error)
                continue
            break
        ic = f"{ic[:5]}-{ic[5:7]}-{ic[7:]}"      # add dashes

        print()
        while True:
            print("Select Skills:\n1. Logistics\n2. First-Aid")
            choice = input('--> ')
            if choice == '1':
                skill = 'Logistics'
            elif choice == '2':
                skill = "First-Aid"
            else:
                print("Error, Please Choose (1-2)")
                continue
            break
        
        volunteer = cls(email, password, name, ic, skill)
        print(f"\nRegistration complete for Volunteer: {name}.")
        return volunteer

class Donor(User):
    next_donor_id = 1  # Class attribute for the next volunteer ID
    
    def __init__(self, email: str, password: str, name: str, ic: str):
        super().__init__('Donor', email, password)
        self.__name = name
        self.__ic = ic
        self.__donations = []        # filled with registered supply
        self.__id = f"D{Donor.next_donor_id}"
        Donor.next_donor_id += 1

    def getName(self) -> str:
        return self.__name
    
    def getIc(self) -> str:
        return self.__ic
    
    def getDonations(self) -> list:
        return self.__donations

    def getId(self) -> str:
        return self.__id

    def append_donations(self, supply: s.Supply):
        self.__donations.append(supply)

    def pop_donations(self, supply: s.Supply):
        self.__donations.pop(supply)

    def track_supplies(self) -> s.Supply:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("=========================================")
        print("              Track Supplies             ")
        print("=========================================")
        
        supplies = self.__donations  # Load flood areas from file
        
        if not supplies:
            print("No supplies areas registered.")
        else:
            # Display in tabular format with better alignment
            print(f"{'No.':<5}{'Supply Id':<13}{'Area Id':<12}{'Supply Type':<17}{'Quantity (kg)':<18}{'Transport Cost (RM)':<30}")
            print("=" * 100)

            for i, supply in enumerate(supplies, start=1):
                # Ensure the resources_needed field fits within the table, truncate if necessary
                print(f"{i:<5}{supply.get_supply_id():<13}{supply.get_floodAreaId():<12}{supply.get_supply_type():<17}{supply.get_quantity():<18}"f"{supply.get_totalTransportationCost():<30}")
            print("=" * 100)
            while True:
                choice = input("Enter the number of the area to view details or '0' to return: ")
                if choice == '0':
                    return None
                try:
                    index = int(choice) - 1
                    if 0 <= index < len(supplies):
                        os.system('cls')
                        return supplies[index]
                    else:
                        print("Invalid choice. Please select a valid number.")
                except ValueError:
                    print("Invalid input. Please enter a number.")

    @classmethod
    def register(cls):
        while True:
            print("==== Donor Registration ====")
            email = input("Email   : ")
            if not validate_email(email):
                print("Invalid Email format.")
                continue
            break

        while True:
            password = input("Password (8 characters long, 1 upper & 1 lower case letter) : ")
            error = validate_password(password)
            if error:
                print(error)
                continue
            break

        while True:
            name = input("Name    : ")
            error = validate_name(name)
            if error:
                print(error)
                continue
            break

        while True:
            ic = input("IC      : ")
            error = validate_ic(ic)
            if error:
                print(error)
                continue
            break
        ic = f"{ic[:5]}-{ic[5:7]}-{ic[7:]}"     # add dashes

        donor = cls(email, password, name, ic)
        print(f"\nRegistration complete for Donor: {name}.")
        return donor

class LocalAuthority(User):
    next_id = 1
    def __init__(self: str, email: str, password: str):    
        super().__init__('Local Authority', email, password)
        self.__id = f"LA{LocalAuthority.next_id}"
        LocalAuthority.next_id += 1

    def getId(self):
        return self.__id

class Administrator(User):
    def __init__(self: str, email: str, password: str):    
        super().__init__('Administrator', email, password)
        



def findAccount(email, all_users):
    """Find a user account by email."""
    for user in all_users:
        if user.getEmail() == email:
            return user
    return None

def select_usertype():
    """Prompt the user to select a user type."""
    while True:
        os.system('cls')
        print("=======================================================================\n")
        print("Welcome to Samarahan Division Flood Relief Resource Management System\n")
        print("=======================================================================\n\n")
        print("Select A User Type:\n"
              "1. Volunteer\n"
              "2. Donor\n"
              "3. Local Authority\n"
              "4. Administrator\n"
              "0. Quit")
        choice = input("--> ")
        if choice == '1':
            return 'Volunteer'
        elif choice == '2':
            return 'Donor'
        elif choice == '3':
            return 'Local Authority'
        elif choice == '4':
            return 'Administrator'
        elif choice == '0':
            return None
        print("Invalid input. Please select 1-4, or 0 to quit.")
        os.system('pause')

def login(userType, all_users):
    """Handle login logic for users."""
    os.system('cls')
    print(f"==== {userType} Login ====")
    while True:
        email = input("Email   : ")
        if validate_email(email):   # check if email format is correct
            break
        print("Invalid Email Format")
    
    match_user = findAccount(email, all_users) # check if email is registered
    if not match_user:
        print("Email not Registered")
        os.system('cls')
        return None
        
    success = match_user.login(email)
    if success:
        print("Login successful!")
        os.system('pause')
        return match_user
    return None


if __name__ == '__main__':
    all_users = [
        Volunteer('98431@siswa.unimas.my', 'Unimas!030923131023', 'Chai Ming Yang', '030323-13-1023', 'Logistics'),
        Donor('ali.hassan@community.org', 'NewPass!1234', 'Ali Hassan', '990106-14-1357'),
        LocalAuthority('admin6@communityservice.gov.my', 'CommServ@2023Pass!'),
        Administrator('Admin123@gmail.com', 'Admin@123'),
    ]  # This will hold all registered users

    while True:
        user_type = select_usertype()
        if user_type is None:
            print("Exiting the application. Goodbye!")
            break

        if user_type == 'Volunteer':
            action = input("Do you want to (1) Register or (2) Login? --> ")
            if action == '1':
                volunteer = Volunteer.register()
                all_users.append(volunteer)
            elif action == '2':
                user = login(user_type, all_users)
                if user:
                    print(f"Welcome, {user.getName()}! You are logged in as a {user.getRole()}.")
            else:
                print("Invalid option. Please choose 1 or 2.")

        elif user_type == 'Donor':
            action = input("Do you want to (1) Register or (2) Login? --> ")
            if action == '1':
                donor = Donor.register()
                all_users.append(donor)
            elif action == '2':
                user = login(user_type, all_users)
                if user:
                    print(f"Welcome, {user.getName()}! You are logged in as a {user.getRole()}.")
            else:
                print("Invalid option. Please choose 1 or 2.")

        elif user_type == 'Local Authority':
            action = input("Do you want to (1) Register or (2) Login? --> ")
            if action == '1':
                email = input("Email: ")
                password = input("Password: ")
                local_authority = LocalAuthority(email, password)
                all_users.append(local_authority)
                print(f"Registration complete for Local Authority: {email}.")
            elif action == '2':
                user = login(user_type, all_users)
                if user:
                    print(f"Welcome, {user.getEmail()}! You are logged in as a {user.getRole()}.")
            else:
                print("Invalid option. Please choose 1 or 2.")

        elif user_type == 'Administrator':
            action = input("Do you want to (1) Register or (2) Login? --> ")
            if action == '1':
                email = input("Email: ")
                password = input("Password: ")
                administrator = Administrator(email, password)
                all_users.append(administrator)
                print(f"Registration complete for Administrator: {email}.")
            elif action == '2':
                user = login(user_type, all_users)
                if user:
                    print(f"Welcome, {user.getEmail()}! You are logged in as a {user.getRole()}.")
            else:
                print("Invalid option. Please choose 1 or 2.")

        os.system('pause')  # Pause before the next iteration