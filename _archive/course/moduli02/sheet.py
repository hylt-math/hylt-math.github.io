from PIL import Image;import glob,sys
d=sys.argv[1] if len(sys.argv)>1 else '/home/user/w/moduli02/ft'
ims=[Image.open(f) for f in sorted(glob.glob(d+'/p-*.png'))];c=int(sys.argv[2]) if len(sys.argv)>2 else 3
w,h=ims[0].size;r=-(-len(ims)//c);o=Image.new('RGB',(w*c,h*r),'white')
for i,m in enumerate(ims): o.paste(m,((i%c)*w,(i//c)*h))
o.save(d+'/all.png')
