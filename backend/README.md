# Scentient Backend API

Cloud API backend for Scentient — AI-powered personalized fragrance blending.

## Tech Stack

- **FastAPI** (Python 3.12) — async API framework
- **SQLAlchemy 2.0** — ORM with SQLite (dev) / PostgreSQL (prod)
- **JWT** (python-jose) — stateless authentication
- **bcrypt** (passlib) — password hashing
- **Docker** — containerized deployment

## Project Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI app entry point
│   ├── config.py             # App configuration (pydantic-settings)
│   ├── database.py           # DB engine, session, init
│   ├── dependencies.py       # Auth & permission dependencies
│   ├── models/               # SQLAlchemy ORM models
│   │   ├── user.py           # Users table
│   │   ├── quiz.py           # Quiz responses
│   │   ├── blend.py          # Blend recipes
│   │   ├── order.py          # Scent capsule orders
│   │   ├── device.py         # Mixer device pairing
│   │   └── subscription.py   # Premium subscriptions
│   ├── schemas/              # Pydantic request/response schemas
│   │   ├── user.py           # Auth & profile schemas
│   │   └── quiz.py           # Quiz & blend schemas
│   ├── routers/              # API route handlers
│   │   ├── auth.py           # Signup, login, token refresh
│   │   ├── users.py          # User profile CRUD
│   │   ├── quiz.py           # Quiz submission & blend generation
│   │   ├── blends.py         # Blend history, ratings, favorites
│   │   └── admin.py          # Admin dashboard
│   └── services/             # Business logic
│       ├── auth_service.py   # JWT & password hashing
│       └── profiling.py      # AI engine integration
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## API Endpoints

### Authentication (`/api/v1/auth`)
| Method | Path | Description |
|--------|------|-------------|
| POST | `/auth/signup` | Register a new account |
| POST | `/auth/login` | Login with email/password |
| POST | `/auth/refresh` | Refresh access token |
| GET | `/auth/me` | Get current user profile |

### Users (`/api/v1/users`)
| Method | Path | Description |
|--------|------|-------------|
| GET | `/users/me` | Get profile |
| PATCH | `/users/me` | Update profile |

### Quiz (`/api/v1/quiz`)
| Method | Path | Description |
|--------|------|-------------|
| POST | `/quiz/submit` | Submit quiz & get AI blend |
| GET | `/quiz/responses` | List quiz history |
| GET | `/quiz/responses/{id}` | Get quiz + blend details |

### Blends (`/api/v1/blends`)
| Method | Path | Description |
|--------|------|-------------|
| GET | `/blends/` | List all blends |
| GET | `/blends/favorites` | List favorited blends |
| GET | `/blends/{id}` | Get blend details |
| POST | `/blends/{id}/rate` | Rate a blend (1-5) |
| POST | `/blends/{id}/favorite` | Toggle favorite |
| DELETE | `/blends/{id}` | Delete a blend |

### Admin (`/api/v1/admin`)
| Method | Path | Description |
|--------|------|-------------|
| GET | `/admin/dashboard` | Dashboard metrics |

### System
| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check |
| GET | `/docs` | Swagger UI |
| GET | `/redoc` | ReDoc UI |

## Quick Start

### Run locally (development)

```bash
# Install dependencies
pip install -r requirements.txt

# Start the API
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Run with Docker

```bash
# Build and start
docker-compose up --build

# Or build manually
docker build -t scentient-api .
docker run -p 8000:8000 scentient-api
```

### API Documentation

Once running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## AI Engine Integration

The API integrates with the Scentient AI profiling engine located at `/home/team/shared/ai-engine/`. The profiling service:

1. Accepts quiz data as JSON from the mobile app
2. Constructs a `QuizResponse` object matching the engine's schema
3. Calls `profile_user()` to get personality profile
4. Calls `formulate()` to generate blend recipe
5. Stores the result in the database
6. Returns blend recipe as JSON to the client

When the AI engine module isn't available, the service falls back to a realistic mock generator for development.

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `sqlite:///./scentient.db` | Database connection string |
| `SECRET_KEY` | (dev default) | JWT signing secret |
| `ALGORITHM` | `HS256` | JWT algorithm |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `1440` | Access token TTL (24h) |
| `REFRESH_TOKEN_EXPIRE_DAYS` | `30` | Refresh token TTL |
| `STRIPE_SECRET_KEY` | `None` | Stripe API key (optional) |
| `DEBUG` | `false` | Enable debug mode |

## Mobile App Integration

The API is designed to work with the Scentient mobile app (React Native). The flow:

1. **Auth**: User signs up/logs in → gets JWT tokens
2. **Quiz**: User submits Big Five + mood + preferences
3. **Blend Generation**: API calls AI engine → returns personalized blend
4. **Blend History**: User can view/rate/favorite past blends
5. **Dispense**: User sends blend recipe to Scentient Studio mixer
6. **Subscription**: Premium users get unlimited profiling & advanced features

## Example: Creating a Blend

```bash
# 1. Sign up
curl -X POST http://localhost:8000/api/v1/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "securepass123"}'

# 2. Submit quiz (use the access_token from signup)
curl -X POST http://localhost:8000/api/v1/quiz/submit \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -d '{
    "big_five": {
      "openness": 8,
      "conscientiousness": 6,
      "extraversion": 7,
      "agreeableness": 5,
      "neuroticism": 4
    },
    "current_mood": "Happy",
    "scent_preferences": {
      "liked_scent_families": ["citrus", "floral"],
      "disliked_scent_families": ["musky"],
      "intensity_preference": "Moderate"
    },
    "lifestyle": {
      "age_group": "25-34",
      "primary_occasion": "Date Night",
      "season": "Spring",
      "fragrance_experience": "Intermediate"
    }
  }'
```

## Design Assets

Brand assets and design system details are maintained by the Product Designer:
- `/home/team/shared/design/BRAND_IDENTITY.md`
- `/home/team/shared/design/logo-full.svg`