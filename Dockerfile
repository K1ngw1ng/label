FROM python:3.12-slim

# System deps for Pillow + ReportLab
RUN apt-get update && apt-get install -y \
    libjpeg62-turbo \
    zlib1g \
    libfreetype6 \
    liblcms2-2 \
    libopenjp2-7 \
    libtiff6 \
    gcc \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Create runtime dirs
RUN mkdir -p uploads output

ENV FLASK_ENV=production
ENV PYTHONUNBUFFERED=1

EXPOSE 1987
CMD ["gunicorn", "-b", "0.0.0.0:1987", "app:app"]
