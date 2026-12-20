class Customer:

    def __init__(self, name, mobile):
        self.name = name
        self.mobile = mobile
        self.is_registered = True

    def get_profile(self):
        profile = {
            "Name": self.name,
            "Mobile": self.mobile,
            "Registered": self.is_registered
        }

        return profile

    def display_profile(self):
        print("\n--- Customer Profile ---")

        for key, value in self.get_profile().items():
            print(key, ":", value)
