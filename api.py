
from fastapi import FastAPI
from agent import CampusAgent
from recommender import generate_learning_path

app = FastAPI()
agent = CampusAgent()

@app.get("/ask")
def ask(query: str):
    return {"answer": agent.ask(query)}

@app.get("/path")
def path(stage: str, goal: str):
    return {"path": generate_learning_path(stage, goal)}
