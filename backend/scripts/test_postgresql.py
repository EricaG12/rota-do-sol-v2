"""Executa pytest com um PostgreSQL nativo temporário; não usa bancos existentes.
Uso: python -m backend.scripts.test_postgresql --pg-bin /caminho/bin
Ferramenta opcional de QA. Nenhuma migração, seed ou bootstrap de aplicação implícito.
"""
import argparse,os,shutil,socket,subprocess,tempfile,time
from pathlib import Path

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--pg-bin',default='')
    args,pytest_args=parser.parse_known_args()
    def binary(name):
        found=str(Path(args.pg_bin)/name) if args.pg_bin else shutil.which(name)
        if not found or not Path(found).is_file(): raise SystemExit(f'Binário PostgreSQL ausente: {name}')
        return found
    with tempfile.TemporaryDirectory(prefix='rota-isolated-pg-') as root:
        data=Path(root)/'data'
        with socket.socket() as port_socket:
            port_socket.bind(('127.0.0.1',0));port=port_socket.getsockname()[1]
        subprocess.run([binary('initdb'),'-D',str(data),'-A','trust','-U','rota_local','--no-locale','--encoding=UTF8'],check=True,stdout=subprocess.DEVNULL)
        with open(Path(root)/'postgres.log','w+') as log:
            server=subprocess.Popen([binary('postgres'),'-D',str(data),'-h','127.0.0.1','-p',str(port),'-c','unix_socket_directories='],stdout=log,stderr=log)
            try:
                import psycopg
                for _ in range(100):
                    try:
                        with psycopg.connect(host='127.0.0.1',port=port,user='rota_local',dbname='postgres',autocommit=True) as conn:
                            conn.execute('CREATE DATABASE rota_isolated_test')
                        break
                    except psycopg.OperationalError:
                        if server.poll() is not None: raise RuntimeError('PostgreSQL encerrou na inicialização.')
                        time.sleep(.05)
                else: raise RuntimeError('PostgreSQL não iniciou no prazo.')
                env=os.environ.copy();env.pop('DATABASE_URL',None)
                env['TEST_DATABASE_URL']=f'postgresql+psycopg://rota_local@127.0.0.1:{port}/rota_isolated_test'
                print('PostgreSQL real isolado:',subprocess.check_output([binary('postgres'),'--version'],text=True).strip(),flush=True)
                result=subprocess.run([os.sys.executable,'-m','pytest',*(pytest_args or ['-q','-rs'])],env=env)
            finally:
                server.terminate();server.wait(timeout=15)
        return result.returncode
if __name__=='__main__': raise SystemExit(main())
