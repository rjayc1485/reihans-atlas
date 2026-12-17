"""Where things are. EQL_MAPS: the game's own maps folder (read only). EQL_BUILD: output folder, wiped on every run."""
import os
EQL_MAPS=os.environ.get('EQL_MAPS',r'C:\Users\Public\Daybreak Game Company\Installed Games\EverQuest Legends\maps')
BUILD=os.environ.get('EQL_BUILD',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','build'))
