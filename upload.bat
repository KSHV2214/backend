cd "C:\Users\pasantetic\Downloads\backend\backend\backend"
git init
git add -A
git commit -m "Initial commit: backend project"
git branch -M main
gh repo create backend --public --source=. --remote=origin --push
