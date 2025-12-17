from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List

app=FastAPI()

class Project(BaseModel):
    id: int
    title: str
    description: str
    status: str = "Pending" #Default Value

class ProjectUpdate(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None


#A Mock DB:

projects_db=[
    {"id": 1, "title": "AI Video Generator", "description": "Generate Videos from text", "status": "In Progress"},
    {"id": 2, "title": "Stock Market Predictor", "description": "Predict Stocks usig LSTM", "status": "Pending"}
]

#Creating End-points

#1. Get Request, to get all the projects
@app.get("/projects",response_model=List[Project])
def get_all_projects():
    return projects_db


#2.Getting a specific project using a project id
@app.get ("/project/{project_id}", response_model=Project )
def get_project_id(project_id:int):
    for project in projects_db:
        if project["id"]==project_id:
            return project
    raise HTTPException(status_code=404,detail="Project Not Found")
    
#3. Post Request, to create new data
@app.post("/projects", response_model=Project)
def create_project(project: Project):
    for p in projects_db:
        if p["id"]==project.id:
           raise HTTPException(status_code=400,detail="Project ID already exist")
    projects_db.append(project.dict())
    return project

#4. Put Request, to update existing data
@app.put("/project/{project_id}", response_model=Project)
def update_project(project_id:int, updated_project:Project):
    for index, project in enumerate(projects_db):
        if project["id"]==project_id:
            new_data=updated_project.model_dump()
            new_data['id']==project["id"]
            projects_db[index]= new_data
            return new_data
    raise HTTPException(status_code=404,detail="Project Not Found")

#5. Delete Request, to delet an exisiting data
@app.delete("/project/{project_id}")
def delete_project(project_id:int):
    for index, project in enumerate(projects_db):
        if project["id"]==project_id:
            projects_db.pop(index)
            return {"message": "Project Deleted Succesfully"}
    raise HTTPException(status_code=404, detail="Project Not Found")  

#6. Patch Request, to add a specific thing in data
@app.patch("/projects/{project_id}", response_model=Project)
def partial_update_in_project(project_id:int, updates:ProjectUpdate):
    for index, project in enumerate(projects_db):
        if project["id"]==project_id:
            updated_data=project.copy()
            for key, value in updates.dict(exclude_unset=True).items():
                updated_data[key]=value
            projects_db[index]=updated_data
            return updated_data
    raise HTTPException(status_code=404, detail="Project No found")