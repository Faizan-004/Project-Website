Open command prompt in backend folder run:
python init_db.py
docker build -t groupproject-backend .
docker run -d --rm -p 5000:5000 --name backend-container groupproject-backend

in frontend folder run:
docker build -t groupproject-frontend .
docker run -d --rm -p 5173:5173 --name frontend-container groupproject-frontend

in browser:
navigate to http://localhost:5173/

