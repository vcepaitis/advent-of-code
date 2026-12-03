import sys
sys.path.append("../..")
from utils import read_line_by_line

data = read_line_by_line("input")
data = "".join(data)

elements = data.split()
