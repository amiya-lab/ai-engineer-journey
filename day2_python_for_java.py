# Java HashMap -> Python dict
engineer = {
    "name": "Amiya",
    "role": "Backend Engineer",
    "skills": ["Java", "Kafka", "Spring"]
}

# Java ArrayList -> Python list
skills = engineer["skills"]
skills.append("Python")

# Java method -> Python function (no types required, hints optional)
def describe(person: dict) -> str:
        return f"{person['name']} is a {person['role']} who knows {', '.join(person['skills'])}"

print(describe(engineer))
print(f"Total skills: {len(skills)}")

# Java for-each -> Python for loop
for skill in skills:
    print(f"- {skill}")

# Java if/else -> Python if/elif/else (note: elif, and True/False capitalised)
experience_years = 8
if experience_years >= 8:
    level = "Staff"
elif experience_years >= 5:
    level = "Senior"
else:
    level = "Mid"
print(f"Level: {level}")

# Java streams -> list comprehension (you will use this constantly in AI code)
upper_skills = [s.upper() for s in skills]
long_skills = [s for s in skills if len(s) > 4]
print(upper_skills)
print(long_skills)

# Java class + constructor + getters -> Python class (much less boilerplate)
class Engineer:
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        self.skills = []

    def add_skill(self, skill: str):
        self.skills.append(skill)

    def describe(self) -> str:
        return f"{self.name} ({self.role}): {', '.join(self.skills)}"

amiya = Engineer("Amiya", "Backend Engineer")
amiya.add_skill("Java")
amiya.add_skill("Python")
print(amiya.describe())

# Java try/catch/finally -> Python try/except/finally
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"
    finally:
        print("divide attempted")

print(safe_divide(10, 2))
print(safe_divide(10, 0))

# Async: like Java CompletableFuture, but built into the language
import asyncio

async def fake_llm_call(prompt: str) -> str:
    await asyncio.sleep(1)  # simulates waiting on an API
    return f"Reply to: {prompt}"

async def main():
    # Run two calls at once instead of one after another
    results = await asyncio.gather(
        fake_llm_call("Explain RAG"),
        fake_llm_call("Explain agents"),
    )
    for r in results:
        print(r)

asyncio.run(main())