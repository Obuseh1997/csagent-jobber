# Jobber Support Chatbot

A button-driven support chatbot demo for Jobber, built with Flask and Next.js.

## Project Structure

```
csagent-jobber/
├── backend/           # Flask API
│   ├── app.py        # Main Flask application
│   ├── data/
│   │   └── conversation_tree.json  # Q&A content
│   ├── test_api.py   # Automated backend tests
│   └── requirements.txt
├── frontend/          # Next.js UI
│   ├── app/
│   │   ├── page.tsx  # Main chat component
│   │   ├── page.module.css  # Jobber-styled CSS
│   │   └── globals.css
│   └── public/
│       └── logo.png  # Jobber logo
├── start.sh           # Quick start script
└── test_all.sh        # Comprehensive test suite
```

## Quick Start

### 1. Install Dependencies

**Backend:**
```bash
pip install -r backend/requirements.txt
```

**Frontend:**
```bash
cd frontend
npm install
```

### 2. Start Servers

**Option A: Use the start script (easiest)**
```bash
./start.sh
```

**Option B: Start manually**

Terminal 1 - Backend:
```bash
cd backend
python3 app.py
```

Terminal 2 - Frontend:
```bash
cd frontend
npm run dev
```

### 3. Open in Browser

Visit: **http://localhost:3000**

## Testing

### Run All Tests
```bash
./test_all.sh
```

### Backend Tests Only
```bash
cd backend
python3 test_api.py
```

## Features

- **2 main categories:** Quotes & Work, Scheduling
- **6 answer paths:** Detailed help for common Jobber tasks
- **Real Jobber links:** Direct links to official help articles
- **Mobile-friendly:** Responsive design matching Jobber's UI
- **Zero token cost:** Pure button navigation (no LLM calls)

## API Endpoints

- `GET /api/welcome` - Welcome message + category buttons
- `GET /api/category/<id>` - Subcategory options
- `GET /api/answer/<id>` - Final answer with help link

## Deployment

### Backend → PythonAnywhere

1. Create free account at [pythonanywhere.com](https://www.pythonanywhere.com)
2. Upload `backend/` folder
3. Configure WSGI (see deployment guide in PLAN.md)
4. Note your URL: `yourusername.pythonanywhere.com`

### Frontend → Vercel

1. Push code to GitHub
2. Import project at [vercel.com](https://vercel.com)
3. Add environment variable:
   ```
   NEXT_PUBLIC_API_URL=https://yourusername.pythonanywhere.com
   ```
4. Deploy

## Troubleshooting

**"I'm having trouble connecting to the server"**
- Make sure backend is running on port 5000
- Check `backend.log` for errors
- Test API directly: `curl http://localhost:5000/api/welcome`

**Logo not showing**
- Verify `frontend/public/logo.png` exists
- Check browser console for 404 errors
- Restart frontend server

**CORS errors**
- Backend has CORS enabled by default
- For production, update backend CORS settings if needed

## Design

Colors from Jobber brand:
- Primary green: `#7DB00E`
- Dark header: `#012939`
- Light background: `#F3F3F3`

UI matches Jobber Bot appearance (see `bot_appearance.png`)

## License

Demo project for interview purposes.
