# Day 1: My first Python script
# Date: 2026-02-16

# --- Variables and types ---
name = "yespa"
background = "economics"
goal = "Data Analyst -> Data Scientist -> ML Engineer"
weekly_hours = 20

# --- Print statements ---
print("=" * 50)
print(f"Name: {name}")
print(f"Background: {background}")
print(f"Carrer Goal: {goal}")
print(f"Weekly study hours: {weekly_hours}")
print("=" * 50)

# --- Basic math ---
months = 6
total_hours = weekly_hours * 4 * months
print(f"\nIn {months} months, I will have studied ~{total_hours} hours.")

# --- A simple conditional ---
if total_hours >- 400:
    print("That's enough time to become job-ready. Let's go.")
else:
    print("Consider increasing weekly hours to hit your goal.")

# --- A list ---
skills_to_learn = [
    "Python",
    "Economics and Markets",
    "World politics and events",
    "pandas",
    "SQL",
    "Statistics",
    "Machine Learning",
    "Git",    
]

print(f"\nSkills on my roadmap ({len(skills_to_learn)} total):")
for i, skill in enumerate(skills_to_learn, 1):
    print(f" {i}. {skill}")

# --- A dictionary ---
current_skills = {
    "Excel": "Intermediate",
    "Python": "Beginner",
    "SQL" : "Not started",
    "Statistics": "Rusty",
    "Economics": "Intermediate",
}

print("\nCurrent skill levels:")
for skill, level in current_skills.items():
    print(f" {skill}: {level}")