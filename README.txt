AI Resume Analyzer — Background Update
==========================================

This update adds the futuristic AI circuit background to all pages that use
templates/base.html and static/style.css.

Files:
- static/style.css          -> updated global background styling
- static/ai-background.png  -> new background image
- templates/base.html      -> original template
- templates/dashboard.html -> original template
- templates/history.html   -> original template
- templates/login.html     -> original template
- templates/signup.html    -> original template

Installation:
1. Copy static/ai-background.png into your existing Flask project's static/ folder.
2. Replace your existing static/style.css with the included style.css.
3. Keep your existing HTML templates; no functional Flask changes are required.
4. Restart Flask and refresh the browser with Ctrl+F5.

The background is applied globally through body in style.css, so dashboard,
history, login, and signup all use the same AI visual background.
