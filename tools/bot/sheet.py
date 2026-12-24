import sys
from PIL import Image
fs=sys.argv[2:];n=len(fs)
ims=[Image.open(f).convert('RGB').resize((300,650)) for f in fs]
W=Image.new('RGB',(310*n,650),'white')
for i,im in enumerate(ims):W.paste(im,(i*310,0))
W.save(sys.argv[1])
