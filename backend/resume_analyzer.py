
print("===== AI RESUME ANALYZER =====")

name = input("Enter your name: ")
education = input("Enter your education: ")
cgpa = float(input("Enter your CGPA: "))

skills = input("Enter your skills separated by commas: ")

skill_list = skills.split(",")

print("\n===== RESUME INFORMATION =====")

print("Name:", name)
print("Education:", education)
print("CGPA:", cgpa)

print("\nTechnical Skills:")

for skill in skill_list:
    print("-", skill.strip())

print("\nTotal Skills:", len(skill_list))
