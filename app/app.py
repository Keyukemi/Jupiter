import os
from flask import Flask, render_template
import redis

app = Flask(__name__)

redis_host = os.environ.get('APP_REDIS_HOST', 'localhost')
redis_port = int(os.environ.get('APP_REDIS_PORT', 6379))

r = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)

@app.route('/')
def index():
    hits = r.incr('hits')
    return render_template('index.html', hits=hits)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
