from flask import Flask, render_template, request, redirect, url_for
from models import db, Lead, Campaign  # import models from models.py

appointments = []
patients = []
doctors = []

# 1️⃣ Create Flask app
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///marketing.db'
app.config['SECRET_KEY'] = 'secret'

# 2️⃣ Bind database
db.init_app(app)

# 3️⃣ Create tables at startup
with app.app_context():
    db.create_all()


@app.route("/add_patient", methods=["GET", "POST"])
def add_patient():
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]

        # Add patient to in-memory list
        patients.append({
            "name": name,
            "age": age
        })

        return redirect(url_for("home"))

    return render_template("add_patient.html")

@app.route('/')
def home():
    leads = Lead.query.all()
    campaigns = Campaign.query.all()
    return render_template(
        'home.html',
        leads=leads,
        campaigns=campaigns,
        patients=patients,
        doctors=doctors,
        appointments=appointments
    )

@app.route('/add-lead', methods=['GET', 'POST'])
def add_lead():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        new_lead = Lead(name=name, email=email)
        db.session.add(new_lead)
        db.session.commit()
        return redirect('/')
    return render_template('add_lead.html')

@app.route("/add-appointment", methods=["GET", "POST"])
def add_appointment():
    if request.method == "POST":
        patient_name = request.form["patient_name"]
        doctor_name = request.form["doctor_name"]
        date = request.form["date"]

        # Save to DB or list (example only)
        appointments.append({
            "patient_name": patient_name,
            "doctor_name": doctor_name,
            "date": date
        })

        return redirect(url_for("home"))

    return render_template("add_appointment.html")


@app.route("/add_doctor", methods=["GET", "POST"])
def add_doctor():
    if request.method == "POST":
        name = request.form["name"]
        specialty = request.form["specialty"]

        doctors.append({
            "name": name,
            "specialty": specialty
        })

        return redirect(url_for("home"))

    return render_template("add_doctor.html")


@app.route('/create-campaign', methods=['GET', 'POST'])
def create_campaign():
    if request.method == 'POST':
        title = request.form['title']
        message = request.form['message']
        new_campaign = Campaign(title=title, message=message)
        db.session.add(new_campaign)
        db.session.commit()
        return redirect('/')
    return render_template('campaign.html')

@app.route('/send/<int:campaign_id>')
def send_campaign(campaign_id):
    campaign = Campaign.query.get(campaign_id)
    leads = Lead.query.all()
    
    # Dummy email sender
    for lead in leads:
        print(f"📧 Sending to {lead.email}: {campaign.message}")

    return f"✅ Campaign '{campaign.title}' sent to all leads!"

if __name__ == "__main__":
    app.run(debug=True)
