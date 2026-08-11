"""
Portfolio website for Rajia Sultana Akandh Jisa
------------------------------------------------
A small Flask app that renders a one-page portfolio.

Run it with:
    pip install -r requirements.txt
    python app.py

Then open http://127.0.0.1:5000 in your browser.

All the editable content lives in the PROFILE dictionary below —
change the text there any time without touching the HTML/CSS.
"""

from flask import Flask, render_template

app = Flask(__name__)

PROFILE = {
    "name": "Rajia Sultana Akandh Jisa",
    "role": "Geography & Environmental Studies",
    "university": "Rajshahi University",
    "coordinates": "N 24.3745° · E 88.6042°",
    "location": "Rajshahi, Bangladesh",
    "tagline": (
        "Undergraduate researcher mapping the ground between climate "
        "science, justice, and people — headed toward graduate study "
        "abroad on a fully-funded scholarship."
    ),
    "about": (
        "I'm an undergraduate student of Geography and Environmental "
        "Studies at Rajshahi University, drawn to the questions that sit "
        "at the intersection of climate change, vulnerability, and "
        "justice. My work leans on GIS and remote sensing tools to turn "
        "spatial data into something that can actually inform policy and "
        "adaptation. I haven't led a research project of my own yet — "
        "that's the next benchmark — but I'm building toward it through "
        "volunteer research work, coursework, and self-study."
    ),
    "objective": (
        "Pursue higher studies abroad on a renowned scholarship, and grow "
        "into a researcher who works across climate resilience, "
        "vulnerability & adaptation, and environmental justice."
    ),
    "education": [
        {
            "degree": "B.Sc. (Undergraduate), Geography & Environmental Studies",
            "place": "Rajshahi University",
            "period": "In progress",
        }
    ],
    "experience": [
        {
            "title": "Research Volunteer",
            "org": "World Linkup — Rajshahi Region (under the UN)",
            "period": "Ongoing",
            "desc": (
                "Contributing as a research volunteer with World Linkup's "
                "Rajshahi Region chapter, supporting research and outreach "
                "work carried out under the United Nations."
            ),
        }
    ],
    "research_interests": [
        ("SDGs", "Sustainable Development Goals as a framework for action."),
        ("Climate Resilience", "Building capacity to withstand climate shocks."),
        ("Vulnerability & Adaptation", "Who is exposed, and how they adapt."),
        ("Climate Justice", "Equity in who causes and who bears climate harm."),
        ("Feminism & Environment", "Gender lenses on environmental change."),
        ("Green Skill & Green Economy", "Skills and markets for a low-carbon future."),
    ],
    "technical_skills": [
        ("ArcGIS", "proficient"),
        ("QGIS", "proficient"),
        ("MS Office", "proficient"),
        ("SPSS", "basic"),
        ("Google Earth Engine", "basic"),
        ("Python", "basic"),
    ],
    "languages": [
        ("Bangla", "native"),
        ("English", "fluent"),
        ("Korean", "beginner"),
    ],
    "soft_skills": [
        "Communication",
        "Teamwork",
        "Problem solving",
        "Quick learner",
    ],
    "hobbies": ["Photography", "Travelling", "Cycling"],
    # Fill these in with real links before publishing —
    # left as placeholders on purpose.
    "contact": {
        "email": "your.email@example.com",
        "linkedin": "https://linkedin.com/in/your-handle",
        "location": "Rajshahi, Bangladesh",
    },
}


@app.route("/")
def home():
    return render_template("index.html", p=PROFILE)


if __name__ == "__main__":
    app.run(debug=True)
