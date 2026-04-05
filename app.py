from flask import Flask, render_template
from flask_socketio import SocketIO
from loguru import logger
from flask_cors import CORS
import time
import eventlet
eventlet.monkey_patch()


STATUS_FILE = "logs/app_status.txt"
logger.add(
    sink="logs/flask.log",
    format="<blue>{time:  [YYYY-MM-DD HH:mm:ss.SSS}] </blue> | <red> {level} </red> | {message}",
    filter=lambda r: r["extra"].get("name") == "flasklogger",
    level="ERROR",
    colorize=True,
    backtrace=True,
    diagnose=True,
    enqueue=True,
)
log= logger.bind(name="flasklogger")

app = Flask(__name__)
app.config['TEMPLATES_AUTO_RELOAD'] = True
CORS(app)
socketio = SocketIO(app, engineio_logger=log)

@app.route('/')
def home():
    return render_template('main.html')

@app.route('/offline')
def show_offline():
    return render_template("offline.html")

def fetch_status():
    try:
        with open(STATUS_FILE, 'r') as file:
            line = file.readline()
            old_time = float(line.strip())
            current_time = time.time()
            if current_time - old_time < 10:
                return True
            else: 
                log.debug(f"File fetch status check failed: {current_time - old_time}s old")
                return False
    except FileNotFoundError:
        log.warning(f"Fetch Status file not found: {STATUS_FILE}")
        return False
    except ValueError:
        return False

@app.route('/get_table')
def table():
    if fetch_status():
        return render_template('fsastable.html')
    else:
        time.sleep(2)
        if fetch_status():
            return render_template('fsastable.html')
        else:
            socketio.emit('page_offline')
            return "Table failed to load upon retry. Returning 404.", 404, {'ContentType': 'text/text'}

