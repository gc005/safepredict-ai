# 🛡️ SafePredict - AI-Driven Vulnerability Assessment and Risk Prediction

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Live-brightgreen)](https://yourusername.github.io/safepredict-ai)
[![Python](https://img.shields.io/badge/Python-3.10+-blue)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green)](https://fastapi.tiangolo.com)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

SafePredict is a comprehensive security assessment platform that leverages VirusTotal's threat intelligence database and AI-driven risk prediction algorithms to analyze URLs and files for security threats.

## 🌟 Features

- **🔍 URL Analysis**: Analyze URLs for malicious content, phishing attempts, and security threats
- **📁 File Analysis**: Upload and analyze files using SHA256 hash comparison with VirusTotal database
- **🤖 AI-Driven Risk Assessment**: Advanced risk scoring and confidence metrics
- **📊 Dynamic Charts**: Interactive visualizations of detection results and risk levels
- **⭐ Vendor Reputation Ranking**: Comprehensive ranking of antivirus vendors based on detection rates and accuracy
- **🔒 CWE/OWASP Recommendations**: Security framework mappings with actionable recommendations
- **📄 Report Export**: Generate comprehensive PDF and Excel reports
- **⚡ Real-time Dashboard**: Modern, responsive web interface with real-time updates

## 🚀 Live Demo

**🌐 [View Live Demo](https://yourusername.github.io/safepredict-ai)**

*Note: The live demo shows the project overview. For full functionality, run the application locally.*

## 🛠️ Technology Stack

- **Backend**: FastAPI (Python)
- **Frontend**: HTML5, Bootstrap 5, Chart.js
- **API Integration**: VirusTotal API v3
- **Report Generation**: ReportLab (PDF), Pandas/OpenPyXL (Excel)
- **Data Visualization**: Chart.js, Plotly
- **AI/ML**: Scikit-learn for risk assessment algorithms

## 📦 Installation

### Prerequisites
- Python 3.10 or higher
- pip package manager

### Quick Start

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/safepredict-ai.git
   cd safepredict-ai
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python main.py
   ```

4. **Access the dashboard**:
   Open your browser and navigate to `http://localhost:8000`

## 🔧 Configuration

The VirusTotal API key is pre-configured for demonstration purposes. For production use:

1. Get your API key from [VirusTotal](https://www.virustotal.com/gui/my-apikey)
2. Update `config.py` or set environment variable:
   ```bash
   export VIRUSTOTAL_API_KEY="your-api-key"
   ```

## 📡 API Endpoints

### Analysis Endpoints
- `POST /api/analyze-url` - Analyze a URL for security threats
- `POST /api/analyze-file` - Analyze a file for security threats

### Information Endpoints
- `GET /api/vendor-reputation` - Get vendor reputation rankings
- `GET /api/cwe-recommendations/{cwe_id}` - Get CWE-specific recommendations

### Report Generation
- `POST /api/generate-report` - Generate comprehensive security report
- `GET /download-report/{filename}` - Download generated report

### Health Check
- `GET /api/health` - Application health status

## 💡 Usage Examples

### URL Analysis
```bash
curl -X POST "http://localhost:8000/api/analyze-url" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "url=https://example.com"
```

### File Analysis
```bash
curl -X POST "http://localhost:8000/api/analyze-file" \
     -F "file=@suspicious_file.exe"
```

## 🧠 Risk Assessment Algorithm

The AI-driven risk assessment uses multiple factors:

1. **Detection Ratios**: Malicious vs. total scans
2. **Vendor Consensus**: Number of vendors detecting threats
3. **File Type Risk**: Additional risk based on file extensions
4. **Confidence Scoring**: Based on scan count and detection consistency

### Risk Levels
- **🟢 LOW** (0.0 - 0.1): Minimal risk, safe to proceed
- **🟡 MEDIUM** (0.1 - 0.3): Moderate risk, exercise caution
- **🟠 HIGH** (0.3 - 0.7): High risk, avoid if possible
- **🔴 CRITICAL** (0.7 - 1.0): Critical risk, immediate action required

## 🔒 Security Framework Mappings

### CWE (Common Weakness Enumeration)
- **CWE-79**: Cross-site Scripting (XSS)
- **CWE-89**: SQL Injection
- **CWE-352**: Cross-Site Request Forgery (CSRF)

### OWASP Top 10 2021
- **A01:2021**: Broken Access Control
- **A03:2021**: Injection
- **A05:2021**: Security Misconfiguration
- **A08:2021**: Software and Data Integrity Failures

## 📊 Report Generation

SafePredict generates comprehensive reports in two formats:

### PDF Reports
- Executive summary with risk assessment
- Detailed analysis results with percentages
- Specific detection engine details
- Security recommendations
- CWE/OWASP framework mappings
- Professional formatting with charts

### Excel Reports
- Multiple sheets with detailed data
- Summary statistics with percentages
- Detection details sheet
- Recommendations list
- Framework mappings
- Raw data for further analysis

## 🚀 Deployment

### GitHub Pages (Static Demo)
The project is automatically deployed to GitHub Pages using GitHub Actions.

### Cloud Deployment
For full functionality, deploy to cloud platforms:

#### Heroku
```bash
# Install Heroku CLI
# Create Procfile
echo "web: uvicorn main:app --host 0.0.0.0 --port \$PORT" > Procfile

# Deploy
git add .
git commit -m "Deploy to Heroku"
git push heroku main
```

#### Railway
```bash
# Install Railway CLI
npm install -g @railway/cli

# Deploy
railway login
railway init
railway up
```

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. **Fork the repository**
2. **Create a feature branch**:
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Make your changes**
4. **Add tests if applicable**
5. **Commit your changes**:
   ```bash
   git commit -m "Add amazing feature"
   ```
6. **Push to the branch**:
   ```bash
   git push origin feature/amazing-feature
   ```
7. **Open a Pull Request**

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- 📧 **Email**: your.email@example.com
- 🐛 **Issues**: [GitHub Issues](https://github.com/yourusername/safepredict-ai/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/yourusername/safepredict-ai/discussions)

## 🙏 Acknowledgments

- **VirusTotal** for providing comprehensive threat intelligence
- **OWASP** for security framework guidelines
- **CWE** for vulnerability classification
- **The open-source community** for various libraries and tools

## 📈 Project Status

![GitHub last commit](https://img.shields.io/github/last-commit/yourusername/safepredict-ai)
![GitHub issues](https://img.shields.io/github/issues/yourusername/safepredict-ai)
![GitHub pull requests](https://img.shields.io/github/issues-pr/yourusername/safepredict-ai)

---

**⭐ If you found this project helpful, please give it a star!**
