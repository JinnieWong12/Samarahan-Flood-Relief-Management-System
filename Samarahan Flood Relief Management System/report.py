# Class report to store the information for the report generated
# Contains fundctions of the report
# Jing Yi
import flood_management as fm
import os

class Report:
    next_report_id = 1

    def __init__(self, flood_area: fm.FloodArea, localAuthId: str):
        self.__id = f"REPORT{Report.next_report_id}"
        Report.next_report_id += 1
        self.__flood_area = flood_area
        self.__generated_by = localAuthId

    def get_id(self) -> str:
        return self.__id

    def get_area_id(self) -> str:
        return self.__flood_area.get_id()  # Use the getter method

    def delete(self, localAuthId: str) -> bool:
        return self.__generated_by == localAuthId

    def view(self):
        print("\n=== Report ===")
        print(f"Report ID  : {self.__id}")
        print(f"Created By : {self.__generated_by}")
        self.__flood_area.view()
        print()

def initialize_report(flood_area, reports, account):
    report = Report(flood_area, account.getId())
    reports.append(report)

def generate_report(flood_areas, reports, account):
    if not flood_areas:
        print("\nNo flood areas available to generate a report.")
        input("Press enter to continue...")
        return
    os.system('cls')
    print("\n=== Generate Report ===")
    area_id = input("Enter Area ID to generate report: ")
    flood_area = next((area for area in flood_areas if area.get_id() == area_id), None)  # Use get_id()

    if not flood_area:
        print("\nFlood area not found.")
        input("Press enter to continue...")
        return

    for report in reports:
        if report.get_area_id() == area_id:
            print("\nReport already generated for this Area ID.")
            input("Press enter to continue...")
            return

    report = Report(flood_area, account.getId())
    reports.append(report)

    os.system('cls' if os.name == 'nt' else 'clear')
    report.view()
    print("\nReport Generated Successfully!")
    input("Press enter to continue...")

def view_report(reports):
    os.system('cls')
    print("\n=== View Report ===")
    area_id = input("Enter Area ID to view report: ")
    found = False
    for report in reports:
        if report.get_area_id() == area_id:
            report.view()
            found = True
            break

    if not found:
        print("\nNo report generated for the given Area ID.")
    input("Press enter to continue...")
    
def delete_report(reports, account):
    os.system('cls')
    print("\n=== Delete Report ===")
    report_id = input("Enter Report ID to delete: ")
    found = False
    report_found = None 
    for report in reports:
        if report.get_id() == report_id:
            report_found = report
            found = True
            break

    if not found:
        print("\nReport of ID not found.")
        input("Press enter to continue...")
        return
    
    os.system('cls' if os.name == 'nt' else 'clear')
    report_found.view()
    confirm = input("Confirm Deletion? (yes/no):").strip().lower()
    if confirm != 'yes':
        print("Deletion Cancelled")
        input("Press enter to continue...")
        return
    
    if report_found.delete(account.getId()):
        print(f"Successfully Deleted - {report_found.get_id()}")
        reports.remove(report_found)
    else:
        print("Local Authority ID Mismatch, Unable to delete Report")
    input("Press enter to continue")

def main(flood_areas, reports):
    from user import LocalAuthority
    account = LocalAuthority('admin6@communityservice.gov.my', 'CommServ@2023Pass!')
    
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')  # Cross-platform clear
        print("\n=== Flood Relief Report System ===")
        print("1. View Flood Areas")
        print("2. Generate Report")
        print("3. View Report")
        print("4. Delete Report")
        print("0. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            fm.view_flood_areas(flood_areas)
        elif choice == "2":
            generate_report(flood_areas, reports, account)
        elif choice == "3":
            view_report(reports)
        elif choice == '4':
            delete_report(reports, account)
        elif choice == "0":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
            input("Press enter to continue...")

# Run the program
if __name__ == "__main__":
    flood_areas = fm.initialize_flood_area()
    reports = []
    main(flood_areas, reports)