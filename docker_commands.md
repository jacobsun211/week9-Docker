Jacob Shemesh
325606481
negev



# Docker Commands

Fill in the Docker commands you used to complete the test.

## Volume

### Create the volume

```bash
docker volume create fastapi-db 
```

### Seed the volume (via Docker Desktop)

```bash
# i imported via Docker Desktop
```

## Server 1

### Build the image

```bash
docker build -t shopping-server1:v1 . 
```

### Run the container

```bash
docker run -d -p 8000:8000 --name server1 -v fastapi-db:/app/data shopping-server1:v1  
```

## Server 2

### Build the image

```bash
docker build -t shopping-server2:v1 .  
```

### Run the container

```bash
docker run -d -p 8001:8001 --name server2 -v week9-Docker/server/db:/app/data shopping-server2:v1    

```

# docker-compose.yml (replaces all your docker run commands)
services:
  web:
    image: nginx
    ports: ["8080:80"]
  a1:
    image: busybox
  a2:
    image: busybox
  a3:
    image: busybox
  a4:
    image: busybox
  a5:
    image: busybox
networks:
  lab-net:    
