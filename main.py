class car():
    def __init__(self, model, horsepower):
        self.model = model
        self.horsepower = horsepower
        print("New car:", self.model + " (" + str(self.horsepower) + " horsepower)")
    def __add__(self, other):
        return self
    def __lt__(self, other):
        return self.horsepower < other.horsepower
    def race(self):
        print(f"The {self.model} races as fast as it can!\n")
        
class truck(car):
    def __init__(self, model, horsepower):
        super().__init__(model, horsepower)
    def race(self):
        print(f"The {self.model} races as fast as it can!\n")


#https://en.wikipedia.org/wiki/Ford_Model_T_engine
c1 = car("Model T", 20)
c1.race()

#https://en.wikipedia.org/wiki/Mitsubishi_Minicab
t1 = truck("Mitsubishi Minicab", 50)
t1.race()

print(c1+t1)
