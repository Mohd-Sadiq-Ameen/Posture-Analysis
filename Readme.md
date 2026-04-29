# 🧘 Posture & Health Coach – AI Posture Analysis App

## 🔍 What problem does this app solve?

Bad posture can cause neck pain, back pain, headaches, and long‑term health issues.  
Most people don’t realise their posture is wrong until it hurts.  
This app **analyses a single photo** and tells you exactly which postural deviations you have, what health risks they carry, and **what exercises to do** to fix them.

No expensive equipment, no gym visit – just your phone and a photo.

---

## ⚙️ How does it work? (simple explanation)

1. **You** upload a full‑body photo (standing straight, front view).  
2. The app uses **MediaPipe** (Google’s AI) to detect 33 body points – shoulders, hips, knees, ankles, etc.  
3. From those points it calculates angles, symmetry, foot rotation, head tilt, pelvic tilt – everything a physiotherapist would look at.  
4. A **rule engine** (written by us) checks your metrics against clinical thresholds and lists problems like:  
   - Forward head posture  
   - Rounded shoulders  
   - Knee valgus (knock knees)  
   - Foot pronation / supination  
5. Finally, it gives you **personalised exercises** (with sets, reps, and instructions) and a 12‑week improvement plan.

The whole analysis happens **locally on your computer** – your photo never leaves your device (privacy friendly).

---

## 🧰 Technologies & Libraries – why they are used

| Library | Version | Purpose |
|---------|---------|---------|
| **Flask** | 3.x | Backend web server – handles uploads and returns JSON results |
| **Flask‑CORS** | 4.x | Allows frontend (React) to talk to backend (different ports) |
| **MediaPipe** | 0.10.9 | Google’s pose detection – finds body landmarks in the photo |
| **OpenCV** | 4.8+ | Reads and processes the image (converts colours, resizes) |
| **NumPy** | 1.24+ | Calculates angles and distances between body points |
| **React (frontend)** | 18.x | Modern user interface – drag‑and‑drop image, live results |
| **Tailwind CSS** | – | Makes the UI look clean without custom CSS |

> **Why MediaPipe?** It’s lightweight, works without a GPU, and runs 100% on your machine – no cloud API costs and your privacy is protected.

---

## ✨ Features

- 📸 **Upload a photo** – drag & drop or click to select  
- 🧠 **Automatic pose detection** – works for most standing front‑view photos  
- 📊 **Detailed metrics** – alignment %, symmetry %, body angles (knee, spine, neck)  
- 🦶 **Rule‑based biomechanical analysis** – foot rotation, pelvic tilt, scapular imbalance, etc.  
- ⚠️ **Health risk assessment** – explains what could happen if posture is not corrected  
- 🏋️ **Exercise recommendations** – name, description, sets/reps, frequency  
- 📈 **12‑week improvement plan** – week‑by‑week progression  
- 👨‍🏫 **Coach marketplace (mock)** – list of posture specialists you can contact  

---

## 🚀 Setup Guide (for developers)

### Prerequisites
- **Python 3.10 or 3.11** (3.8–3.11 works, **do not use 3.12 or 3.13** – MediaPipe will fail)  
- **Node.js 16+** (for frontend)  
- **Git** (optional, to clone the repo)

---

### 1. Backend setup (Flask + MediaPipe)

```bash
# Move into the backend folder
cd backend

# (Recommended) Create a virtual environment
python3.10 -m venv venv
source venv/bin/activate          # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
python app.py


--------------------------
--------------------------

Frontend setup (React)
Open a new terminal.

bash
# Move into the frontend folder
cd frontend

# Install dependencies
npm install

# Start the development server
npm run 


------------------\-
--------------------
Test the app
Go to http://localhost:5173/analysis

Upload a full‑body photo (preferably standing, front view, fitted clothes)

Click “Analyze Posture”

Wait a few seconds – you’ll see alignment scores, detected issues, biomechanical conditions, and exercises.

Click “View Full Report” to see the detailed plan

------------------\-------------------\-------------------\--------
-------------------------------------------------------------------

Project Strucutre 

.
├── backend/
│   ├── models/
│   │   ├── posture.py         # MediaPipe pose detection + angle calculations
│   │   └── metrics.py         # BMI, WHR, WHtR, body fat estimation
│   ├── services/
│   │   ├── risk_assessment.py   # Health risk from posture metrics
│   │   ├── correction_service.py # Exercise recommendations & improvement plans
│   │   └── biomechanical_engine.py # IF‑ELSE rules (foot, knee, pelvic tilt, etc.)
│   ├── uploads/               # Temporary image storage
│   ├── app.py                 # Flask routes (API endpoints)
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── pages/             # Analysis, Results, BodyMetrics, Coaches
│   │   ├── services/          # API calls to backend
│   │   └── store/             # Zustand state management
│   └── package.json
└── README.md