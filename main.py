from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
from typing import Optional, List, Dict, Any
import json
import hashlib
from datetime import datetime

from services.virustotal_service import VirusTotalService
from services.risk_assessment import RiskAssessmentService
from services.report_generator import ReportGenerator
from models.analysis_models import AnalysisResult, RiskLevel
from config import APP_NAME, APP_VERSION, DEBUG

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="AI-Driven Vulnerability Assessment and Risk Prediction Platform"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Initialize services
vt_service = VirusTotalService()
risk_service = RiskAssessmentService()
report_generator = ReportGenerator()

@app.get("/", response_class=HTMLResponse)
async def dashboard():
    """Main dashboard page"""
    return templates.TemplateResponse("dashboard.html", {"request": {}})

@app.post("/api/analyze-url")
async def analyze_url(url: str = Form(...)):
    """Analyze a URL for security threats"""
    try:
        result = await vt_service.analyze_url(url)
        risk_assessment = risk_service.assess_url_risk(result)
        
        return {
            "success": True,
            "data": {
                "url": url,
                "analysis": result,
                "risk_assessment": risk_assessment,
                "timestamp": datetime.now().isoformat()
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/analyze-file")
async def analyze_file(file: UploadFile = File(...)):
    """Analyze a file for security threats"""
    try:
        # Read file content
        content = await file.read()
        file_hash = hashlib.sha256(content).hexdigest()
        
        # Analyze with VirusTotal
        result = await vt_service.analyze_file_hash(file_hash)
        risk_assessment = risk_service.assess_file_risk(result, file.filename)
        
        return {
            "success": True,
            "data": {
                "filename": file.filename,
                "file_hash": file_hash,
                "file_size": len(content),
                "analysis": result,
                "risk_assessment": risk_assessment,
                "timestamp": datetime.now().isoformat()
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/vendor-reputation")
async def get_vendor_reputation():
    """Get vendor reputation rankings"""
    try:
        reputation_data = await vt_service.get_vendor_reputation()
        return {
            "success": True,
            "data": reputation_data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/cwe-recommendations/{cwe_id}")
async def get_cwe_recommendations(cwe_id: str):
    """Get CWE-specific security recommendations"""
    try:
        recommendations = risk_service.get_cwe_recommendations(cwe_id)
        return {
            "success": True,
            "data": recommendations
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/generate-report")
async def generate_report(request_data: Dict[str, Any]):
    """Generate a comprehensive security report"""
    try:
        # Extract the analysis_data from the request
        analysis_data = request_data.get("analysis_data", request_data)
        
        # Validate that we have the required data
        if not analysis_data.get("analysis") or not analysis_data.get("risk_assessment"):
            raise HTTPException(status_code=400, detail="Missing required analysis data")
        
        report_path = await report_generator.generate_report(analysis_data)
        return {
            "success": True,
            "data": {
                "report_path": report_path,
                "download_url": f"/download-report/{os.path.basename(report_path)}"
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/download-report/{filename}")
async def download_report(filename: str):
    """Download generated report"""
    file_path = f"reports/{filename}"
    if os.path.exists(file_path):
        return FileResponse(file_path, filename=filename)
    else:
        raise HTTPException(status_code=404, detail="Report not found")

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": APP_NAME,
        "version": APP_VERSION,
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    # Create necessary directories
    os.makedirs("static", exist_ok=True)
    os.makedirs("templates", exist_ok=True)
    os.makedirs("reports", exist_ok=True)
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=DEBUG
    )
