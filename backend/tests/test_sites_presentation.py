"""Saída estática mantém fontes completas e não apresenta autenticação falsa."""
import importlib.util
import hashlib
from pathlib import Path

def test_sites_output_preserves_assets_and_isolates_auth(tmp_path):
    root=Path(__file__).resolve().parents[2]
    spec=importlib.util.spec_from_file_location('sites_build',root/'scripts/build_sites_preview.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    module.OUTPUT=tmp_path/'presentation'
    source_auth=(root/'dist/account.html').read_bytes()
    module.build()
    index=(module.OUTPUT/'index.html').read_text();account=(module.OUTPUT/'account.html').read_text()
    assert 'auth-client.js' not in index
    assert '<form' not in account and 'type="password"' not in account
    assert 'Nenhuma conta é criada aqui' in account
    assert not (module.OUTPUT/'account.js').exists()
    assert not (module.OUTPUT/'auth-client.js').exists()
    assert (root/'dist/account.html').read_bytes()==source_auth
    for image in (root/'dist/assets').rglob('*'):
        if image.is_file():
            output=module.OUTPUT/'assets'/image.relative_to(root/'dist/assets')
            assert hashlib.sha256(image.read_bytes()).digest()==hashlib.sha256(output.read_bytes()).digest()
    js=(module.OUTPUT/'app.js').read_text()
    assert 'async function init(){render()}' in js
    assert '6 descobertas' not in js # contagem continua dinâmica, não uma tela fixa
