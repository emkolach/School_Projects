import sys
import random
import queue
from datetime import datetime, timedelta

class Management:
    """Class definition for the participant interface"""

    def __init__(self):
        self.participants = []  # List to store participant objects
        self.studies = []

    def add_participant(self, participant):
        """Adds a new participant to the system"""
        self.participants.append(participant)

    def view_participants(self):
        """Displays the list of participants along with their details"""
        print("\nList of Participants:")
        if not self.participants:
            print("No participants enrolled yet.")
            return
        for participant in self.participants:
            print(f"Participant ID: {participant.participant_id}")
            print(f"Name: {participant.first_name} {participant.last_name}")
            print(f"Year of Birth: {participant.year_of_birth}")
            print(f"Demographics: {participant.demographics}")
            print("-" * 50)

    def search_participant(self, search_term):
        """Searches for a participant by ID or name"""
        found_participants = []
        for participant in self.participants:
            if str(participant.participant_id) == search_term or \
               participant.first_name.lower() == search_term.lower() or \
               participant.last_name.lower() == search_term.lower():
                   found_participants.append(participant)
        if not found_participants:
            print("No matching participants found.")
            return
        print("\nMatching Participant(s):")
        for participant in found_participants:
            print(f"Participant ID: {participant.participant_id}")
            print(f"Name: {participant.first_name} {participant.last_name}")
            print(f"Year of Birth: {participant.year_of_birth}")
            print(f"Demographics: {participant.demographics}")
            print("-" * 50)

    def view_study_progress(self):
        """Displays the progress of each study"""
        print("\nStudy Progress:")
        for study, details in self.studies.items():
            print(f"Study: {study}")
            print(f"Participants Enrolled: {details['participants_enrolled']}")
            print(f"Appointments Scheduled: {details['appointments_scheduled']}")
            print("-" * 50)

    def consent_participant(self, participant):
        """Manages participant consent, generating a unique ID upon consent."""
        print("\nWelcome! We're excited to have you use our schedule planner to participate in a research study.")
        print("\nPlease follow the instructions carefully.")
        print("\nBy consenting to participating, you agree to share necessary personal information about yourself.")
        consent = input("Do you consent to participate in a study? (Yes/No): ").strip().capitalize()
        if consent == 'Yes':
            participant.generate_participant_id()
            self.add_participant(participant)
            print("Thank you for your consent. You've been added to our system.")
        else:
            print("We respect your decision. Have a good day!")
            sys.exit()

