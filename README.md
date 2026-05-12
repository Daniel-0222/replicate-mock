# Replicate.com Mock Site

A high-fidelity mock of [replicate.com](https://replicate.com) built with Flask for use in browser agent training, evaluation, and GUI automation testing.

## What This Is

This is a fully functional local web application that simulates the core features and UI of Replicate, an AI model marketplace. It provides realistic pages, data, and interactions that closely mirror the production site's layout, navigation patterns, and content structure.

## What Was Done

### Phase 1: Target Site Discovery & Initial Build
- Explored replicate.com using browser automation (Claude for Chrome MCP) to document the site structure, page layouts, navigation patterns, and visual design
- Identified key pages: Homepage, Explore, Collections, Model Detail (with Playground/API/Examples/README tabs), Creator Profiles, Pricing, and Search
- Built a Flask application with SQLAlchemy/SQLite backend reproducing all key pages
- Created realistic seed data: 8 creators, 23 AI models, 6 collections, 116+ predictions
- Implemented CSS styling closely matching replicate.com's design system (typography, colors, spacing, cards, badges)

### Phase 2: Local Verification
- Launched the local server and verified all routes return HTTP 200
- Confirmed basic smoke tests pass: homepage, search, model detail, collections, creator profiles

### Phase 3: Rollout Testing & Bug Fixes (2 rounds)
- **Round 1** tested core user flows via Chrome MCP browser automation:
  - Navigation: Homepage -> Explore -> Model detail (pass)
  - Search: typing queries and navigating to results (pass)
  - Tab switching: Playground/API/Examples/README (pass)
  - Collection browsing and model card clicks (pass)
- **Round 1 bugs fixed:**
  - Prediction inputs were generic for all models -> Made model-specific (audio inputs for Whisper, image inputs for SDXL, etc.)
  - README content too sparse -> Enriched with proper markdown (features, usage, code blocks)
  - Homepage "Popular models" section CSS rendering -> Fixed with inline styles to avoid compositing issues
- **Round 2** verified all fixes, confirmed no regressions across 20+ routes

### Phase 4: GitHub Upload
- Cleaned temporary files, generated .gitignore
- Pushed to GitHub repository

## Degree of Fidelity Achieved

### Visual Fidelity: ~85%
- Navigation bar with logo, search input, links matches real site layout
- Pink/orange gradient hero section on homepage
- Model detail pages with tabbed interface (Playground, API, Examples, README)
- Card-based layouts for model listings
- Badge system (Warm, Official, run count, pricing)
- Footer with theme toggle buttons
- Proper use of Replicate's color scheme and typography patterns

### Functional Fidelity: ~80%
- **Working search** across model names, descriptions, and categories
- **Model playground** with per-model input schemas (text prompts, dropdowns, file uploads, number inputs)
- **Prediction history** with model-specific inputs and varied statuses (Succeeded, Failed, Processing)
- **API documentation** pages with code snippets in multiple languages (Python, Node.js, HTTP)
- **Collections** with editorial content and categorized model listings
- **Creator profiles** with model listings and metadata
- **Pricing table** with hardware and cost information
- **Pagination** support on model lists

### Data Fidelity: ~85%
- 23 real AI models (FLUX, Stable Diffusion, LLaMA, Whisper, Mistral, etc.)
- Accurate run counts, pricing, hardware specs
- Realistic model input schemas matching actual model parameters
- Proper model categorization (text-to-image, text-to-text, audio, video, image processing)
- READMEs with formatted markdown including features, usage examples, and API documentation

### What's NOT Simulated
- Actual model inference (predictions return mock data)
- User authentication (sign-in UI exists but is non-functional)
- Real-time features (webhooks, streaming)
- Payment processing
- Model training/fine-tuning workflows
- Dark mode (buttons exist but no JS implementation)

## Tech Stack

- **Backend:** Python Flask + SQLAlchemy
- **Database:** SQLite (auto-seeded on first run)
- **Frontend:** Jinja2 templates + vanilla CSS + vanilla JS
- **No external dependencies** beyond Flask and Flask-SQLAlchemy

## Running Locally

```bash
pip install flask flask-sqlalchemy
python app.py
```

The server starts at `http://localhost:5000`. The database is automatically created and seeded on first run.

## Key Routes

| Route | Description |
|-------|-------------|
| `/` | Homepage with hero and popular models |
| `/explore` | Explore page with featured model and collections |
| `/collections/<slug>` | Collection detail with model list |
| `/<creator>/<model>` | Model detail (Playground tab) |
| `/<creator>/<model>/api` | Model API documentation |
| `/<creator>/<model>/examples` | Prediction history |
| `/<creator>` | Creator profile with model list |
| `/pricing` | Pricing information |
| `/search?q=<query>` | Search results |

## Hidden Environment Support Routes

For browser agent testing frameworks:

| Route | Method | Description |
|-------|--------|-------------|
| `/env/state` | GET | Returns full database state as JSON |
| `/env/reset` | POST | Resets database to seed state |
| `/env/login` | POST | Mock login endpoint |
| `/env/predict` | POST | Create a mock prediction |

## Project Structure

```
replicate-mock/
├── app.py                  # Flask application with all routes
├── models.py               # SQLAlchemy models (Creator, Model, Collection, Prediction, Version)
├── seed_data.py            # Database seeding (8 creators, 23 models, 6 collections, 116+ predictions)
├── env_support.py          # Hidden environment support routes for testing
├── requirements.txt        # Python dependencies
├── .gitignore
├── static/
│   ├── css/style.css       # Full stylesheet (~1700 lines) mimicking replicate.com
│   └── js/main.js          # Interactive features (tabs, search, code copy)
└── templates/
    ├── base.html           # Base template with nav + footer
    ├── index.html          # Homepage
    ├── explore.html        # Explore page
    ├── collections.html    # Collections list
    ├── collection.html     # Collection detail
    ├── model.html          # Model detail (all tabs)
    ├── creator.html        # Creator profile
    ├── pricing.html        # Pricing page
    └── search.html         # Search results
```
