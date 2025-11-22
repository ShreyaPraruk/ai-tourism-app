# Deployment Guide

This guide explains how to deploy the Multi-Agent Tourism System to get a working public link.

## Option 1: Streamlit Cloud (Recommended - Easiest)

1. **Push your code to GitHub** (already done ✅)

2. **Go to Streamlit Cloud**: https://streamlit.io/cloud

3. **Sign in with GitHub**

4. **Click "New app"**

5. **Select your repository**: `ShreyaPraruk/ai-tourism-app`

6. **Set the main file path**: `app.py`

7. **Click "Deploy"**

8. **Your app will be live at**: `https://your-app-name.streamlit.app`

## Option 2: Render.com

1. **Go to Render.com** and sign up/login

2. **Click "New +" → "Web Service"**

3. **Connect your GitHub repository**

4. **Configure**:
   - **Name**: ai-tourism-app
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`

5. **Deploy**

## Option 3: Heroku

1. **Install Heroku CLI**: https://devcenter.heroku.com/articles/heroku-cli

2. **Login to Heroku**:
   ```bash
   heroku login
   ```

3. **Create Heroku app**:
   ```bash
   heroku create ai-tourism-app
   ```

4. **Deploy**:
   ```bash
   git push heroku main
   ```

5. **Your app will be at**: `https://ai-tourism-app.herokuapp.com`

## Option 4: Railway.app

1. **Go to Railway.app** and sign up

2. **Click "New Project" → "Deploy from GitHub repo"**

3. **Select your repository**

4. **Railway will auto-detect and deploy**

## Testing Locally

Before deploying, test locally:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open: http://localhost:8501

