# Simple Deployment Guide

## Backend → PythonAnywhere (5 min)

### Step 1: Sign up
Go to https://www.pythonanywhere.com (free account)

### Step 2: Upload files
Go to **Files** tab:

1. Create directory: `/home/yourusername/mysite`
2. **Upload these 3 files** (click "Upload a file"):
   - `app.py` (from `/Users/emekeobuseh/csagent-jobber/backend/app.py`)
   - `conversation_tree.json` (from `/Users/emekeobuseh/csagent-jobber/backend/data/conversation_tree.json`)
   - `requirements.txt` (from `/Users/emekeobuseh/csagent-jobber/backend/requirements.txt`)

All 3 files should be in the same folder: `/home/yourusername/mysite/`

### Step 3: Install packages
Go to **Consoles** tab → Start a **Bash console**:
```bash
pip3 install --user flask flask-cors
```

### Step 4: Create web app
Go to **Web** tab:
1. Click "Add a new web app"
2. Choose "Flask"
3. Python version: **3.10**
4. Path: `/home/yourusername/mysite/app.py`

### Step 5: Fix the data path
Click **WSGI configuration file** (blue link), find this section:
```python
from app import app as application
```

Replace the ENTIRE file with:
```python
import sys
path = '/home/yourusername/mysite'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
```

**Important:** Replace `yourusername` with your actual PythonAnywhere username!

### Step 6: Reload
- Click green **Reload** button
- Test: Open `https://yourusername.pythonanywhere.com/api/welcome`
- You should see JSON with a welcome message

---

## Frontend → Vercel (3 min)

### Step 1: Push to GitHub
```bash
cd /Users/emekeobuseh/csagent-jobber
git init
git add .
git commit -m "Jobber support chatbot"
gh repo create csagent-jobber --public --source=. --push
```

(If you don't have `gh` CLI: create repo manually on GitHub and push)

### Step 2: Deploy to Vercel
1. Go to https://vercel.com (sign up with GitHub)
2. Click **"Import Project"**
3. Select your `csagent-jobber` repo
4. **Root Directory:** `frontend`
5. **Add Environment Variable:**
   - Name: `NEXT_PUBLIC_API_URL`
   - Value: `https://yourusername.pythonanywhere.com` (your actual URL!)
6. Click **Deploy**

### Step 3: Done!
Your URL: `https://csagent-jobber-yourusername.vercel.app`

Share this URL in your LinkedIn message!

---

## Troubleshooting

**Backend not working?**
- Check Files tab: All 3 files in `/home/yourusername/mysite/`?
- Check Web tab: Click "Error log" to see what's wrong
- Common issue: Path in WSGI file doesn't match your username

**Frontend not connecting?**
- Check Vercel environment variable has correct backend URL
- Redeploy after adding the variable
