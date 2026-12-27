# Docker for beginners

The small web app from the Code with Nasir video. It counts visits.

```
docker build -t visits .
docker run -d -p 8000:8000 --name web visits
```

Open http://localhost:8000 and reload the page.

Keep the count when the container is removed:

```
docker rm -f web
docker run -d -p 8000:8000 --name web -v visits-data:/data visits
```

Clean up:

```
docker rm -f web
docker volume rm visits-data
docker image rm visits
```
