import os
import sys

# Projektordner in den Suchpfad, damit "from bausteine import ..." funktioniert
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
