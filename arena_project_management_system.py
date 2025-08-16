"""
CSIT121: Object-Oriented Design and Programming
Assignment 3: Visualized Analysis for Australian Renewable Energy Agency (ARENA) 
First Name: Jamal
Last Name: Salem
Student ID: 3726617
Description: This program helps to manage ARENA projects and generate visualised analysis results.
"""

from abc import ABC, abstractmethod
import json
import matplotlib.pyplot as plt
import datetime
import re


# Regex patterns
state_pattern = re.compile(
    r"^(New South Wales|Victoria|Queensland|Western Australia|South Australia|Tasmania|Australian Capital Territory|Northern Territory)$",
    re.IGNORECASE
)
funding_pattern = re.compile(r"^\$?\d{1,3}(?:,\d{3})*(?:\.\d{2})?(?:[mk]?)$", re.IGNORECASE)
period_pattern = re.compile(r"^\d{2}/\d{2}/\d{4}\s*~\s*\d{2}/\d{2}/\d{4}$")


# An abstract base class representing a default project
class Project(ABC):
    def __init__(self, project_name, category, state, city, funding=0.0, total_cost=0.0, start_date="", end_date=""):
        """Instantiates a base project class with the requisite attributes."""
        # Initialise project attributes
        self.project_name = project_name
        self.category = category
        self.state = state
        self.city = city
        self.funding = funding
        self.total_cost = total_cost
        self.start_date = start_date
        self.end_date = end_date


    # Accessor methods
    def get_project_name(self):
        """Returns the name of the project."""
        return self.project_name
    

    def get_category(self):
        """Returns the project category."""
        return self.category
    

    def get_state(self):
        """Returns the state the project is intended for."""
        return self.state
    

    def get_city(self):
        """Returns the city the project is intended for."""
        return self.city
    

    def get_funding(self):
        """Returns the total funding allocated for the project."""
        return self.funding
    

    def get_total_cost(self):
        """Returns the total cost of the project."""
        return self.total_cost
    

    def get_start_date(self):
        """Returns the start date of the project."""
        return self.start_date
    

    def get_end_date(self):
        """Returns the end date of the project."""
        return self.end_date
    

    # Mutator methods
    def set_project_name(self, project_name):
        """Assigns a new project name based on the provided user input."""
        self.project_name = project_name


    def set_category(self, category):
        """Assigns a new category based on the provided user input."""
        self.category = category


    def set_state(self, state):
        """Assigns a new state location based on the provided user input."""
        self.state = state


    def set_city(self, city):
        """Assigns a new city location based on the provided user input."""
        self.city = city


    def set_funding(self, funding):
        """Assigns a new total funding amount for the project based on the provided user input."""
        self.funding = funding  


    def set_total_cost(self, total_cost):
        """Assigns a new total cost for the project based on the provided user input."""
        self.total_cost = total_cost


    def set_start_date(self, start_date):
        """Assigns a new project start date based on the provided user input."""
        self.start_date = start_date


    def set_end_date(self, end_date):
        """Assigns a new project end date based on the provided user input."""
        self.end_date = end_date


    @abstractmethod
    def display_details(self):
        """Displays detailed information for a single project."""
        pass


    def to_dict(self):
        """Serialises project information to a dictionary."""
        return {
            "project_name": self.project_name,
            "category": self.category,
            "state": self.state,
            "city": self.city,
            "funding": self.funding,
            "total_cost": self.total_cost,
            "start_date": self.start_date,
            "end_date": self.end_date,
            "type": self.__class__.__name__
        }
    
    
    @staticmethod
    def from_dict(data):
        """Deserialises project information from a dictionary."""
        if data["type"] == "Education":
            return Education(
                data["project_name"], data["category"], data["state"], data["city"],
                data["funding"], data["total_cost"], data["start_date"], data["end_date"]
            )
        else:
            return RenewableEnergy(
                data["project_name"], data["category"], data["state"], data["city"],
                data["funding"], data["total_cost"], data["start_date"], data["end_date"]
            )
        

