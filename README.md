# 🧪 Scentient

> **You, distilled.** — AI-powered personalized fragrance blending.

Scentient creates a one-of-a-kind fragrance personalized to *you* — not by picking from a menu, but by answering a few questions about your personality, moods, likes, and dislikes. An AI profiles your traits and personas, formulates a custom scent blend, and a connected mixer dispenses it on the spot. No two bottles are the same.

## Repository Structure

```
scentient/
├── mobile-app/       # Cross-platform React Native app (quiz, dashboard, mixer control)
├── backend/          # FastAPI cloud API (auth, profiles, quiz, blend generation)
├── ai-engine/        # Python AI profiling & scent formulation engine
└── design/           # Brand identity, UI/UX specs, design assets
```

## Project Modules

### 📱 Mobile App (`mobile-app/`)
React Native app featuring:
- Personality quiz with 5 sections (Big Five, Mood, Scent Preferences, Lifestyle Context, Profile)
- Blend reveal screen with 3-tier note breakdown
- Dashboard showing current and past blends
- Bluetooth LE / WiFi connection to Scentient Studio mixer
- Premium subscription management

### ☁️ Backend API (`backend/`)
FastAPI-based cloud API with:
- **Auth**: JWT-based signup, login, token refresh (bcrypt hashing)
- **Quiz**: Ingests quiz responses, calls AI engine for blend generation
- **Dual-Blend Support**: Generates Eastern + Western tradition blends
- **Blends**: CRUD with ratings, favorites, history
- **Orders**: Scent capsule purchases and subscriptions
- **Admin**: Dashboard metrics and mood analytics
- **Docker**: Containerized with docker-compose
- **Docs**: Swagger at `/docs`, ReDoc at `/redoc`

### 🧬 AI Engine (`ai-engine/`)
Python personality profiling and scent formulation engine:
- **profiler.py**: Maps Big Five + mood to personality vector
- **formulator.py**: Generates blend recipes (single or dual tradition)
- **diversity.py**: Ensures every blend is unique
- **feedback.py**: Learns from ratings to improve recommendations
- **scent_data.py**: Comprehensive note database with personality affinities

### 🎨 Design (`design/`)
Brand identity and UX specifications:
- Brand guidelines, color palette, typography
- App UI/UX spec with screen flows and component specs
- Scentient Studio mixer hardware design
- Eastern & Western visual themes for dual-blend experience

## Quick Start

### Backend API
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
# Visit http://localhost:8000/docs for Swagger UI
```

### AI Engine (development)
```python
import sys
sys.path.insert(0, '/path/to/ai-engine')
from ai_engine import profile_user, formulate, formulate_dual
```

## Tech Stack

| Component | Technology |
|-----------|-----------|
| **Backend API** | FastAPI (Python 3.12), SQLAlchemy, SQLite |
| **AI Engine** | Python (dataclasses), NumPy, random-weighted selection |
| **Mobile App** | React Native (TypeScript) |
| **Auth** | JWT (python-jose), bcrypt |
| **Containerization** | Docker, docker-compose |
| **Design** | Figma, SVG, PNG mockups |

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/v1/auth/signup` | Register new user |
| POST | `/api/v1/auth/login` | Login with email/password |
| POST | `/api/v1/auth/refresh` | Refresh JWT token |
| GET | `/api/v1/auth/me` | Current user profile |
| PATCH | `/api/v1/users/me` | Update profile |
| POST | `/api/v1/quiz/submit` | Submit quiz → get blend(s) |
| GET | `/api/v1/quiz/responses` | List quiz history |
| GET | `/api/v1/quiz/responses/{id}` | Get quiz + blend(s) |
| GET | `/api/v1/blends/` | List all blends |
| GET | `/api/v1/blends/favorites` | List favorited blends |
| GET | `/api/v1/blends/{id}` | Get blend detail |
| POST | `/api/v1/blends/{id}/rate` | Rate blend (1-5) |
| POST | `/api/v1/blends/{id}/favorite` | Toggle favorite |
| DELETE | `/api/v1/blends/{id}` | Delete blend |
| GET | `/api/v1/admin/dashboard` | Admin metrics |
| GET | `/health` | Health check |

## License

See `LICENSE` file in each module directory.
