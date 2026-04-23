from pyscript import document

# 1.) define the Class as per instructions
class Classmate:   #used class instead of def because we are creating a classmate object
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self): #introduce is a method that will return a string introducing the classmate
        return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}."

# 2.) static list of classmates (can be empty or pre-filled with some classmates)
classm = [
    Classmate("Pauline", "Topaz", "English"),
    Classmate("Aurora", "Topaz", "Social Studies"),
    Classmate("Alex", "Topaz", "Math"),
    Classmate("Alfred", "Topaz", "TLE"),
    Classmate("Victor", "Topaz", "Physical Education")
]

# 3.) functions to add new input to our static list and to show the list of classmates
def add_info(event):
    # getting the values using the id from your HTML
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    if name and section and subject:
        new_student = Classmate(name, section, subject)
        classm.append(new_student)
        # Optional: Clear inputs after adding
        document.getElementById("name").value = ""
        document.getElementById("subject").value = ""
    else:
        document.getElementById("output").innerHTML = "<b>Please fill out all fields!</b>"

# 4.) function to display the list
def show_output(event):
    output_div = document.getElementById('output')
    output_div.innerHTML = "" # this will clear previous view
    
    for person in classm:
        output_div.innerHTML += f"<p>{person.introduce()}</p>" # this will call the introduce method for each classmate and display it in the output div