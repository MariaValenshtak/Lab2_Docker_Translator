    FROM python:3.11-slim

# 4. створюємо папку в корені контейнера
RUN mkdir /Valenshtak

# 5. копіюємо файли в цю папку
COPY main.py /Valenshtak/main.py
COPY requirements.txt /Valenshtak/requirements.txt

# встановлюємо бібліотеки
RUN pip install --no-cache-dir -r /Valenshtak/requirements.txt

# робоча папка
WORKDIR /Valenshtak

# 6. команда запуску
CMD ["python", "main.py"]