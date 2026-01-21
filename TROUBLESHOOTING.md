# Troubleshooting Guide

## Issue: "I'm having trouble connecting to the server"

**Problem:** macOS uses port 5000 for AirPlay/AirTunes by default.

**Solution:** We've changed the backend to port **5001**.

### Steps to fix:

1. **Kill all running servers:**
   ```bash
   killall -9 Python node
   ```

2. **Clear browser cache** (Important!):
   - Chrome/Edge: Cmd+Shift+Delete → Clear cached images and files
   - Safari: Cmd+Option+E
   - Or just hard refresh: **Cmd+Shift+R**

3. **Restart servers:**
   ```bash
   cd /Users/emekeobuseh/csagent-jobber
   ./start.sh
   ```

4. **Verify backend is working:**
   ```bash
   curl http://localhost:5001/api/welcome
   ```

   Should return:
   ```json
   {
     "message": "Hi! I'm Jobber Bot...",
     "options": [...]
   }
   ```

5. **Open frontend with hard refresh:**
   - Go to: http://localhost:3000
   - Press **Cmd+Shift+R** to force reload
   - Or open in Incognito/Private window

---

## Issue: Logo not showing

**Cause:** Browser cache holding old version.

**Solution:**

1. **Hard refresh browser:** Cmd+Shift+R

2. **Check logo exists:**
   ```bash
   curl -I http://localhost:3000/logo.png
   ```

   Should show: `HTTP/1.1 200 OK`

3. **Check browser console** (F12 → Console tab):
   - Look for 404 errors
   - Look for CORS errors

4. **Verify file exists:**
   ```bash
   ls -l frontend/public/logo.png
   ```

---

## Issue: Frontend can't connect to backend

**Check:**

1. **Backend is running on port 5001:**
   ```bash
   lsof -i :5001
   ```

2. **Frontend has correct API URL:**
   ```bash
   cat frontend/.env.local
   ```

   Should show: `NEXT_PUBLIC_API_URL=http://localhost:5001`

3. **Restart Next.js** (it may not pick up .env changes):
   ```bash
   cd frontend
   rm -rf .next
   npm run dev
   ```

---

## Quick Test Checklist

Run these commands to verify everything:

```bash
# 1. Backend responding?
curl http://localhost:5001/api/welcome

# 2. Frontend responding?
curl http://localhost:3000

# 3. Logo accessible?
curl -I http://localhost:3000/logo.png

# 4. Servers running?
lsof -i :5001 -i :3000 | grep LISTEN

# 5. Run automated tests
./test_all.sh
```

---

## Still not working?

1. **Check the logs:**
   ```bash
   tail -f backend.log
   tail -f frontend.log
   ```

2. **Restart everything from scratch:**
   ```bash
   # Kill everything
   killall -9 Python node

   # Clean build
   cd frontend
   rm -rf .next node_modules
   npm install
   cd ..

   # Restart
   ./start.sh
   ```

3. **Open browser console (F12):**
   - Look for red errors
   - Check Network tab for failed requests
   - Share the error message

---

## Common Errors and Fixes

| Error | Fix |
|-------|-----|
| `403 Forbidden` on port 5000 | Port conflict with AirPlay. Use port 5001 |
| `ECONNREFUSED` | Backend not running. Run `./start.sh` |
| `CORS error` | Backend CORS is enabled. Clear cache |
| `404 on /logo.png` | File missing. Check `frontend/public/logo.png` exists |
| Blank screen | Check browser console for errors |

---

## Need Help?

Share these details:

1. Output of: `curl http://localhost:5001/api/welcome`
2. Output of: `lsof -i :5001 -i :3000`
3. Browser console errors (F12 → Console)
4. Output of: `./test_all.sh`
