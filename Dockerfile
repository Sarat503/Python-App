FROM python:3.14.5-slim
COPY requirements.txt /tmp
RUN pip install -r /tmp/requirements.txt
COPY ./src /src
EXPOSE 5050
CMD ["python", "/src/app.py"]