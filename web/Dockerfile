FROM python:3.13-slim

WORKDIR /app

ENV PYTHONPATH=/app

COPY web/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY web/ ./web/
COPY shared/ ./shared/

EXPOSE 8501
CMD ["streamlit", "run", "web/main.py", "--server.address", "0.0.0.0"]