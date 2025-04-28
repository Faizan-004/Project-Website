Open command prompt in backend folder run:
python init_db.py
docker build -t team19-backend .
docker run -d --rm -p 5000:5000 --name team19-backend-container team19-backend

in frontend folder run:
docker build -t groupproject-frontend .
docker run -d --rm -p 5173:5173 --name team19-frontend-container groupproject-frontend

in browser:
navigate to http://localhost:5173/

