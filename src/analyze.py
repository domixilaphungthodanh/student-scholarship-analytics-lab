import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from bootstrap import setup
setup()
from scholarship_lab.sample import prepare
from scholarship_lab.report import export
prepare()
export()
