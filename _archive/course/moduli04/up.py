# python3 up.py n first last cols : ページを並べる
import sys,glob
from PIL import Image
a,b,c=map(int,sys.argv[1:4]);fs=sorted(glob.glob('pg/p-*.png'))[a-1:b]
im=[Image.open(f).convert('RGB') for f in fs];w,h=im[0].size;r=-(-len(im)//c)
o=Image.new('RGB',(c*w,r*h),'grey')
for i,m in enumerate(im):o.paste(m,((i%c)*w,(i//c)*h))
o.save(sys.argv[4])
