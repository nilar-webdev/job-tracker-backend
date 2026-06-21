from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from database import init_db,get_all_jobs,add_job,update_job,delete_job
from fastapi.responses import FileResponse
from export import create_excel_file

import os
app = FastAPI()

allowed_origin = os.getenv("FRONTEND_URL", "http://localhost:5173")
# Allow React (localhost:5173) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=[allowed_origin],
    allow_methods=["*"],
    allow_headers=["*"],
)

init_db()

class JobCreate(BaseModel):
    company:str
    role:str
    status:str
    applied_date: str
    notes: str = ""

@app.get("/hello")
def say_hello():
    return {"message": "Hello from Python!"}

@app.get("/jobs")
def list_jobs():
    return get_all_jobs()

@app.post("/jobs")
def create_job(job: JobCreate):
    job_id = add_job(job.company, job.role, job.status, job.applied_date, job.notes)
    return {"id": job_id, "message": "Job created"}

@app.put("/jobs/{job_id}")
def edit_job(job_id: str, job: JobCreate):
    update_job(job_id, job.company, job.role, job.status, job.applied_date, job.notes)
    return {"message": "Job updated"}

@app.delete("/jobs/{job_id}")
def remove_job(job_id: str):
    delete_job(job_id)
    return {"message": "Job deleted"}

@app.get("/jobs/export")
def export_jobs():
    file_path = create_excel_file()
    return FileResponse(
        path=file_path,
        filename="job_applications.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )