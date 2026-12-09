from playwright.sync_api import sync_playwright
from pathlib import Path
import subprocess,html
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    tab=browser.new_page(viewport={'width':1050,'height':760},device_scale_factor=1)
    def vista(titulo, comando, salida, archivo):
        tab.set_content('<meta charset=utf-8><style>body{background:#112735;color:#e1f1f4;margin:38px;font:20px monospace}h2{font:600 27px sans-serif;color:#81dcd3}pre{font:18px/1.42 monospace;white-space:pre-wrap}small{color:#a6c5ca}</style><small>LABORATORIO DE CONECTIVIDAD · SALIDA DEL PROCESO</small><h2>'+titulo+'</h2><pre>$ '+html.escape(comando)+'\n\n'+html.escape(salida)+'</pre>')
        tab.screenshot(path=str(root/'evidencia'/archivo))
    proc=subprocess.run(['python','laboratorio.py'],cwd=root,capture_output=True,text=True,check=True)
    vista('Verificación de ocho ensayos','python laboratorio.py','ID  Condición  Bytes  D13  ms  Resultado\n'+proc.stdout,'ensayos.png')
    log=subprocess.check_output(['cat','evidencia/traza-01.txt'],cwd=root,text=True)
    vista('Sesión TCP confirmada','cat evidencia/traza-01.txt',log,'sesion.png')
    browser.close()
