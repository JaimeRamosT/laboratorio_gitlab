from mangum import Mangum
from hello import app

# Mangum adapta el evento Lambda/API Gateway al protocolo ASGI de FastAPI
handler = Mangum(app)