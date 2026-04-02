from flask import Flask
from redis import Redis
import os

app = Flask(__name__)
redis = Redis(host=os.environ.get('REDIS_HOST', 'localhost'), port=6379)

@app.route('/')
def index():
    count = redis.incr('visits')
    return f'<h1>This page has been visited {count} times.</h1>'

@app.route('/reset')
def reset():
    redis.set('visits', 0)
    return '<h1>Counter reset!</h1>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
