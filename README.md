"# cse2102-spring25-Team19"
# Group Trello: https://trello.com/b/B7NQUGrR/cse-2102-team-19
"Finn McGinn, kam22052"
"#Abigail Lepper All21028"
"Faizan Nadeem , fan21004"
"Jason Raymond, jtr20012"

Prototype link: https://www.figma.com/proto/OTSDNEhD91GHvfljIW3vYn/Milestone-3?node-id=0-1&t=j6izNRaZw4aeVBNH-1

running instructions:

Open command prompt in backend folder run:
python init_db.py
docker build -t groupproject-backend .
docker run -d --rm -p 5000:5000 --name backend-container groupproject-backend

in frontend folder run:
docker build -t groupproject-frontend .
docker run -d --rm -p 5173:5173 --name frontend-container groupproject-frontend

in browser:
navigate to http://localhost:5173/

