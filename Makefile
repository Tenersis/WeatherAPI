.PHONY: build run stop test logs clean

build:
	docker-compose build

run:
	docker-compose up -d
	@echo "API доступно на http://localhost:8000"
	@echo "Документация: http://localhost:8000/docs"

stop:
	docker-compose down

test:
	docker-compose run --rm weather-api pytest tests/ -v

logs:
	docker-compose logs -f

clean:
	docker-compose down -v
	rm -rf data/