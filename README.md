# label
Formatting Tool for UPS and Avery 5126 Inkjet Labels 

# Instructions

## Docker Compose 
- Clone Repository  
`git clone https://github.com/K1ngw1ng/label.git`
- Move to new `label` directory  
  `cd label`
- Run `docker compose up --build -d`
- Open Browser  
`http://localhost:8000` or `http://<YOUR_SERVER_IP>:8000`

## Docker Run
- Clone Repository  
`git clone https://github.com/K1ngw1ng/label.git`
- Move to new `label` directory  
  `cd label`
- Build Image  
`docker build -t label-generator .`
- Run container  
`docker run -p 8000:8000 label-generator`
- Open Browser  
`http://localhost:8000` or `http://<YOUR_SERVER_IP>:8000`


