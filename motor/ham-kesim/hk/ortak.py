# hk/ortak.py: ham kesim motorunun eski adı; ortak parçalar motor/ortak/ortak.py'de.
import os, sys
_KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # .../ContentOS/motor
if _KOK not in sys.path: sys.path.insert(0, _KOK)
from ortak.ortak import *                                                              # noqa
MOTOR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))                    # .../ContentOS/motor/ham-kesim
SIRA_DOSYASI = os.path.join(os.environ['HK_CONTENTOS'] if os.environ.get('HK_CONTENTOS') else MOTOR, 'SIRA.md')