class Participant:
    """Represents individual participants enrolled in research studies."""

    def __init__(self):
        self.participant_id = None
        self.first_name = ""
        self.last_name = ""
        self.year_of_birth = 0
        self.demographics = {}
        self.mental_health_score = 0
        self.age_score = 0
        self.addiction_score = 0
        self.eligible_studies = []  # List to store eligible studies
        self.study_responses = {}

    def generate_participant_id(self):
        """Generates a unique participant ID upon enrollment."""
        self.participant_id = random.randint(10000, 99999)

    def intake_questionnaire(self):
        """Conducts the intake questionnaire for participant qualification."""
        print("\nLet's start by collecting some basic information about you.")
        self.first_name = input("First Name: ").strip()
        self.last_name = input("Last Name: ").strip()
        while True:
            try:
                self.year_of_birth = int(input("Year of Birth (4 digits): ").strip())
                if len(str(self.year_of_birth)) != 4:
                    print("Please enter a valid 4-digit year.")
                else:
                    break
            except ValueError:
                print("Please enter a valid year of birth.")

        print("\nNow, let's gather some demographic information about you:")
        self.demographics['gender'] = input("Gender (Please enter 'M', 'F', 'Other': ").strip().capitalize()
        self.demographics['ethnicity'] = input("Ethnicity: ").strip().capitalize()
        self.demographics['education'] = input("Years of Education: ").strip().capitalize()

        print("\nPlease answer the following questions to help us understand your eligibility for a study:")

        while True:

            try:

                psychiatric_history = input("Do you have a family history of psychiatric disorders? (Yes/No): ").strip().capitalize()



                if psychiatric_history not in ['Yes', 'No']:

                    print("Please enter either 'Yes' or 'No'.")

                else:

                    if psychiatric_history == 'Yes':

                        self.mental_health_score += 1

                    break

            except ValueError:

                print("Please enter a valid response.")



        while True:

            try:

                medication_history = input("Have you ever taken medication for a psychiatric disorder? (Yes/No): ").strip().capitalize()

                if medication_history not in ['Yes', 'No']:

                    print("Please enter either 'Yes' or 'No'.")

                else:

                    if medication_history == 'Yes':

                        self.mental_health_score += 1

                    break

            except ValueError:

                print("Please enter a valid response.")



        while True:

            try:

                diagnosis_history = input("Have you ever been diagnosed with a psychiatric disorder? (Yes/No): ").strip().capitalize()

                if diagnosis_history not in ['Yes', 'No']:

                    print("Please enter either 'Yes' or 'No'.")

                else:

                    if diagnosis_history == 'Yes':

                        self.mental_health_score += 1

                    break

            except ValueError:

                print("Please enter a valid response.")



        age = 2024 - self.year_of_birth

        if age > 55:

            self.age_score += 1



        while True:

            try:

                dementia_family_history = input("Do you have a family history of dementia or Alzheimer’s? (Yes/No): ").strip().capitalize()

                if dementia_family_history not in ['Yes', 'No']:

                    print("Please enter either 'Yes' or 'No'.")

                else:

                    if dementia_family_history == 'Yes':

                        self.age_score += 1

                    break

            except ValueError:

                print("Please enter a valid response.")



        while True:

            try:

                dementia_diagnosis = input("Have you been diagnosed with dementia or Alzheimer’s? (Yes/No): ").strip().capitalize()

                if dementia_diagnosis not in ['Yes', 'No']:

                    print("Please enter either 'Yes' or 'No'.")

                else:

                    if dementia_diagnosis == 'Yes':

                        self.age_score += 1

                    break

            except ValueError:

                print("Please enter a valid response.")



        while True:

            try:

                substance_abuse_history = input("Do you have a history of substance abuse issues? (Yes/No): ").strip().capitalize()

                if substance_abuse_history not in ['Yes', 'No']:

                    print("Please enter either 'Yes' or 'No'.")

                else:

                    if substance_abuse_history == 'Yes':

                        self.addiction_score += 1

                    break

            except ValueError:

                print("Please enter a valid response.")



        while True:

            try:

                substance_consumption = input("Have you consumed any addictive drugs or alcohol in the past two weeks? (Yes/No): ").strip().capitalize()

                if substance_consumption not in ['Yes', 'No']:

                    print("Please enter either 'Yes' or 'No'.")

                else:

                    if substance_consumption == 'Yes':

                        self.addiction_score += 1

                    break

            except ValueError:

                print("Please enter a valid response.")



        while True:

            try:

                substance_family_history = input("Do you have a family history of substance abuse issues? (Yes/No): ").strip().capitalize()

                if substance_family_history not in ['Yes', 'No']:

                    print("Please enter either 'Yes' or 'No'.")

                else:

                    if substance_family_history == 'Yes':

                        self.addiction_score += 1

                    break

            except ValueError:

                print("Please enter a valid response.")

    def determine_study_priority(self):
        """Determines the study priority based on participant scores."""
        # Use a priority queue to determine study priority
        study_queue = queue.PriorityQueue()

        # Check if participant is eligible for each study and add to the queue if eligible
        if self.mental_health_score > 0:
            study_queue.put((-self.mental_health_score, 'Mental Health Study'))
            self.eligible_studies.append('Mental Health Study')
        if self.age_score > 0:
            study_queue.put((-self.age_score, 'Elderly Study'))
            self.eligible_studies.append('Elderly Study')
        if self.addiction_score > 0:
            study_queue.put((-self.addiction_score, 'Addiction Study'))
            self.eligible_studies.append('Addiction Study')

        # Check if participant is eligible for any study
        if study_queue.empty():
            print("\nSorry, you are not eligible for any study.")
            sys.exit()

        # Get the highest priority study or studies if there's a tie
        highest_priority_studies = [study_queue.get()]
        while not study_queue.empty() and study_queue.queue[0][0] == highest_priority_studies[0][0]:
            highest_priority_studies.append(study_queue.get())

        print("\nBased on your answers, you are eligible for the following studies:")
        for priority_study in highest_priority_studies:
            print(priority_study[1])

