# label
Formatting Tool for UPS and Avery 5126 Inkjet Labels 

# Instructions

## Docker Image

### Docker Compose 
- Make `label` Directory 
`mkdir label`
- Move to new `label` directory  
  `cd label`
- Make `docker-compose.yml`
`nano docker-compose.yml`
- Copy Contents of `docker-compose.prod.yml` into `docker-compose.yml`
- Run `docker compose up -d`
- Open Browser  
`http://localhost:8000` or `http://<YOUR_SERVER_IP>:8000`

### Docker Run
- Make `label` Directory 
`mkdir label`
- Move to new `label` directory  
  `cd label`
- Pull Image  
`docker pull ghcr.io/k1ngw1ng/label:main`
- Run container  
```
docker run -d \
  --name label-generator \
  -p 8000:8000 \
  --user 1000:1000 \
  --read-only \
  --init \
  --tmpfs /tmp \
  --tmpfs /run \
  -e PYTHONUNBUFFERED=1 \
  -e FLASK_ENV=production \
  -v labelgen_uploads:/app/uploads \
  -v labelgen_output:/app/output \
  --restart unless-stopped \
  ghcr.io/k1ngw1ng/label:main
```
- Open Browser  
`http://localhost:8000` or `http://<YOUR_SERVER_IP>:8000`

## Docker Build

### Docker Compose 
- Clone Repository  
`git clone https://github.com/K1ngw1ng/label.git`
- Move to new `label` directory  
  `cd label`
- Run `docker compose up --build -d`
- Open Browser  
`http://localhost:8000` or `http://<YOUR_SERVER_IP>:8000`

### Docker Run
- Clone Repository  
`git clone https://github.com/K1ngw1ng/label.git`
- Move to new `label` directory  
  `cd label`
- Build Image  
`docker build -t label-generator .`
- Run container  
```
docker run -d \
  --name label-generator \
  -p 8000:8000 \
  --user 1000:1000 \
  --read-only \
  --init \
  --tmpfs /tmp \
  --tmpfs /run \
  -e PYTHONUNBUFFERED=1 \
  -e FLASK_ENV=production \
  -v labelgen_uploads:/app/uploads \
  -v labelgen_output:/app/output \
  --restart unless-stopped \
  label-generator
```
- Open Browser  
`http://localhost:8000` or `http://<YOUR_SERVER_IP>:8000`



