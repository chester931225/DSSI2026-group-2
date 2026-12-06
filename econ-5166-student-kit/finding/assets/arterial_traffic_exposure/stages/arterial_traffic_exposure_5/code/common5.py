"""Pure helper reuse only. No upstream producer is imported or executed."""
from pathlib import Path
import sys
K5=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(K5/'data/temp/arterial_traffic_exposure_4/code'))
from common import *
E4=D
D=T/'arterial_traffic_exposure_5'
