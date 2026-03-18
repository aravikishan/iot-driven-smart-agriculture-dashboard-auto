from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from typing import List
from datetime import datetime
import sqlite3
import os

# Initialize FastAPI app
app = FastAPI()

# Set up static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Database setup
DATABASE_URL = "sqlite:///./smart_agriculture.db"

# Data models
class SensorData(BaseModel):
    id: int
    field_id: int
    crop_id: int
    temperature: float
    humidity: float
    soil_moisture: float
    timestamp: datetime

class Field(BaseModel):
    id: int
    name: str
    location: str
    size: float

class Crop(BaseModel):
    id: int
    name: str
    field_id: int
    growth_stage: str

# Create database tables
def init_db():
    conn = sqlite3.connect('smart_agriculture.db')
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS SensorData (
        id INTEGER PRIMARY KEY,
        field_id INTEGER,
        crop_id INTEGER,
        temperature REAL,
        humidity REAL,
        soil_moisture REAL,
        timestamp DATETIME
    )
    ''')
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Field (
        id INTEGER PRIMARY KEY,
        name TEXT,
        location TEXT,
        size REAL
    )
    ''')
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Crop (
        id INTEGER PRIMARY KEY,
        name TEXT,
        field_id INTEGER,
        growth_stage TEXT
    )
    ''')
    conn.commit()
    conn.close()

# Seed database with initial data
def seed_data():
    conn = sqlite3.connect('smart_agriculture.db')
    cursor = conn.cursor()
    # Seed Fields
    cursor.execute("INSERT INTO Field (id, name, location, size) VALUES (1, 'Field A', 'Location A', 10.5)")
    cursor.execute("INSERT INTO Field (id, name, location, size) VALUES (2, 'Field B', 'Location B', 20.0)")
    # Seed Crops
    cursor.execute("INSERT INTO Crop (id, name, field_id, growth_stage) VALUES (1, 'Wheat', 1, 'Mature')")
    cursor.execute("INSERT INTO Crop (id, name, field_id, growth_stage) VALUES (2, 'Corn', 2, 'Seedling')")
    # Seed SensorData
    cursor.execute("INSERT INTO SensorData (id, field_id, crop_id, temperature, humidity, soil_moisture, timestamp) VALUES (1, 1, 1, 25.5, 60.0, 30.0, '2023-10-01 10:00:00')")
    cursor.execute("INSERT INTO SensorData (id, field_id, crop_id, temperature, humidity, soil_moisture, timestamp) VALUES (2, 2, 2, 22.0, 55.0, 35.0, '2023-10-01 11:00:00')")
    conn.commit()
    conn.close()

# Initialize and seed database
if not os.path.exists('smart_agriculture.db'):
    init_db()
    seed_data()

# Routes
@app.get("/", response_class=HTMLResponse)
async def read_dashboard():
    return templates.TemplateResponse("dashboard.html", {"request": {}})

@app.get("/fields", response_class=HTMLResponse)
async def read_fields():
    return templates.TemplateResponse("fields.html", {"request": {}})

@app.get("/crops", response_class=HTMLResponse)
async def read_crops():
    return templates.TemplateResponse("crops.html", {"request": {}})

@app.get("/analytics", response_class=HTMLResponse)
async def read_analytics():
    return templates.TemplateResponse("analytics.html", {"request": {}})

@app.get("/settings", response_class=HTMLResponse)
async def read_settings():
    return templates.TemplateResponse("settings.html", {"request": {}})

@app.get("/api/sensor-data", response_model=List[SensorData])
async def get_sensor_data():
    conn = sqlite3.connect('smart_agriculture.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM SensorData")
    rows = cursor.fetchall()
    conn.close()
    return [SensorData(id=row[0], field_id=row[1], crop_id=row[2], temperature=row[3], humidity=row[4], soil_moisture=row[5], timestamp=row[6]) for row in rows]

@app.post("/api/sensor-data")
async def add_sensor_data(sensor_data: SensorData):
    conn = sqlite3.connect('smart_agriculture.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO SensorData (field_id, crop_id, temperature, humidity, soil_moisture, timestamp) VALUES (?, ?, ?, ?, ?, ?)",
                   (sensor_data.field_id, sensor_data.crop_id, sensor_data.temperature, sensor_data.humidity, sensor_data.soil_moisture, sensor_data.timestamp))
    conn.commit()
    conn.close()
    return {"message": "Sensor data added successfully"}

@app.get("/api/fields", response_model=List[Field])
async def get_fields():
    conn = sqlite3.connect('smart_agriculture.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Field")
    rows = cursor.fetchall()
    conn.close()
    return [Field(id=row[0], name=row[1], location=row[2], size=row[3]) for row in rows]

@app.get("/api/crops", response_model=List[Crop])
async def get_crops():
    conn = sqlite3.connect('smart_agriculture.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Crop")
    rows = cursor.fetchall()
    conn.close()
    return [Crop(id=row[0], name=row[1], field_id=row[2], growth_stage=row[3]) for row in rows]

@app.get("/api/analytics")
async def get_analytics():
    # Placeholder for analytics logic
    return {"message": "Analytics data will be here"}
