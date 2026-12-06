from core import create_app
from core.config import Config

app = create_app()

if __name__ == "__main__":
    print(f"Nova Chat is live at http://{Config.HOST}:{Config.PORT}")
    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=Config.DEBUG,
    )

