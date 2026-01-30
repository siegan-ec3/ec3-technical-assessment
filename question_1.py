"""
## Instructions
- You have 30 minutes to complete this task
- While the assessment is in Python, pseudocode is accepted, however please show your train of thought via comments
- You are allowed to use the internet or any other resource however your usage of AI will be invigilated. 
- This task is designed to be open ended:
    - You may modify the internals of the methods within the classes provided.
    - You may add additional classes or methods
    - This task is to test your high level understanding of logic and potentially patterns, you do not need to implement concrete implementations 


## How to submit
- Create a new git branch with your name e.g. john-doe
- Commit and push your solution to this branch    
- Create a Solutions.md explaining your train of thought 

## Scenario
Assume you have a UserService class which has a method `generate_notification` to send an email when a user is created.
There is a new requirement that states notifications should now have the ability to send SMS's as well.
How would you go about adding the functionality to send either an Email or SMS from the generate_notification() method?
sfdfsd
"""

class Email:
    def send(self,message):
        print(f"Sending Email:{message}")

class UserService:
    def generate_notification(self):
        email = Email()
        email.send("Here is my notification!")

user_service = UserService()

user_service.generate_notification()
       
