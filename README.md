# ScamShield — Fake Scholarship & Internship Scam Detector

Phase 1 implementation (from PRD) using:
- Backend: Django + DRF + JWT
- Frontend: React (Vite)

## Phase 1 Implemented
- URL/Text scanning endpoint with trust score and verdict
- User auth (register/login/logout + profile)
- Scan history + bookmark
- Community reports + voting + search
- Educational content API
- Responsive frontend pages for scanner, auth, history, reports, education

## Run Locally
### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Backend API base: `http://localhost:8000/api/v1`
Frontend: `http://localhost:5173`
