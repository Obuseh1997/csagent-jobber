# Jobber Support Chatbot - MVP Plan

## Goal
Build a button-driven support chatbot demonstrating AI-powered customer support for Jobber. Ready to share with hiring manager by Monday.

---

## Architecture

```
[User] → [Vercel - Next.js Frontend] → [PythonAnywhere - Flask API]
                ↑                              ↑
          Modern chat UI              Conversation tree data
          (always on, free)           (always on, free)
```

### How It Works
1. User sees buttons for top-level categories (Level 1)
2. User clicks → sees subcategory buttons (Level 2)
3. User clicks → gets answer + help link (Level 3)

---

## Tech Stack

| Component | Host | Why |
|-----------|------|-----|
| Frontend | Vercel (Next.js) | Modern UI, free, always-on |
| Backend | PythonAnywhere (Flask) | Free, always-on, Python |
| Data | JSON file on backend | Simple, no database |
| Styling | Match Jobber Bot UI | Reference: `bot_appearance.png` |

---

## Design Specs (from bot_appearance.png)

**Colors:**
- Primary green: `#7DB00E`
- Dark header/text: `#012939`
- Muted text: `#4D6974`
- Light background: `#F3F3F3`
- White: `#FFFFFF`

**UI Elements:**
- User messages: Green pill (`#7DB00E`), white text, right-aligned
- Bot messages: White/light gray card, left-aligned, subtle shadow
- Action buttons: Green pill buttons with white text
- Links: Green text (`#7DB00E`)
- Header: Dark background with bot name + avatar

**Typography:**
- Font: System font stack (`-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif`)
- Clean, readable sizing

---

## Conversation Tree (Based on Extracted Content)

**Level 1 - Categories (2)**
1. Quotes & Work
2. Scheduling

**Level 2 - Subcategories (3 each = 6 paths)**

| Quotes & Work | Scheduling |
|---------------|------------|
| Create a new quote | Navigate the schedule |
| Set up automations | Schedule views (day/week/month) |
| Convert quote to job | Find a time / book work |

**Level 3** - Short answer extracted from `content.md` + real help link from JSON files

---

## Project Structure

```
csagent-jobber/
├── backend/
│   ├── app.py                      # Flask API
│   ├── data/
│   │   └── conversation_tree.json  # Q&A content
│   └── requirements.txt            # flask, flask-cors
│
└── frontend/
    ├── app/
    │   ├── page.tsx                # Main chat page
    │   └── components/
    │       └── Chat.tsx            # Chat component
    ├── package.json
    └── next.config.js
```

---

## YOUR TASKS - Status

| Task | Status |
|------|--------|
| Extract help URLs | Done - `work_urls_extracted.json`, `schedule_urls_extracted.json` |
| Extract content | Done - `content.md` (Quotes, Automations, Schedule) |
| Extract colors | Done - `colors_jobber/figma-colors.json` |
| Bot UI reference | Done - `bot_appearance.png` |
| Jobber logo | **Pending** - please add `logo.png` or `logo.svg` |
| PythonAnywhere account | **Pending** |
| Vercel account | **Pending** |

---

## WHAT I'LL BUILD

1. **Flask API** (`backend/`)
   - `/api/categories` - returns Level 1 options
   - `/api/subcategories/<id>` - returns Level 2 options
   - `/api/answer/<id>` - returns answer + link
   - CORS configured for Vercel domain

2. **Next.js Chat UI** (`frontend/`)
   - Clean chat interface matching Jobber's look
   - Button chips for selections
   - Message bubbles for answers
   - Mobile responsive
   - Typing indicator animation

3. **Deployment configs**
   - PythonAnywhere WSGI setup
   - Vercel deployment config

---

## DEPLOYMENT STEPS (We'll do together)

### Deploy Backend to PythonAnywhere
1. Log into PythonAnywhere
2. Go to "Web" tab → "Add new web app"
3. Select Flask, Python 3.10
4. Upload backend files (or clone from git)
5. Update WSGI config
6. Note your URL: `yourusername.pythonanywhere.com`

### Deploy Frontend to Vercel
1. Push frontend to GitHub repo
2. Go to vercel.com → "Import Project"
3. Select repo, deploy
4. Add environment variable: `NEXT_PUBLIC_API_URL=https://yourusername.pythonanywhere.com`
5. Get your URL: `yourproject.vercel.app`

---

## Verification

- [ ] All 6 button paths return correct answers
- [ ] Links open real Jobber help articles
- [ ] Chat UI looks professional (matches Jobber style)
- [ ] Works on mobile
- [ ] No CORS errors in console
- [ ] Share Vercel URL with hiring manager

---

## Stretch Goals (if time)
- Add free-text input with Haiku classification
- Add "Was this helpful?" feedback buttons
- Add conversation reset button

---

## Timeline Target
- **Saturday**: Conversation tree + Flask backend
- **Sunday**: UI + deployment + polish
- **Monday**: Send to hiring manager
