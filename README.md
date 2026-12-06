# WareSense AI – Intelligent Warehouse Management System

WareSense AI is an AI-powered warehouse and inventory management backend developed using Python, FastAPI and Machine Learning. It helps businesses monitor inventory, predict product demand, identify potential stock shortages and optimise stock distribution across multiple warehouses.

## Key Features

- Multi-warehouse inventory and product management.
- Seven-day demand forecasting using Random Forest Regression.
- Predictive stockout detection and replenishment recommendations.
- Intelligent warehouse stock redistribution.
- RESTful APIs with interactive Swagger documentation.

## Technologies Used

Python, FastAPI, SQLAlchemy, SQLite, Pandas, NumPy, Scikit-learn, Pytest and GitHub.

## Machine Learning Performance

Achieved approximately **15.87% lower prediction error** compared to the baseline model using synthetic historical sales data.

## Run the Application

```bash
python -m pip install -r requirements.txt
python -m scripts.init_database
python -m scripts.generate_sales
python -m uvicorn app.main:app --reload
```

API Documentation: http://127.0.0.1:8000/docs

## Author

**R.B Manoj Krishna**  
Bachelor of Computer Science | Deakin University

*Developed to demonstrate practical applications of software engineering, machine learning and intelligent business automation.*
