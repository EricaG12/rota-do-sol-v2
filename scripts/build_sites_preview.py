"""Prepara somente a apresentação compatível com Sites, sem simular autenticação.
O backend e o frontend completos em dist permanecem intactos para o FastAPI.
"""
from pathlib import Path
import re
import shutil
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'dist'
OUTPUT=SOURCE/'client'
EXCLUDE={'client','server','account.css','account.html','account.js','auth-client.js','terms.html','privacy.html','README.md'}

def build():
    if OUTPUT.is_symlink(): raise RuntimeError("A saída gerada não pode ser um link simbólico.")
    if OUTPUT.exists(): shutil.rmtree(OUTPUT)
    OUTPUT.mkdir(parents=True,exist_ok=True)
    for entry in SOURCE.iterdir():
        if entry.name in EXCLUDE: continue
        destination=OUTPUT/entry.name
        if entry.is_dir(): shutil.copytree(entry,destination,dirs_exist_ok=True)
        else: shutil.copy2(entry,destination)
    html=(SOURCE/'index.html').read_text()
    html=re.sub(r'<script type="module" src="auth-client.js"></script>','',html)
    html=html.replace('id="accountLink">Entrar / Minha conta','id="accountLink">Contas · em preparação')
    (OUTPUT/'index.html').write_text(html)
    js=(SOURCE/'app.js').read_text()
    start=js.index("$('#manage').onclick=");end=js.index("$('#cancelEdit')",start)
    js=js[:start]+"$('#manage').onclick=()=>{location.href='account.html'};\n"+js[end:]
    # Sites estático não oferece a API Python. Não enviar pedidos a endpoints ausentes.
    start=js.index('async function init(){')
    js=js[:start]+"async function init(){render()}init();\n"
    (OUTPUT/'app.js').write_text(js)
    (OUTPUT/'account.html').write_text('''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Contas em preparação · Rota do Sol</title><link rel="stylesheet" href="style.css"><link rel="stylesheet" href="preferences.css"><link rel="stylesheet" href="account.css"><script src="preferences-init.js"></script></head><body><main class="account-shell"><a class="account-brand" href="index.html"><img src="assets/rota-do-sol-logo-3.png" alt="Rota do Sol — Saquarema"></a><section class="account-panel"><h1>Contas em preparação</h1><p>O portal turístico continua disponível sem login.</p><p>O cadastro, o login e os perfis já foram desenvolvidos com Python/FastAPI. Esse backend ainda não é executado nesta apresentação do ChatGPT Sites.</p><p>Nenhuma conta é criada aqui e nenhuma senha é solicitada. A opção de autenticação compatível com esta hospedagem ainda depende de uma decisão da equipe.</p><a class="outline" href="index.html">Voltar ao portal</a></section></main></body></html>''')
    return OUTPUT

if __name__=='__main__':print(build())