class Appointment:

    """Represents appointments scheduled for participants in research studies."""

    def __init__(self, appointment_id, date, time, participant_id, study_choice = None):

        self.appointment_id = appointment_id

        self.date = date
        self.time = time

        self.participant_id = participant_id

        self.available_slots = {}  # Dictionary to store available time slots
        self.study_choice = study_choice


    def view_calendar(self, participant):

        """Displays a calendar view of available appointment slots for eligible participants."""

        print("Here are the available time slots for eligible studies:")

        if self.available_slots:

            for study, slots in self.available_slots.items():

                print(f"\nStudy: {study}")

                for date, times in slots.items():

                    print(f"Date: {date}")

                    print("Slots:", times)

        else:

            print("No available slots for any study.")



    def schedule_appointment(self, date, time, study):

        """Schedule an appointment for the participant."""

        if study not in self.available_slots:

            self.available_slots[study] = {}

        if date not in self.available_slots[study]:

            self.available_slots[study][date] = []

        self.available_slots[study][date].append(time)

        print(f"Appointment scheduled successfully for {date} at {time} for {study} study.")



    def cancel_appointment(self, date, time):

        """Cancels an existing appointment."""

        if date in self.available_slots and time in self.available_slots[date]:

            self.available_slots[date].remove(time)

            print("Appointment canceled successfully.")

        else:

            print("Appointment not found.")



    def update_appointment(self, appointment_id, new_participant_id\

                           =None, new_date=None, new_time=None):

        """Allows researchers to update appointment details."""

        if new_date:

            self.date = new_date

        if new_time:

            self.time = new_time

        if new_participant_id:

            self.participant_id = new_participant_id

        print("Appointment updated successfully.")



    def print_weekly_calendar(self):

        """Prints a weekly calendar with available time slots."""

        days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

        time_slots = ["08:00 AM", "08:30 AM", "09:00 AM", "09:30 AM", "10:00 AM", \

                      "10:30 AM", "11:00 AM", "11:30 AM"]



        # Print header row

        print("Weekly Calendar:")

        print("-" * 77)

        print("|    |", end="")

        for day in days_of_week:

            print(f"{day.center(15)}|", end="")

        print()

        print("-" * 77)



        # Print time slots and availability for each day

        for study in participant.eligible_studies:

            print(f"|{study.center(5)}|", end="")

            for day in days_of_week:

                if study in self.available_slots and day in self.available_slots[study]:

                    print("  Available  ".center(15) + "|", end="")

                else:

                    print("Not Available".center(15) + "|", end="")

            print()



        # Print bottom border

        print("-" * 77)

    def view_available_time_slots(self, participant, study_choice):
        """View available time slots for the selected study."""
        selected_study = participant.eligible_studies[study_choice - 1]
        print(f"Available time slots for {selected_study}:")
        if selected_study in self.available_slots:
            for date, times in self.available_slots[selected_study].items():
                print(f"Date: {date}")
                print("Available Times:", times)
        else:
            print("No available time slots for this study.")
        print("Thanks for using our schedule, have a great day!")

    def generate_available_time_slots(self, study):

        """Generate available time slots based on the study type."""

        if study == 'Mental Health Study':

            self.available_slots[study] = {

                '2024-04-22': ['10:00 AM', '11:00 AM'],

                '2024-04-23': ['09:00 AM', '10:00 AM'],


            }

        elif study == 'Elderly Study':

            self.available_slots[study] = {

                '2024-04-22': ['02:00 PM', '03:00 PM'],

                '2024-04-23': ['02:00 PM', '03:00 PM'],


            }

        elif study == 'Addiction Study':

            self.available_slots[study] = {

                '2024-04-22': ['10:00 AM', '11:00 AM'],

                '2024-04-23': ['09:00 AM', '10:00 AM'],


            }

        else:

            print("Invalid study type.")



        print("Available time slots for", study, ":")

        if study in self.available_slots:

            for date, times in self.available_slots[study].items():

                print(f"Date: {date}")

                print("Available Times:", times)

        else:

            print("No available time slots for this study.")



        print("Thanks for using our scheudle, have a great day!")

