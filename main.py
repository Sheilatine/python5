# parent class
class Family:
    def __init__(self,name,age,role,health_status):
        self.name = name
        self.age = age
        self.role = role
        self.__health_status = health_status

    def introduce(self):
         print(f"Hi, I am {self.name}, a {self.age}-year-old, {self.role} in the family.")

    def get_health_status(self):  # getter (safe access)
        return self.__health_status

    def set_health_status(self, new_status):  # setter (safe update)
        self.__health_status = new_status
        print(f"{self.name}'s health status is now {self.__health_status}.")

# child class
class Child(Family):
    def __init__(self, name, age, role, health_status, school_grade):
        super().__init__(name, age, role, health_status)  # Call parent constructor
        self.school_grade = school_grade
 # Polymorphism: overriding the introduce() method
    def introduce(self):
        print(f"Hi, I am {self.name}, I am {self.age} years old, and I'm in grade {self.school_grade}.")

    def study(self):
        print(f"{self.name} is studying for grade {self.school_grade} exams 📘")


# --- Example usage ---
print("---- Parent Class ----")
parent1 = Family("Alice", 40, "Mother", "Good")
parent1.introduce()
print("Health:", parent1.get_health_status())

print("\n---- Child Class (Inheritance) ----")
child1 = Child("Brian", 12, "Son", "Fair", 7)
child1.introduce()  #overidden method (polymorphism)
child1.study()
print("Brian's Health before:", child1.get_health_status())  # check before update
child1.set_health_status("Excellent")   # update

