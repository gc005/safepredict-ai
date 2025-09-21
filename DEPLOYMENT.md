# 🚀 SafePredict Deployment Guide

This guide will help you deploy SafePredict to various platforms.

## 📋 Prerequisites

- Git installed on your system
- GitHub account
- Python 3.10+ (for local development)

## 🌐 GitHub Pages Deployment (Static Demo)

### Step 1: Create GitHub Repository

1. Go to [GitHub](https://github.com) and create a new repository
2. Name it `safepredict` (or your preferred name)
3. Make it public for GitHub Pages
4. Don't initialize with README (we already have one)

### Step 2: Push Your Code

```bash
# Initialize git repository
git init

# Add all files
git add .

# Commit your changes
git commit -m "Initial commit: SafePredict AI-driven vulnerability assessment"

# Add your GitHub repository as remote
git remote add origin https://github.com/YOUR_USERNAME/safepredict.git

# Push to GitHub
git push -u origin main
```

### Step 3: Enable GitHub Pages

1. Go to your repository on GitHub
2. Click on **Settings** tab
3. Scroll down to **Pages** section
4. Under **Source**, select **GitHub Actions**
5. The deployment will start automatically

### Step 4: Update Repository URLs

After pushing, update these files with your actual GitHub username:

1. **README.md**: Replace `yourusername` with your GitHub username
2. **.github/workflows/deploy.yml**: Update the GitHub Pages URL

## ☁️ Cloud Deployment (Full Functionality)

### Heroku Deployment

#### Step 1: Install Heroku CLI
```bash
# Download from https://devcenter.heroku.com/articles/heroku-cli
# Or use package manager
npm install -g heroku
```

#### Step 2: Create Heroku App
```bash
# Login to Heroku
heroku login

# Create new app
heroku create safepredict-yourname

# Add environment variables
heroku config:set VIRUSTOTAL_API_KEY="your-api-key"
```

#### Step 3: Create Procfile
```bash
echo "web: uvicorn main:app --host 0.0.0.0 --port \$PORT" > Procfile
```

#### Step 4: Deploy
```bash
git add .
git commit -m "Deploy to Heroku"
git push heroku main
```

### Railway Deployment

#### Step 1: Install Railway CLI
```bash
npm install -g @railway/cli
```

#### Step 2: Deploy
```bash
# Login to Railway
railway login

# Initialize project
railway init

# Set environment variables
railway variables set VIRUSTOTAL_API_KEY="your-api-key"

# Deploy
railway up
```

### Render Deployment

#### Step 1: Connect Repository
1. Go to [Render](https://render.com)
2. Connect your GitHub account
3. Select your SafePredict repository

#### Step 2: Configure Service
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- **Environment Variables**: Add `VIRUSTOTAL_API_KEY`

#### Step 3: Deploy
Click **Deploy** and wait for the deployment to complete.

## 🔧 Environment Variables

For production deployment, set these environment variables:

```bash
VIRUSTOTAL_API_KEY=your-virustotal-api-key
DEBUG=False
```

## 📊 Monitoring and Logs

### Heroku
```bash
# View logs
heroku logs --tail

# Scale dynos
heroku ps:scale web=1
```

### Railway
```bash
# View logs
railway logs

# Open dashboard
railway open
```

## 🔒 Security Considerations

1. **API Keys**: Never commit API keys to version control
2. **Environment Variables**: Use platform-specific environment variable systems
3. **HTTPS**: Ensure your deployment uses HTTPS
4. **Rate Limiting**: Consider implementing rate limiting for production use

## 🐛 Troubleshooting

### Common Issues

1. **Port Binding**: Ensure your app binds to `0.0.0.0` and uses `$PORT`
2. **Dependencies**: Make sure all dependencies are in `requirements.txt`
3. **Static Files**: For GitHub Pages, static files are served from `/docs` folder
4. **API Limits**: VirusTotal has rate limits, consider implementing caching

### Debug Commands

```bash
# Check if app starts locally
python main.py

# Test API endpoints
curl http://localhost:8000/api/health

# Check dependencies
pip list
```

## 📈 Performance Optimization

1. **Caching**: Implement Redis for caching VirusTotal results
2. **CDN**: Use a CDN for static assets
3. **Database**: Consider adding a database for storing analysis history
4. **Load Balancing**: Use multiple instances for high traffic

## 🔄 Continuous Deployment

The GitHub Actions workflow automatically deploys to GitHub Pages on every push to the main branch. For cloud deployments, configure automatic deployment in your platform's dashboard.

## 📞 Support

If you encounter issues during deployment:

1. Check the platform's documentation
2. Review the logs for error messages
3. Ensure all environment variables are set correctly
4. Verify that your API keys are valid

---

**Happy Deploying! 🚀**
