FROM python:3.12-slim

# Working directory
WORKDIR /app

# Install dependencies first to reuse the layer cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the project
COPY . .

# Start the bot
CMD ["python", "-m", "bot.main"]
