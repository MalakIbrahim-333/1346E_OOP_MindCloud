# Class Phone
class Phone:
    def __init__(self):
        self.contacts = set()  # Save contacts

    def create_contact(self, name):
        self.contacts.add(name)
        print(f"Added contact '{name}'")

    def delete_contact(self, name):
        if name in self.contacts:
            self.contacts.remove(name)
            print(f"Removed {name} from contacts.")
        else:
            print(f"Contact '{name}' not found.")

    def dial_phone(self, name):
        if name in self.contacts:
            print("Calling...")
        else:
            print(f"Name '{name}' not found, cannot make call.")


# Class CameraUnit
class CameraUnit:
    def capture_pic(self):
        print("Was able to capture that image.")


# Class Smartphone inherits from Phone and CameraUnit
class Smartphone(Phone, CameraUnit):
    def __init__(self):
        Phone.__init__(self)  # Initialize Phone part
        t


# Uncomment to test
#phone = Smartphone()
#phone.create_contact("Malak")
#phone.create_contact("Mariam")
#phone.dial_phone("Malak")  # Calling...
#phone.dial_phone("Mariam")  # The name is not found
#phone.capture_pic()  # Was able to capture that image
#phone.delete_contact("Manar")
#phone.dial_phone("Manar")  # Name 'Manar' not found
