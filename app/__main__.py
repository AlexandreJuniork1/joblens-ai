"""Liga o JobLens e abre a tela no navegador: python -m app"""

import threading
import webbrowser

import uvicorn

HOST, PORT = "127.0.0.1", 8000

if __name__ == "__main__":
    threading.Timer(1.5, webbrowser.open, [f"http://{HOST}:{PORT}"]).start()
    uvicorn.run("app.main:app", host=HOST, port=PORT)
