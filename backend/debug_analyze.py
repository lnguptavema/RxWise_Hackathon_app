import os
import threading
import time
import urllib.request
import urllib.error
import uuid
from pathlib import Path

from main import app
import uvicorn


if __name__ == '__main__':
    server = uvicorn.Server(uvicorn.Config(app, host='127.0.0.1', port=8001, log_level='warning'))
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    time.sleep(3)

    image_path = Path(r'C:\Users\vemag\OneDrive\Desktop\RxWise Ai\frontend\src\assets\sample-prescription.jpg')
    if not image_path.exists():
        print('image missing', image_path)
        raise SystemExit(1)

    boundary = '----WebKitFormBoundary7MA4YWxkTrZu0gW'
    body = (f'--{boundary}\r\n'
            'Content-Disposition: form-data; name="file"; filename="sample.jpg"\r\n'
            'Content-Type: image/jpeg\r\n\r\n').encode() + image_path.read_bytes() + f'\r\n--{boundary}--\r\n'.encode()

    req = urllib.request.Request(
        'http://127.0.0.1:8001/api/analyze',
        data=body,
        method='POST',
        headers={'Content-Type': f'multipart/form-data; boundary={boundary}'}
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            print('status', response.status)
            print(response.read().decode('utf-8')[:4000])
    except urllib.error.HTTPError as exc:
        print('http error', exc.code)
        print(exc.read().decode('utf-8')[:4000])
    except Exception as exc:
        print(type(exc).__name__, exc)
