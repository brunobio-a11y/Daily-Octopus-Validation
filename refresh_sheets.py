import os
import requests
from flask import Flask, request, abort

app = Flask(__name__)

APPS_SCRIPT_URL = os.environ['APPS_SCRIPT_URL']
APPS_SCRIPT_TOKEN = os.environ['APPS_SCRIPT_TOKEN']
WEBHOOK_SECRET = os.environ['WEBHOOK_SECRET']


@app.route('/refresh', methods=['POST'])
def refresh():
    if request.headers.get('X-Secret') != WEBHOOK_SECRET:
        abort(401)

    response = requests.get(APPS_SCRIPT_URL, params={'token': APPS_SCRIPT_TOKEN})
    response.raise_for_status()

    return {'status': 'ok', 'message': response.text}, 200


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
