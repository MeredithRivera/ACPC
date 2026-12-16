import os
from supabase import Flask, render_templete, request
from supabase import create_client, Client
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

app = Flask(__name__)

# Recuperacion de creedenciales del entorno
url: str = os.getenv("SUPABASE_URL")
key: str = os.getenv("SUPABASE_KEY")

# Inicializacion del cliente de Supabase
supabase: Client = create_client(url, key)

@app.route('/', methods=['GET'])
def inicio():
    # Renderizar la pagina principal con el formulario
    return render_templete('index.html')
  
@app.route('/guardar' , mathods=['POST'])
def guardar():
    try:
        # 1. Obtencion de datos del formulario HTML
        nombre_completo = request.form.get('nombre_completo')
