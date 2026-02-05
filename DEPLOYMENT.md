# Deployment Instructions

## Deploy to Render

1. Create an account at [Render](https://render.com)
2. Click "New +" and select "Web Service"
3. Connect your GitHub/GitLab account and select this repository
4. Configure the build:
   - Environment: Python
   - Branch: main/master
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
5. Add Environment Variables:
   - `HONEY_POT_API_KEY`: your-desired-api-key
   - `GUVI_CALLBACK_URL`: https://hackathon.guvi.in/api/updateHoneyPotFinalResult (if needed)
6. Click "Create Web Service"

Your application will be deployed at a URL like `https://your-service-name.onrender.com`

## Deploy to Railway

1. Create an account at [Railway](https://railway.app)
2. Click "New Project" and select this repository
3. Choose "Deploy from GitHub"
4. Select this repository
5. Set the deploy stage:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
6. Add Environment Variables in the "Variables" tab:
   - `HONEY_POT_API_KEY`: your-desired-api-key
7. Deploy the project

Your application will be deployed at a railway.app URL.

## Deploy to Heroku

1. Create an account at [Heroku](https://heroku.com)
2. Install Heroku CLI
3. Login: `heroku login`
4. Create app: `heroku create your-app-name`
5. Set remote: `heroku git:remote -a your-app-name`
6. Add buildpack: `heroku buildpacks:set heroku/python`
7. Set config vars: `heroku config:set HONEY_POT_API_KEY=your-desired-api-key`
8. Deploy: `git push heroku main`

Your application will be deployed at `https://your-app-name.herokuapp.com`.

## API Key Information

The API key for authenticating requests to the `/api/honeypot` endpoint is:
- **API Key**: `sk-agentic-honey-pot-2026-final-key`
- **Header**: Send as `X-API-Key` or `Authorization: Bearer [api-key]`