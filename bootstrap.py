import sys,os,hashlib,subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parent


def setup():
    if hasattr(sys.stdout,'reconfigure'):
        sys.stdout.reconfigure(encoding='utf8')
    script = str(Path(sys.argv[0]).resolve())
    os.chdir(ROOT)
    if sys.prefix!=sys.base_prefix:
        return
    key = hashlib.sha256(str(ROOT).encode()).hexdigest()[:10]
    env = Path(os.getenv('LOCALAPPDATA',ROOT))/'Scholar'/key if os.name=='nt' else ROOT/'.venv'
    py = env/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
    if not py.exists():
        subprocess.check_call([sys.executable,'-m','venv',str(env)])
    stamp = env/'installed'
    if not stamp.exists() or stamp.stat().st_mtime<Path('requirements.txt').stat().st_mtime:
        subprocess.check_call([str(py),'-m','pip','install','-r','requirements.txt'])
        stamp.touch()
    sys.exit(subprocess.call([str(py),script,*sys.argv[1:]]))
