.PHONY: install run-backend run-frontend test lint

install:
	pip install -r requirements.txt
	cd frontend && npm install

run-backend:
	uvicorn backend.app.main:app --reload

run-frontend:
	cd frontend && npm run dev

test:
	pytest

lint:
	flake8 .
	cd frontend && npm run lint
