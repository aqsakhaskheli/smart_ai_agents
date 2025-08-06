from agents import function_tool # type: ignore

@function_tool
def get_career_roadmap(field: str) -> str:
    maps = {
        "software engineer": "Learn python, DSA, Web Dev, Github, Projects.",
        "data science": "Master Python, Pandas, ML, and real-world datasets",
        "graphic designer": "Learn Figma, Photoshop, UI?UX, Portfolio.",
        "AI": "Study python, Deep Learning, Transformers, and AI tools."
    }
    return maps.get(field.lower(), "No roadmap found for that field.")