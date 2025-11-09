""" TO DO LIST """
"""
1) AUTO ASSIGN LOCATION to Volunteer after the area is registered.
2) Local Authorities can view total number of volunteers
"""

import user as u  # Assuming classes and validation functions are here
import flood_management as fm
import supply as s
import report as r
import resource_allocation as r_a
import os           # For pause and cls
# from flood_management import register_flood_area, manage_flood_areas

# Initialize global variables
Volunteers = []
Donors = []
LocalAuthorities = []
Administrators = []
floodAreas = []
reports = []

def initializeData():
    """Initialize global user lists."""
    global Volunteers, Donors, LocalAuthorities, Administrators, floodAreas
    Volunteers = [
    #   Volunteer(email, password, name, ic, skill)
        u.Volunteer('98431@siswa.unimas.my', 'Unimas!030923131023', 'Chai Ming Yang', '030323-13-1023', 'Logistics'),
        u.Volunteer('12345@siswa.unimas.my', 'Password123!', 'Ahmad bin Ali', '990102-14-5678', 'First-Aid'),
        u.Volunteer('67890@siswa.unimas.my', 'Unimas!123456', 'Fatimah Binti Ahmad', '990104-14-3456', 'Logistics'),
        u.Volunteer('54321@siswa.unimas.my', 'SecurePass!2023', 'John Doe', '990105-14-7890', 'First-Aid'),
        u.Volunteer('13579@siswa.unimas.my', 'MyPass!987654321', 'Jane Smith', '990103-14-9012', 'Logistics'),
    ]
    Donors = [
        u.Donor('ali.hassan@community.org','NewPass!1234', 'Ali Hassan', '990106-14-1357'),
        u.Donor('mary.john@civic.engagement.com', 'BestPass!5678', 'Mary John', '990107-14-2468'),
        u.Donor('zhang.wei@tech.com', 'SecretPass!4321', 'Zhang Wei', '990108-14-3579'),
        u.Donor('fatimah.nazir@culture.org', 'AnotherPass!6789', 'Fatimah Nazir', '990109-14-4680'),
        u.Donor('samuel.lee@sports.com', 'StrongPass!2023', 'Samuel Lee', '990110-14-5791'),
    ]
    LocalAuthorities = [
        u.LocalAuthority('admin6@communityservice.gov.my', 'CommServ@2023Pass!'),
        u.LocalAuthority('admin8@tech.gov.my', 'TechG!ant2023#'),
        u.LocalAuthority('admin9@cultural.gov.my', 'CultureSecure#2023!'),
    ]
    Administrators = [
        u.Administrator('Admin123@gmail.com', 'Admin@123'),
        u.Administrator('Admin456@gmail.com', 'Admin@456')
    ]
    floodAreas = fm.initialize_flood_area()
    for volunteer in Volunteers:
        location = fm.find_area_most_in_need(floodAreas)    
        volunteer.setAssignedLocation(location)             
        location.append_volunteer(volunteer)                # append to flood area's volunteer list

    """ Resource Allocation & Flood Area yet to be Added """
    s.initialize_supplies(Donors, floodAreas)      # initialize a dict of resource alocation stuff
    
    r.initialize_report(floodAreas[0], reports, LocalAuthorities[0])
    r.initialize_report(floodAreas[1], reports, LocalAuthorities[1])

def enterAccount(userType):
    """Handle account login or registration based on user type."""
    while True:
        os.system('cls')

        if userType in ['Local Authority', 'Administrator']:
            print("Select an option:\n"
                  "1. Login\n"
                  "0. Quit")
        else:
            print("Select an option:\n"
                  "1. Login\n"
                  "2. Register\n"
                  "0. Quit")

        choice = input("--> ")

        if choice == '1':
            all_users = Volunteers + Donors + LocalAuthorities + Administrators
            account = u.login(userType, all_users)
            if account:
                return account
        elif choice == '2' and userType not in ['Local Authority', 'Administrator']:
            os.system('cls')
            if userType == 'Volunteer':
                account = u.Volunteer.register()
            elif userType == 'Donor':
                account = u.Donor.register()
            if account:
                print("Registration successful!")
                os.system('pause')
                if userType == 'Volunteer':
                    global floodAreas
                    flood_area = fm.find_area_most_in_need(floodAreas)
                    account.setAssignedLocation(flood_area)
                    Volunteers.append(account)
                elif userType == 'Donor':
                    Donors.append(account)
                return account
        elif choice == '0':
            return None

        print("Invalid input.")
        os.system('pause')

