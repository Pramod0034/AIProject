#Store patient details (dictionary of tuples)
patients = {
    "P001": ("John", 29, "Fever"),
    "P002": ("Lina", 45, "Diabetes"),
}
print("Patient Records:")
for pid, info in patients.items():
    print(pid, info)

#Count number of patients with specific disease (list)
diseases = ["Fever", "Cold", "Fever", "Diabetes", "Cold"]
print("Patients with Fever:", diseases.count("Fever"))

#Calculate average age (list)
ages = [29, 45, 60, 35, 50]
avg_age = sum(ages) / len(ages)
print("Average Age:", avg_age)

#Update patient record (dictionary)
patient = {"name": "John", "age": 29, "disease": "Fever"}
patient["age"] = 30
print("Updated patient info:", patient)

#Store doctor schedules (tuple)
doctor_schedule = ("Dr. Smith", ["Mon", "Wed", "Fri"])
print("Doctor:", doctor_schedule[0])
print("Available days:", doctor_schedule[1])