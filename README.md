# Address Book API

This project is a simple Address Book API built using FastAPI and SQLite.

The API allows users to store address coordinates (latitude and longitude)
and fetch addresses within a given distance from a location.

## Tech Stack
- Python 3
- FastAPI
- SQLite
- SQLAlchemy

## How to run the application

1. Clone the repository
git clone https://github.com/jk1824/Address_Book.git
cd address_book

2. Create virtual environment
python -m venv venv
venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Run the server
uvicorn app.main:app --reload

## API Docs
Swagger UI is available at:
http://127.0.0.1:8000/docs