def volunteer_menu(account):
    """Main menu for volunteers."""
    while True:
        os.system('cls')
        print(f"Welcome, {account.getRole()}-{account.getId()}!")
        print("1. View Assigned Location")
        print("2. Register Flood Affected Area")
        print("3. View Report")
        print("4. Change Skills")
        print("0. Log Out")
        choice = input("--> ")
        
        if choice == '1':
            os.system('cls')
            assigned_location = account.getAssignedLocation()
            assigned_location.view()
            print('\n')
            os.system('pause')
        elif choice == '2':
            global floodAreas
            fm.register_flood_area(floodAreas)
        elif choice == '3':
            r.view_report(reports)
        elif choice == '4':
            os.system('cls')
            print("Current Skill: ", account.getSkill(), '\n')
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
                print("Skill changed successfully!")
                os.system('pause')
                break
            account.setSkill(skill)
        elif choice == '0':
            print("Logging out...")
            os.system('pause')
            return
        else:
            print("Invalid input. Please try again.")
            os.system('pause')
def donor_menu(account):
    """Main menu for donors."""
    while True:
        os.system('cls')
        print(f"Welcome, {account.getRole()}-{account.getId()}!")
        print("1. Register Donated Supply")
        print("2. Track Donated Supply")
        print("3. Register Flood Affected Area")
        print("4. View Report")
        print("0. Log Out")
        choice = input("--> ")

        global floodAreas        
        if choice == '1':
            floodArea = fm.select_flood_areas(floodAreas)
            if not floodArea == None:
                s.register_donated_supply(account, floodArea)

        elif choice == '2':
            supply = account.track_supplies()
            if not supply == None:
                supply.view()
                floodAreaId = supply.get_floodAreaId()
                floodArea = fm.find_area_by_id(floodAreaId, floodAreas)
                if floodArea == None:
                    print("Flood Area Already Deleted.")
                else:
                    floodArea.view()
                input("Press enter to continue...")
        elif choice == '3':
            fm.register_flood_area(floodAreas)
        elif choice == '4':
            r.view_report(reports)
        elif choice == '0':
            print("Logging out...")
            os.system('pause')
            return
        else:
            print("Invalid input. Please try again.")
            os.system('pause')
def local_authority_menu(account):
    """Main menu for local authorities."""
    while True:
        os.system('cls')
        print(f"Welcome, {account.getRole()}-{account.getId()}!")
        print("1. Register Flood Area")
        print("2. Manage Flood Areas")
        print("3. Generate Report")
        print("4. View Report")
        print("5. Delete Report")
        print("0. Log Out")
        choice = input("--> ")
        
        global floodAreas        
        if choice == '1':
            fm.register_flood_area(floodAreas)
        elif choice == '2':
            fm.manage_flood_areas(floodAreas)
        elif choice == '3':
            r.generate_report(floodAreas, reports, account)
        elif choice == '4':
            r.view_report(reports)
        elif choice == '5':
            r.delete_report(reports, account)
        elif choice == '0':
            print("Logging out...")
            os.system('pause')
            return
        else:
            print("Invalid input. Please try again.")
            os.system('pause')
def administrator_menu(account):
    """Main menu for administrators."""
    while True:
        os.system('cls')
        print(f"Welcome, {account.getRole()}!")
        print("1. Manage Resource Allocation")
        print("0. Log Out")
        choice = input("--> ")
        
        if choice == '1':
            r_a.manage_resource_allocation(floodAreas)
        elif choice == '0':
            print("Logging out...")
            os.system('pause')
            return
        else:
            print("Invalid input. Please try again.")
            os.system('pause')

"""                      """
"""     Main Program     """
"""                      """
if __name__ == '__main__':
    initializeData()

    while True:
        userType = u.select_usertype()
        if not userType:  # User chose to quit
            break

        account = enterAccount(userType)
        if account:
            if userType == 'Volunteer':
                volunteer_menu(account)
            elif userType == 'Donor':
                donor_menu(account)
            elif userType == 'Local Authority':
                local_authority_menu(account)
            elif userType == 'Administrator':
                administrator_menu(account)
