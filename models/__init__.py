from models.redlich_kwong import RedlichKwong
from models.soave_redlich_kwong import SoaveRedlichKwong
from models.peng_robinson import PengRobinson

MODELS = {
    "RK": RedlichKwong(),
    "SRK": SoaveRedlichKwong(),
    "PR": PengRobinson(),
}