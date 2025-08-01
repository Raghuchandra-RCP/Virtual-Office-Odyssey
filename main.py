from flask import Flask, render_template, request, jsonify
import json
import random
from datetime import datetime
from pymongo import MongoClient

url = "mongodb+srv://sayimpuraghuchandraprasad:rcp123@cluster0.ly25m.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
client = MongoClient(url)
db = client['Office']
departments = db['Departments']
collection = db['messages']
app = Flask(__name__)
departments.delete_many({})

departments.insert_many([
    {
        "id": "hr",
        "name": "Human Resources",
        "location": "Floor 1, North Wing",
        "icon": "fa-users",
        "color_class": "hr-icon",
        "team": [
            {"name": "Lavanya Yelurupati", "role": "HR Director", "bio": "10+ years in HR"},
            {"name": "Rishabh Chouhan", "role": "Recruitment Specialist", "bio": "Expert in tech recruitment"},
            {"name": "Srikant Deshpande", "role": "Benefits Coordinator", "bio": "Ensuring employee wellness"}
        ],
        "achievements": ["Best Workplace 2023", "100% Employee Retention"]
    },
    {
        "id": "tech",
        "name": "Technology & Engineering",
        "location": "Floor 2, Innovation Hub",
        "icon": "fa-code",
        "color_class": "tech-icon",
        "team": [
            {"name": "Siva Komperla", "role": "CTO", "bio": "AI enthusiast"},
            {"name": "Tharun chin", "role": "Lead Developer", "bio": "Full-stack expert"},
            {"name": "Sivakumar Rajan", "role": "DevOps Engineer", "bio": "Cloud infra specialist"},
            {"name": "Pooja Hegde", "role": "UX Designer", "bio": "Design thinker"}
        ],
        "achievements": ["Product Innovation Award", "100% Uptime"]
    },
    {
        "id": "sales",
        "name": "Sales & Business Development",
        "location": "Floor 3, Client Relations",
        "icon": "fa-chart-line",
        "color_class": "sales-icon",
        "team": [
            {"name": "Sonu", "role": "Sales Director", "bio": "Exceeds targets"},
            {"name": "Ramya Rams", "role": "Account Manager", "bio": "Great communicator"},
            {"name": "Kavya Kavs", "role": "Business Development", "bio": "Expanding markets"}
        ],
        "achievements": ["Sales Excellence Award", "200% Growth"]
    },
    {
        "id": "marketing",
        "name": "Marketing & Communications",
        "location": "Floor 4, Creative Studio",
        "icon": "fa-bullhorn",
        "color_class": "marketing-icon",
        "team": [
            {"name": "Anirban Chakraboty", "role": "Marketing Director", "bio": "Brand builder"},
            {"name": "Virat", "role": "Content Creator", "bio": "Storyteller"},
            {"name": "Nina Singh", "role": "Social Media Manager", "bio": "Engaging content"}
        ],
        "achievements": ["Social Media Excellence", "Brand Recognition"]
    }
])

print("Departments seeded successfully.")


