"""The list of icons: name and main colour. Batches 1 and 2 are listed here, later ones register themselves."""
import colour,glob,os,importlib
ORDER='''file-earmark:blue file-earmark-plus:blue file-earmark-code:blue file-earmark-text:blue folder:yellow folder2-open:yellow folder-plus:yellow floppy:blue files:blue clipboard:blue scissors:blue trash3:blue
arrow-counterclockwise:orange arrow-clockwise:green search:blue pencil:orange play:green pause:orange stop:red skip-end:blue bug:red record-circle:red terminal:blue lightbulb:yellow
gear:blue wrench:orange sliders:blue palette:orange box-seam:orange puzzle:green diagram-3:blue database:blue check-circle:green x-circle:red exclamation-triangle:orange info-circle:blue
question-circle:blue plus-lg:green dash-lg:red x-lg:red window:blue layout-sidebar:blue ui-checks:blue toggle-on:green input-cursor-text:blue table:blue image:blue cursor:blue
ui-radios:blue textarea-t:blue menu-button-wide:blue segmented-nav:blue card-text:blue card-list:blue card-image:blue calendar3:red clock:blue hourglass-split:orange layout-split:blue grid-3x3:blue toggles:green window-stack:blue
list-ul:blue list-ol:blue text-left:blue text-center:blue text-right:blue type-bold:blue type-italic:blue type-underline:blue fonts:blue link-45deg:blue arrow-left:blue arrow-right:blue arrow-up:blue arrow-down:blue arrows-move:blue arrows-fullscreen:blue
zoom-in:green zoom-out:red eye:blue eye-slash:red lock:yellow unlock:yellow key:yellow person:blue house:blue star:orange heart:red download:green upload:orange printer:blue code-slash:blue braces:blue file-earmark-image:blue file-earmark-zip:blue bookmark:red book:blue bar-chart:orange tag:blue'''.split()
ICONS=[x.split(':') for x in ORDER]
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'batch*.py'))): importlib.import_module(os.path.basename(f)[:-3])
ICONS+=[[n,c] for n,c in colour.COL.items()]
NAMES=[n for n,_ in ICONS]
