FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

ENV NLTK_DATA=/usr/share/nltk_data
RUN python -m nltk.downloader -d "$NLTK_DATA" stopwords \
    && chmod -R a+rX "$NLTK_DATA"

COPY app.py cleaning.py ./
COPY templates ./templates
COPY model ./model

RUN useradd --create-home appuser
USER appuser

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]