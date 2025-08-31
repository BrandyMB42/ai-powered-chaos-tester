FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY practice_app.py .
EXPOSE 5000
CMD ["python", "practice_app.py"]