if __name__ == "__main__":
    print("Welcome!")

    role = input("Are you a Participant or a Researcher? (Type 'P' for Participant or 'R' for Researcher): ").strip().capitalize()

    if role == 'P':
        # participant interface
        management = Management()
        my_participant = Participant()
        management.add_participant(my_participant)
        management.consent_participant(my_participant)
        my_participant.generate_participant_id()
        my_participant.intake_questionnaire()
        my_participant.determine_study_priority()

        print("\nEligible Studies:")
        for idx, study in enumerate(my_participant.eligible_studies, 1):
            print(f"{idx}. {study}")

        while True:
            study_choice = input("\nSelect a study to view available time slots (Enter the corresponding number, or 'exit' to quit): ").strip().lower()
            if study_choice == 'exit':
                print("Exiting the schedule. Goodbye!")
                break
            elif study_choice.isdigit():
                study_choice = int(study_choice)
                if 1 <= study_choice <= len(my_participant.eligible_studies):
                    selected_study = my_participant.eligible_studies[study_choice - 1]
                    print(f"\nSelected Study: {selected_study}")
                    appointment = Appointment(appointment_id=random.randint(1000, 9999), date='', time='', participant_id=my_participant.participant_id)
                    available_times = appointment.available_slots.get(selected_study)
                    if available_times:
                        print(f"Available time slots for {selected_study}:")
                        for date, times in available_times.items():
                            print(f"Date: {date}")
                            print("Available Times:", times)
                    else:
                        print(f"No available time slots for {selected_study}.")
                    print("Thanks for using our schedule, have a great day!")
                else:
                    print("Invalid study choice. Please try again.")
            else:
                print("Invalid input. Please enter a number or 'exit'.")

    elif role == 'R':
        # Researcher interface
        management = Management()
        while True:
            print("\nResearcher Interface:")
            print("1. View Participants Enrolled in Studies")
            print("2. Exit")
            choice = input("Enter your choice (1-2): ").strip()
            if choice == '1':
                print("\nParticipants Enrolled in Studies:")
                for participant in management.participants:
                    print(f"Participant ID: {participant.participant_id}")

                participant_id = input("\nEnter the Participant ID to view their information: ").strip()
                valid_participant_ids = [p.participant_id for p in management.participants]
                if participant_id not in valid_participant_ids:
                    print("Invalid Participant ID. Please enter a valid ID.")
                    continue

                participant = next((p for p in management.participants if p.participant_id == participant_id), None)
                if participant:
                    print("\nParticipant Information:")
                    print(f"Name: {participant.first_name} {participant.last_name}")
                    print(f"Year of Birth: {participant.year_of_birth}")
                    print("Demographics:")
                    for key, value in participant.demographics.items():
                        print(f"- {key.capitalize()}: {value}")
                    print("Study Responses:")
                    for study, responses in participant.study_responses.items():
                        print(f"- Study: {study}")
                        for question, answer in responses.items():
                            print(f"  {question.replace('_', ' ').title()}: {answer}")
                else:
                    print("Participant not found.")
            elif choice == '2':
                print("Exiting the program. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1 or 2.")
    else:
        print("Invalid role. Please select 'P' for Participant or 'R' for Researcher.")