class RenewableEnergy(Project):
    """This is a class for renewable energy projects."""
    def display_details(self):
        return(f'\n** PROJECT INFORMATION **\n'
               f'Name: {self.get_project_name()}\n'
               f'Category: {self.get_category()}\n'
               f'Location: {self.get_city()}, {self.get_state()}\n'
               f'Funding: ${self.get_funding():,.2f}\n'
               f'Total Cost: ${self.get_total_cost():,.2f}\n'
               f'Period: {self.get_start_date()} ~ {self.get_end_date()}\n')
    

class Education(Project):
    """This is a class for educational projects."""
    def display_details(self):
        return(f'\n** PROJECT INFORMATION **\n'
               f'Name: {self.get_project_name()}\n'
               f'Category: {self.get_category()}\n'
               f'Location: {self.get_city()}, {self.get_state()}\n'
               f'Funding: ${self.get_funding():,.2f}\n'
               f'Total Cost: ${self.get_total_cost():,.2f}\n'
               f'Period: {self.get_start_date()} ~ {self.get_end_date()}\n')


# A class for running the project management system
class ProjectManagementSystem:
    """A singleton class to manage projects for the ARENA Project Management System."""
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(ProjectManagementSystem, cls).__new__(cls)
        return cls._instance
    

    def __init__(self):
        self.projects = []
        self.file_name = ""
        self.modified = False 


    def display_menu(self):
        """Displays the main menu for the Project Management System and handles user input."""
        choice = '0'
        while choice != '10':
            print('\n** MENU **')
            print('1) Import from text file')
            print('2) Create a new project')
            print('3) Search projects')
            print('4) View all projects')
            print('5) Modify existing projects')
            print('6) Import from JSON')
            print('7) Export to JSON')
            print('8) Generate summary report')
            print('9) Generate funding charts')
            print('10) Exit the program')
            choice = input('\nPlease enter your choice: ')
            
            if choice == '1':
                self.import_file()
            elif choice == '2':
                self.create_project()
            elif choice == '3':
                self.search_project()
            elif choice == '4':
                self.view_projects()
            elif choice == '5':
                self.modify_project()
            elif choice == '6':
                self.load_from_json()
            elif choice == '7':
                self.save_to_json()
            elif choice == '8':
                self.generate_report()
            elif choice == '9':
                self.generate_chart()
            elif choice == '10':
                break
            else:
                # Displays error message if user enters invalid input
                print('\n** Error: Invalid input! **')


    def _write_projects_to_file(self):
            """Writes all projects to the designated text file."""
            try:
                with open(self.file_name, 'w') as file:
                    for project in self.projects:
                        file.write(f"\nProject info:\n")
                        file.write(f"Name: {project.project_name},\n")
                        file.write(f"Category: {project.category},\n")
                        file.write(f"Location: {project.city}, {project.state},\n")
                        file.write(f"Funding: {project.funding:.2f},\n")
                        file.write(f"Total Cost: {project.total_cost:.2f},\n")
                        file.write(f"Period: {project.start_date} ~ {project.end_date},\n")
                # Display confirmation
                print(f"\nProjects saved to '{self.file_name}' successfully!")
   
            except Exception as e:
                print(f"\n** Error: Unable to save projects to file: {e} **")


    def import_file(self, filename=None):
        """Imports projects from a text file and appends them to the existing list of projects."""
        # Clear existing projects
        self.projects = []

        # Use provided filename or prompt the user
        if filename is not None:
            self.file_name = filename
        else:
            self.file_name = input("\nPlease enter the text file name: ")
        if not self.file_name.lower().endswith('.txt'):
            self.file_name += '.txt'
        try:
            with open(self.file_name, 'r') as file:
                print(f"\nFile '{self.file_name}' opened successfully!")
                project_data = []
                for line in file:
                    line = line.strip()
                    # Skip empty lines
                    if not line.strip():
                        continue
                    
                    # Check for "Project info:" to identify the start of a new project
                    if line.startswith("Project info:"):
                        if project_data:
                            # Process the previous project data
                            self._process_project_data(project_data)
                            project_data = []
                        continue
                    
                    # Collect project details
                    project_data.append(line.strip())
                
                # Process the last project in the file
                if project_data:
                    self._process_project_data(project_data)

            # Confirmation of project importation
            print(f"\nProjects imported from '{self.file_name}' successfully!")

        except FileNotFoundError:
            print(f"\n** Error: File '{self.file_name}' not found! **")

        except Exception as e:
            print(f"\n** Error: An unexpected error occurred: {e} **")


    def _process_project_data(self, project_data):
        """Processes a list of lines representing a single project."""
        try:
            # Extract project details from the collected lines
            project_name = project_data[0].split(': ')[1].strip(',')
            category = project_data[1].split(': ')[1].strip(',')
            location = project_data[2].split(': ')[1].strip(',')
            city, state = location.split(', ')
            funding = float(project_data[3].split(': ')[1].strip(','))
            total_cost = float(project_data[4].split(': ')[1].strip(','))
            period = project_data[5].split(': ')[1].strip(',')
            start_date, end_date = period.split(' ~ ')

            # Determine the correct project category type
            if 'education' in category.lower():
                project = Education(project_name, category, state.strip(), city.strip(), funding, total_cost, start_date.strip(), end_date.strip())
            else:
                project = RenewableEnergy(project_name, category, state.strip(), city.strip(), funding, total_cost, start_date.strip(), end_date.strip())

            # Add the project to the list
            self.projects.append(project)

        # Error handling
        except (IndexError, ValueError) as e:
            print(f"** Error processing project data: {project_data} - {e} **")

        except Exception as e:
            print(f"\n** Error: An unexpected error occurred: {e} **")


    def create_project(self):
        """Create a new project object based on user input and add it to the system."""
        print('\n** CREATE NEW PROJECT **')

        # List of valid Australian states/territories
        valid_states = ['New South Wales', 'Victoria', 'Queensland',
                        'Western Australia', 'South Australia',
                        'Tasmania', 'Australian Capital Territory',
                        'Northern Territory']

        # Collect user inputs with validation
        project_name = input('\nProject name: ').strip()
        while not project_name:
            print("** Error: Project name cannot be empty. Please enter a valid name. **")
            project_name = input('\nProject name: ').strip().title()

        category = input('Category: ').strip()
        while not category:
            print("** Error: Category cannot be empty. Please enter a valid category. **")
            category = input('Category: ').strip().title()

        # Collect/validate start date input in DD/MM/YYYY format
        while True:
            start_date = input('Start Date (DD/MM/YYYY): ').strip()
            try:
                datetime.datetime.strptime(start_date, "%d/%m/%Y")
                break
            except ValueError:
                print("** Error: Start date must be in DD/MM/YYYY format and be a valid date.")
        
        # Collect/validate end date input in DD/MM/YYYY format
        while True:   
            end_date = input('End Date (DD/MM/YYYY): ').strip()
            try:
                datetime.datetime.strptime(end_date, "%d/%m/%Y")
                break
            except ValueError:
                print("** Error: End date must be in DD/MM/YYYY format and be a valid date.")

        # Input validation for Australian states/territories
        while True:
            state = input('State: ').strip().title()
            if state_pattern.match(state):
                break
            print(f"\n** Error: Invalid state. **\n\nPlease enter one of the following:\n\n{'\n'.join(valid_states)}\n")

        # Input validation for cities
        while True:
            city = input('City: ').strip().title()
            if city:
                break
            print("** Error: City cannot be empty. Please enter a valid city. **")

        # Input validation for funding data to 2 d.p. with correct units
        while True:
            funding_input = input('Funding (e.g. 100000.00, 500k or 4.81m): $').strip().replace(' ', '')
            if funding_pattern.match(funding_input):
                funding_str = funding_input.replace('$', '').replace(',', '').lower()
                try:
                    if funding_str.endswith('m'):
                        funding = float(funding_str[:-1]) * 1_000_000
                    elif funding_str.endswith('k'):
                        funding = float(funding_str[:-1]) * 1_000
                    else:
                        funding = float(funding_str)
                    funding = round(funding, 2)
                    if funding < 0:
                        raise ValueError("Funding cannot be negative.")
                    break
                except ValueError:
                    print("** Error: Please enter a valid funding amount. **")
            else:
                print("** Error: Funding must be a number with two decimals, e.g. 100000.00, 500k or 4.81m **")

        # Input validation for total project cost data to 2 d.p. with correct units
        while True:
            total_cost_input = input('Total cost (e.g. 100000.00, 500k or 4.81m): $').strip().replace(' ', '')
            if funding_pattern.match(total_cost_input):
                total_cost_str = total_cost_input.replace('$', '').replace(',', '').lower()
                try:
                    if total_cost_str.endswith('m'):
                        total_cost = float(total_cost_str[:-1]) * 1_000_000
                    elif total_cost_str.endswith('k'):
                        total_cost = float(total_cost_str[:-1]) * 1_000
                    else:
                        total_cost = float(total_cost_str)
                    total_cost = round(total_cost, 2)
                    if total_cost < 0:
                        raise ValueError("Total cost cannot be negative.")
                    break
                except ValueError:
                    print("** Error: Please enter a valid total cost amount. **")
            else:
                print("** Error: Total cost must be a number with two decimals, e.g. 100000.00, 500k or 4.81m **")

        # Create new project based on the category
        if 'education' in category.lower():
            project = Education(project_name, category, state, city, funding, total_cost, start_date, end_date)
        else:
            project = RenewableEnergy(project_name, category, state, city, funding, total_cost, start_date, end_date)
        
        # Append to list of projects
        self.projects.append(project)
        self.modified = True

        # Display confirmation and project information
        print('\nProject created successfully!')
        print(project.display_details())

        # Save to both .txt and .json
        if not self.file_name:
            self.file_name = "ARENA_projects.txt"
        self._write_projects_to_file()
        self.save_to_json("ARENA_projects.json")
        

    def search_project(self):
        """Search for projects by project name, category, or staete"""
        print('\n** SEARCH PROJECTS **')
        print('1) Search by name'
              '\n2) Search by category'
              '\n3) Search by state')
        choice = input('\nPlease enter your choice: ').strip()

        if choice == '1':
            search_term = input('\nEnter project name (or part of it) to search: ').strip().lower()
            if not search_term:
                print('\n** Error: Search term cannot be empty. **')
                return

            matches = [p for p in self.projects if search_term in p.get_project_name().lower()]
            
            if matches:
                print(f'\nFound {len(matches)} project(s) matching "{search_term}":')
                for project in matches:
                    print(project.display_details())
            else:
                print(f'\nNo projects found matching "{search_term}".')

        elif choice == '2':
            search_term = input('\nEnter category (or part of it) to search: ').strip().lower()
            if not search_term:
                print('\n** Error: Search term cannot be empty. **')
                return
            
            matches = [p for p in self.projects if search_term in p.get_category().lower()]
            
            if matches:
                print(f'\nFound {len(matches)} project(s) in category "{search_term}":')
                for project in matches:
                    print(project.display_details())
            else:
                print(f'\nNo projects found in category "{search_term}".')

        elif choice == '3':
            search_term = input('\nEnter state (or part of it) to search: ').strip().lower()
            if not search_term:
                print('\n** Error: Search term cannot be empty. **')
                return
            
            matches = [p for p in self.projects if search_term in p.get_state().lower()]
            
            if matches:
                print(f'\nFound {len(matches)} project(s) in state "{search_term}":')
                for project in matches:
                    print(project.display_details())
            else:
                print(f'\nNo projects found in state "{search_term}".')
                
    
    # Method displays all projects currently loaded in the system
    def view_projects(self):
        """Displays all projects in the system."""
        print('\n** VIEW ALL PROJECTS **')
        if not self.projects:
            print('\nNo projects available.')
        else:
            for project in self.projects:
                print(project.display_details())


    # Method to update user-specified project attributes
    def modify_project(self):
        """Updates specified attributes for a project requested by the user."""
        print('\n** MODIFY PROJECT **')

        # User enters name of project to update
        name = input('\nEnter project name: ')

        # Flag to confirm whether project is found
        project_found = False

        # Loop through projects to find a match
        for project in self.projects:
            if name.lower() == project.get_project_name().lower():
                project_found = True
                changed = False
                print('\nWhich attribute would you like to update? '
                      '\n1) Project Name'
                      '\n2) Category'
                      '\n3) Location'
                      '\n4) Funding'
                      '\n5) Total Cost'
                      '\n6) Period')
                choice = input('\nPlease enter your choice: ')

                # Decision structure to update user-specified attribute
                if choice == '1':
                    new_name = input('\nEnter new project name: ').strip().title()
                    # Set new project name attribute
                    project.set_project_name(new_name)
                    print('\nProject name updated successfully!')
                    changed = True

                elif choice == '2':
                    new_category = input('\nEnter new category: ').strip().title()
                    # Set new category attribute
                    project.set_category(new_category)
                    print('\nCategory updated successfully!')
                    changed = True

                elif choice == '3':
                    # Regex validation for state
                    while True:
                        new_state = input('\nEnter new state: ').strip().title()
                        if state_pattern.match(new_state):
                            break
                        print(f"\n** Error: Invalid state. **\n\nPlease enter one of the following:\n\n{'\n'.join(['New South Wales', 'Victoria', 'Queensland', 'Western Australia', 'South Australia', 'Tasmania', 'Australian Capital Territory', 'Northern Territory'])}\n")
                    
                    # City input validation
                    while True:
                        new_city = input('Enter new city: ').strip().title()
                        if new_city:
                            break
                        print("** Error: City cannot be empty. Please enter a valid city. **")
                    
                    # Set new attribute values
                    project.set_state(new_state)
                    project.set_city(new_city)
                    print('\nLocation updated successfully!')
                    changed = True

                elif choice == '4':
                    while True:
                        funding_input = input('\nEnter new funding (e.g. 100000.00, 500k or 4.81m): $').strip().replace(' ', '')
                        if funding_pattern.match(funding_input):
                            funding_str = funding_input.replace('$', '').replace(',', '').lower()
                            try:
                                if funding_str.endswith('m'):
                                    new_funding = float(funding_str[:-1]) * 1_000_000
                                elif funding_str.endswith('k'):
                                    new_funding = float(funding_str[:-1]) * 1_000
                                else:
                                    new_funding = float(funding_str)
                                new_funding = round(new_funding, 2)
                                if new_funding < 0:
                                    raise ValueError("Funding cannot be negative.")
                                project.set_funding(new_funding)
                                print('\nFunding updated successfully!')
                                changed = True
                                break
                            except ValueError:
                                print("** Error: Please enter a valid funding amount. **")
                        else:
                            print("** Error: Funding must be a number with two decimals, e.g. 100000.00, 500k or 4.81m **")

                elif choice == '5':
                    while True:
                        total_cost_input = input('Total cost (e.g. 100000.00, 500k or 4.81m): $').strip().replace(' ', '')
                        if funding_pattern.match(total_cost_input):
                            total_cost_str = total_cost_input.replace('$', '').replace(',', '').lower()
                            try:
                                if total_cost_str.endswith('m'):
                                    total_cost = float(total_cost_str[:-1]) * 1_000_000
                                elif total_cost_str.endswith('k'):
                                    total_cost = float(total_cost_str[:-1]) * 1_000
                                else:
                                    total_cost = float(total_cost_str)
                                total_cost = round(total_cost, 2)
                                if total_cost < 0:
                                    raise ValueError("Total cost cannot be negative.")
                                project.set_total_cost(total_cost)
                                print('\nTotal cost updated successfully!')
                                changed = True
                                break
                            except ValueError:
                                print("** Error: Please enter a valid total cost amount. **")
                        else:
                            print("** Error: Total cost must be a number with two decimals, e.g. 100000.00, 500k or 4.81m **")

                elif choice == '6':        
                    while True:
                        new_start_date = input('\nEnter new start date (DD/MM/YYYY): ')
                        new_end_date = input('\nEnter new end date (DD/MM/YYYY): ')
                        try:
                            datetime.datetime.strptime(new_start_date, "%d/%m/%Y")
                            datetime.datetime.strptime(new_end_date, "%d/%m/%Y")
                            # Set new start and end dates
                            project.set_start_date(new_start_date)
                            project.set_end_date(new_end_date)
                            print('\nPeriod updated successfully!')
                            changed = True
                            break
                        except ValueError:
                            print('\n** Error: Dates must be in DD/MM/YYYY format and be valid. **')

                else:
                    # Displays error message if user input is invalid
                    print('\n** Error: Please enter valid input! **')
    
                # Save modifications to file
                if changed:
                    self.modified = True
                    if not self.file_name:
                        self.file_name = "ARENA_projects.txt"
                    self._write_projects_to_file()
                    self.save_to_json("ARENA_projects.json")
                return 
        
        # Error message if no project is found
        if not project_found:
            print('\n** Error: Project not found! **')


    # This method creates a project report based on either 'category' or 'state'
    def generate_report(self):
        """Generates a summary report based on user-selected criteria."""
        print('\n** GENERATE SUMMARY REPORT **')
        print('\n1) Generate report by category'
              '\n2) Generate report by state')
        choice = input('\nPlease enter your choice: ')

        if choice == '1':
            # If user selects 'category'
            category = input('\nEnter the category to generate the report for: ')
            filtered_projects = [project for project in self.projects if project.get_category().lower() == category.lower()]

            # If no projects found in that user-defined category
            if not filtered_projects:
                print(f'\nNo projects found for category: {category}')
                return

            # Save to new text file
            file_name = f'ARENA_project_{category.replace(" ", "_").lower()}.txt'
            try:
                with open(file_name, 'w') as file:
                    file.write(f'Projects in category: {category} ({len(filtered_projects)} projects)\n')
                    for project in filtered_projects:
                        file.write(f'\nName: {project.get_project_name()},\n')
                        file.write(f'Location: {project.get_city()}, {project.get_state()},\n')
                        file.write(f'Funding: ${project.get_funding():,.2f},\n')
                        file.write(f'Total Cost: ${project.get_total_cost():,.2f},\n')
                        file.write(f'Period: {project.get_start_date()} ~ {project.get_end_date()},\n')

                # Display success message
                print(f"\nReport generated successfully and saved to '{file_name}'!")

            # Error handling when saving file
            except Exception as e:
                print(f'\n** Error: Unable to save report to file: {e} **')

        elif choice == '2':
            # User selects 'state'
            state = input('\nEnter the state to generate the report for: ')
            filtered_projects = [project for project in self.projects if project.get_state().lower() == state.lower()]

            # If no projects found in that user-defined 'state'
            if not filtered_projects:
                print(f'\nNo projects found for state: {state}')
                return

            # Save to new text file
            file_name = f'ARENA_project_{state.replace(" ", "_").lower()}.txt'
            try:
                with open(file_name, 'w') as file:
                    file.write(f'Projects in state: {state} ({len(filtered_projects)} projects)\n')
                    for project in filtered_projects:
                        file.write(f'\nName: {project.get_project_name()},\n')
                        file.write(f'Location: {project.get_city()}, {project.get_state()},\n')
                        file.write(f'Funding: ${project.get_funding():,.2f},\n')
                        file.write(f'Total Cost: ${project.get_total_cost():,.2f},\n')
                        file.write(f'Period: {project.get_start_date()} ~ {project.get_end_date()},\n')

                # Display success message
                print(f"\nReport generated successfully and saved to '{file_name}'!")

            # Error handling for 
            except Exception as e:
                print(f'\n** Error: Unable to save report to file: {e} **')

        else:
            # Invalid input
            print('\n** Error: Invalid input! Please select 1 or 2 **')


    def generate_chart(self):
        """Visualises project funding using bar, line, pie and scatter charts."""
        print("\n** GENERATE STATISTICAL VISUALISATION **")
        if not self.projects:
            print("\nNo projects available to visualise.")
            return
        
        # Prompt user to filter projects by category or state
        print('1) Filter by category')
        print('2) Filter by state')
        print('3) Show all projects')
        filter_choice = input('\nPlease enter your choice: ')

        filtered_projects = self.projects
        charts_filename = "ARENA_project_funding_charts.png"

        # Filter projects based on category
        if filter_choice == '1':
            category = input('\nEnter the category to visualise: ').strip()
            filtered_projects = [p for p in self.projects if p.get_category().lower() == category.lower()]
            if not filtered_projects:
                print(f"\nNo projects found for category: {category}")
                return
            charts_filename = f"ARENA_funding_charts_{category.replace(' ', '_').lower()}.png"

        # Filter projects based on state    
        elif filter_choice == '2':
            state = input('\nEnter the state to visualise: ').strip()
            filtered_projects = [p for p in self.projects if p.get_state().lower() == state.lower()]
            if not filtered_projects:
                print(f"\nNo projects found for state: {state}")
                return
            charts_filename = f"ARENA_funding_charts_{state.replace(' ', '_').lower()}.png"
        
        # Show all projects
        elif filter_choice == '3':
            pass
            
        else:
            print('\n** Error: Invalid input! **')
            return

        # Create charts based in successful search results
        names = [p.get_project_name() for p in filtered_projects]
        funding = [p.get_funding() for p in filtered_projects]

        plt.figure(figsize=(17, 11))
        plt.suptitle('ARENA Project Funding Visualisation')

        # Bar Chart (top-left)
        plt.subplot(2, 2, 1)
        plt.bar(names, funding, color='skyblue')
        plt.title('Bar Chart')
        plt.xlabel('Project Name')
        plt.ylabel('Funding (AUD)')
        plt.xticks(rotation=45, ha='right')

        # Line Chart (top-right)
        plt.subplot(2, 2, 2)
        plt.plot(names, funding, marker='o', color='green')
        plt.title('Line Chart')
        plt.xlabel('Project Name')
        plt.ylabel('Funding (AUD)')
        plt.xticks(rotation=45, ha='right')

        # Pie Chart (bottom-left)
        plt.subplot(2, 2, 3)
        plt.pie(funding, labels=names, autopct='%1.1f%%', startangle=140, radius=1.5)
        plt.title('Pie Chart', pad=45)

        # Scatter Plot (bottom-right)
        plt.subplot(2, 2, 4)
        sizes = [f / 1000 for f in funding]
        colour_options = list(range(len(names)))
        plt.scatter(
            names, funding, 
            c=colour_options, 
            s=sizes,
            cmap='tab10'
        )
        plt.title('Scatter Plot')
        plt.xlabel('Project Name')
        plt.ylabel('Funding (AUD)')
        plt.xticks(rotation=45, ha='right')

        plt.tight_layout(pad=3.0)
        plt.subplots_adjust(hspace=1.0, wspace=0.3)
        plt.savefig(f"{charts_filename}")
        plt.close()
        print(f"\nFunding charts saved as '{charts_filename}'")


    def save_to_json(self, filename=None):
        """Saves all projects to a JSON file."""
        if not filename:
            filename = input("\nEnter JSON file name to save: ").strip()
        if not filename.lower().endswith('.json'):
            filename += '.json'
        try:
            with open(filename, 'w') as f:
                json.dump([p.to_dict() for p in self.projects], f, indent=4)
            print(f"\nProjects saved to '{filename}' successfully!")
        except Exception as e:
            print(f"\n** Error saving to JSON: {e} **")


    def load_from_json(self, filename=None):
        """Loads projects from a JSON file."""
        if not filename:
            filename = input("\nEnter JSON file name to load: ")
        if not filename.lower().endswith('.json'):
            filename += '.json'
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
                self.projects = [Project.from_dict(d) for d in data]
            print(f"\nProjects loaded from {filename} successfully!")
        except FileNotFoundError:
            print(f"\n** JSON file '{filename}' not found. Attempting to load from text file instead... **")
            self.import_file()
        except Exception as e:
            print(f"\n** Error loading from JSON: {e} **")


    def exit_system(self):
        """Prompt the user to confirm Project Management System exit by entering 'x' or 'X'."""
        print("\n** Thanks for using the ARENA PROJECT MANAGEMENT SYSTEM **")
        while True:
            confirm = input("\nEnter 'x' or 'X' to exit the program: ")
            if confirm.lower() == 'x':
                # Save changes if user modifications occurred 
                if self.modified:
                    if not self.file_name:
                        self.file_name = "ARENA_projects.txt"
                    # Save changes to .txt file
                    self._write_projects_to_file()
                    # Save changes to .json file
                    self.save_to_json("ARENA_projects.json")
                    # Display confirmation and exit program
                    print('\nChanges saved. Exiting system...\n')
                else:
                    print('\nNo changes to save. Exiting system...\n')
                break
            else:
                print("\n** Error: Invalid input! **")


if __name__ == '__main__':
    """Main entry point for the ARENA Project Management System."""

    # Informs the user of this initalisation stage which involves pre-loading project information into the system.
    print('\nInitialising system...')

    # Create the project management system object
    pms = ProjectManagementSystem()
    
    # Greet user
    print('\n** Welcome to the ARENA PROJECT MANAGEMENT SYSTEM **')

    # Run the Project Management System
    pms.display_menu()

    # Exit the Project Management System
    pms.exit_system()