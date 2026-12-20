from bootstrap import setup,ROOT
setup()
import sys,subprocess
from scholarship_lab.sample import prepare
prepare()
if '--notebook' in sys.argv:
    from scholarship_lab.report import export
    export()
    sys.exit(subprocess.call([sys.executable,'-m','notebook',f'--ServerApp.root_dir={ROOT}',
                              'notebooks/02_analysis.ipynb']))
from scholarship_lab.cli import menu
menu()