# Virtual Office Odyssey Data
VIRTUAL_OFFICE_DATA = {
    "company_name": "Virtual Office Odyssey",
    "culture": {
        "values": [
            {"title": "Innovation", "description": "Pushing boundaries and embracing new ideas"},
            {"title": "Collaboration", "description": "Working together to achieve greatness"},
            {"title": "Integrity", "description": "Honest, transparent, and ethical in all we do"},
            {"title": "Excellence", "description": "Striving for the highest quality in everything"}
        ],
        "videos": [
            {"title": "Team Hackathon 2024", "url": "https://www.youtube.com/watch?v=Usdmuwjqqxg", "description": "48-hour innovation sprint"},
            {"title": "CSR Initiative: Tech for Good", "url": "https://www.youtube.com/watch?v=1hQbG4eUFRU", "description": "Supporting local communities"},
            {"title": "Annual Retreat Highlights", "url": "https://www.youtube.com/watch?v=moJwkP_WsgY", "description": "Building connections"}
        ],
        "testimonials": [
            {"name": "CEO Bhaskar Vadlamani", "quote": "Our culture is our competitive advantage", "role": "Chief Executive Officer"},
            {"name": "Siva Komperla", "quote": "Innovation happens when diverse minds collaborate", "role": "CTO"},
            {"name": "Lavanya Yelurupati", "quote": "Every voice matters in our inclusive environment", "role": "HR Coordinator"}
        ]
    },
    "projects": [
        {
            "id": 1,
            "name": "AI-Powered Analytics Platform",
            "description": "Revolutionary data analytics solution",
            "metrics": {"users": "50K+", "accuracy": "99.2%", "revenue": "$2M"},
            "video": "analytics_platform.mp4",
            "launch_date": "2024-01-15",
            "awards": ["Best AI Product 2024", "Innovation Excellence"]
        },
        {
            "id": 2,
            "name": "Global E-commerce Solution",
            "description": "Multi-platform e-commerce integration",
            "metrics": {"transactions": "1M+", "countries": "25", "revenue": "$5M"},
            "video": "ecommerce_solution.mp4",
            "launch_date": "2023-11-20",
            "awards": ["E-commerce Innovation Award"]
        },
        {
            "id": 3,
            "name": "Healthcare Management System",
            "description": "Comprehensive healthcare platform",
            "metrics": {"hospitals": "100+", "patients": "500K+", "efficiency": "40%"},
            "video": "healthcare_system.mp4",
            "launch_date": "2023-08-10",
            "awards": ["Healthcare Technology Excellence"]
        }
    ],
    "clients": [
        {
            "name": "TechCorp Global",
            "logo": "techcorp.png",
            "industry": "Technology",
            "case_study": "Implemented AI-driven customer service platform, resulting in 60% faster response times",
            "testimonial": "Virtual Office Odyssey transformed our digital infrastructure completely.",
            "contact": "John Smith, CTO"
        },
        {
            "name": "HealthFirst Medical",
            "logo": "healthfirst.png",
            "industry": "Healthcare",
            "case_study": "Developed patient management system serving 50+ hospitals nationwide",
            "testimonial": "Their healthcare solutions are game-changing for patient care.",
            "contact": "Dr. Emily Chen, CIO"
        },
        {
            "name": "GreenEnergy Solutions",
            "logo": "greenenergy.png",
            "industry": "Energy",
            "case_study": "Built IoT monitoring system for renewable energy plants",
            "testimonial": "Innovation and sustainability perfectly combined.",
            "contact": "Maria Garcia, Operations Director"
        }
    ],
   
}


@app.route('/')
def virtual_lobby():
    return render_template('virtual_lobby.html', office_data=VIRTUAL_OFFICE_DATA)

@app.route('/office-map')
def office_map():
    
    departments_data = {}
    for dept in departments.find({}, {"_id": 0}):
        departments_data[dept["id"]] = dept

    office_data = {
        "company_name": "Totaljobs",
        "departments": departments_data
    }

    return render_template('office_map.html', office_data=office_data)



@app.route('/culture-hall')
def culture_hall():
    return render_template('culture_hall.html', office_data=VIRTUAL_OFFICE_DATA)

@app.route('/project-gallery')
def project_gallery():
    return render_template('project_gallery.html', office_data=VIRTUAL_OFFICE_DATA)

@app.route('/client-pavilion')
def client_pavilion():
    return render_template('client_pavilion.html', office_data=VIRTUAL_OFFICE_DATA)

@app.route('/live-interaction', methods=['GET', 'POST'])
def live_interaction():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        platform = request.form.get('platform')
        session_type = request.form.get('session_type')
        datetime_pref = request.form.get('datetime')
        notes = request.form.get('notes')

        session_data = {
            "name": name,
            "email": email,
            "platform": platform,
            "session_type": session_type,
            "preferred_datetime": datetime_pref,
            "notes": notes,
            "submitted_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }

        try:
            collection.insert_one(session_data)
            message = "Session scheduled successfully!"
        except Exception as e:
            message = f"Error scheduling session: {str(e)}"
        return render_template('live_interaction.html', office_data=VIRTUAL_OFFICE_DATA, message=message)

    return render_template('live_interaction.html', office_data=VIRTUAL_OFFICE_DATA)


@app.route('/gamified-exploration')
def gamified_exploration():
    office_data = {
        "company_name": "NexTurn",
        "easter_eggs": [
            {"id": 1, "location": "Reception", "hint": "Where guests check in", "points": 100},
            {"id": 2, "location": "Cafeteria", "hint": "Find the food vibes", "points": 80},
            {"id": 3, "location": "HR Desk", "hint": "Where employees find guidance", "points": 90}
        ]
    }
    return render_template("gamified_exploration.html", office_data=office_data)



if __name__ == "__main__":
    app.run(debug=True)