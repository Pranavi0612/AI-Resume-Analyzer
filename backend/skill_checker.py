
def analyze_skills(skills):

    print("\n===== SKILL ANALYSIS =====")

    for skill in skills:
        print("Detected Skill:", skill)

    total = len(skills)

    print("\nTotal Skills:", total)

    if total >= 4:
        print("Good skill coverage")
    else:
        print("More skills can be added")


skills = input("Enter your skills separated by commas: ")

skill_list = skills.split(",")

analyze_skills(skill_list)
