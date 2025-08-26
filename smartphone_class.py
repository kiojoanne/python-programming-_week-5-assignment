# Assignment 1: Design Your Own Class

class Smartphone:
    # Constructor
    def _init_(self, brand, model, storage, battery):
        self.brand = brand            # attribute
        self.model = model            # attribute
        self.storage = storage        # attribute
        self.battery = battery        # attribute

    # Method 1
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    # Method 2
    def charge(self):
        self.battery = 100
        print(f"{self.brand} {self.model} is now fully charged!")

    # Method 3
    def info(self):
        print(f"Smartphone Info: {self.brand} {self.model}, Storage: {self.storage}GB, Battery: {self.battery}%")

# Inheritance Example
class GamingPhone(Smartphone):
    def _init_(self, brand, model, storage, battery, gpu):
        super()._init_(brand, model, storage, battery)  # inherit attributes from Smartphone
        self.gpu = gpu

    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} with GPU {self.gpu}!")

# --- Testing the classes ---
phone1 = Smartphone("Samsung", "Galaxy S22", 256, 80)
phone1.info()
phone1.call("0723456789")
phone1.charge()

gaming_phone = GamingPhone("Asus", "ROG Phone 7", 512, 50, "Adreno 740")
gaming_phone.info()
gaming_phone.play_game("PUBG Mobile")