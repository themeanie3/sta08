errorlog = "logs/gunicorn_log.txt"


# Server Socket
bind = "localhost:5010"  # Replace with the correct IP and port

# Worker Settings
# The number of worker processes. You can increase this based on your app's load.
workers = 1

worker_class = "eventlet"  # Use eventlet worker for WebSocket support

# Timeout Settings
timeout = 20  # Increase if needed for long-running requests or connections
graceful_timeout = 10  # Timeout for workers to finish requests after a restart signal

# Logging Settings
loglevel = "error"

# Other Settings
preload_app = True  # Preload the app before forking workers to reduce memory usage
