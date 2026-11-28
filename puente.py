import os
import subprocess
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

# Diccionario ampliado de programas y accesos de Windows
PROGRAMAS = {
    # Herramientas de oficina y sistema
    "calculadora": "calc",
    "bloc de notas": "notepad",
    "bloc": "notepad",
    "notas": "notepad",
    "word": "start winword",
    "excel": "start excel",
    "powerpoint": "start powerpnt",
    "paint": "mspaint",
    "explorador": "explorer",
    "administrador de tareas": "taskmgr",
    "cmd": "start cmd",
    "terminal": "start wt",
    "powershell": "start powershell",
    
    # Navegadores
    "chrome": "start chrome",
    "google": "start chrome",
    "navegador": "start chrome",
    "edge": "start msedge",
    "brave": "start brave",
    
    # Redes y Comunicación
    "whatsapp": "start whatsapp:",
    "telegram": "start telegram:",
    "discord": "start discord:",
    
    # Multimedia y Juegos
    "spotify": "start spotify:",
    "youtube": "start https://www.youtube.com",
    "steam": "start steam:",
    
    # Programación y Edición
    "visual studio": "start code",
    "vs code": "start code",
    "codigo": "start code",
    
    # Configuración de Windows
    "configuracion": "start ms-settings:",
    "ajustes": "start ms-settings:",
    "panel de control": "start control",
    "wifi": "start ms-settings:network-wifi",
    "bluetooth": "start ms-settings:bluetooth",
    "camara": "start microsoft.windows.camera:",
}

class BridgeHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        
        # 1. RUTA: ABRIR APLICACIONES
        if parsed.path == "/abrir":
            app = params.get("app", [""])[0].lower().strip()
            
            for art in ["el ", "la ", "los ", "las ", "un ", "una "]:
                if app.startswith(art):
                    app = app[len(art):].strip()

            comando = PROGRAMAS.get(app, f'start "" "{app}"')
            print(f"[JARVIS OS] Ejecutando programa: {app} -> Comando: {comando}")
            os.system(comando)
            self._responder_ok()

        # 2. RUTA: ACCIONES Y CAMBIOS EN EL SISTEMA DE LA PC
        elif parsed.path == "/accion":
            tipo = params.get("tipo", [""])[0].lower().strip()
            print(f"[JARVIS OS] Acción de sistema solicitada: {tipo}")

            if tipo == "volumen_arriba":
                cmd = 'powershell -c "for ($i=0; $i -lt 5; $i++) { (New-Object -ComObject WScript.Shell).SendKeys([char]175) }"'
                subprocess.Popen(cmd, shell=True)
            elif tipo == "volumen_abajo":
                cmd = 'powershell -c "for ($i=0; $i -lt 5; $i++) { (New-Object -ComObject WScript.Shell).SendKeys([char]174) }"'
                subprocess.Popen(cmd, shell=True)
            elif tipo == "volumen_mute":
                cmd = 'powershell -c "(New-Object -ComObject WScript.Shell).SendKeys([char]173)"'
                subprocess.Popen(cmd, shell=True)
            elif tipo == "bloquear":
                subprocess.Popen("rundll32.exe user32.dll,LockWorkStation", shell=True)
            elif tipo == "apagar":
                subprocess.Popen("shutdown /s /t 60", shell=True)
            elif tipo == "cancelar_apagado":
                subprocess.Popen("shutdown /a", shell=True)
            elif tipo == "vaciar_papelera":
                subprocess.Popen('powershell -c "Clear-RecycleBin -Force -ErrorAction SilentlyContinue"', shell=True)

            self._responder_ok()

        # 3. RUTA: REPRODUCIR CANCIÓN EN SPOTIFY
        elif parsed.path == "/spotify":
            cancion = params.get("cancion", [""])[0].strip()
            print(f"[JARVIS OS] Buscando canción en Spotify: {cancion}")
            cmd = f'start "" "spotify:search:{cancion}"'
            os.system(cmd)
            self._responder_ok()

        # 4. RUTA: REDACTAR WHATSAPP
        elif parsed.path == "/whatsapp":
            mensaje = params.get("mensaje", [""])[0].strip()
            print(f"[JARVIS OS] Preparando mensaje de WhatsApp: {mensaje}")
            cmd = f'start "" "https://web.whatsapp.com/send?text={mensaje}"'
            os.system(cmd)
            self._responder_ok()

        else:
            self.send_response(404)
            self.end_headers()

    def _responder_ok(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, format, *args):
        return

print("==========================================================")
print("  J.A.R.V.I.S. BRIDGE V2.0 - CONTROL TOTAL DE WINDOWS     ")
print("  - Control de volumen, bloqueo y papelera activo         ")
print("  - Integración nativa con Spotify y WhatsApp Desktop      ")
print("  - Servidor en escucha en: http://localhost:5000         ")
print("==========================================================")

HTTPServer(("localhost", 5000), BridgeHandler).serve_forever()