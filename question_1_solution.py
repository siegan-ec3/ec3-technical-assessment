class Email:
  def send(self,message):
    print(f"Sending Email:{message}")
    
class SMS:
  def send(self,message):
    print(f"Sending SMS:{message}")

class UserService:
  def generate_notification(self,notifier=None):
    #This will default back to email if there is no notifier provided
    if notifier is None:
      notifier = Email()
    notifier.send("Here is my notification")

user_service = UserService()

user_service.generate_notifcation() #This is the output for sending an EMAIL eg."Here is my notification"

user_service.generate_notifcation(SMS()) #This is the output for sending an SMS eg."Here is my notification"

#What changed was the following, an SMS class was created as it has the same 'send' method interface as the Email class.
#The generate_notification method was changed and a paramter called 'notifier' was added, if a notifier is not provided it will default back to Email, else will use the passed notifier.
