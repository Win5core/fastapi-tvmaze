
# TVMaze Search Application

A FastAPI application that searches TV shows using the TVMaze API.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
uvicorn app.main:app --reload
```

3. Open your browser and navigate to:
```
http://localhost:8000/search
```

## Roadmap

- Fix bugs:
  - Fix webpage on small screens
  - Some shows come without picture
  - Built-in proxy doesn't work
- Add movies search
- Add details route
- Cache data, retrieved from server