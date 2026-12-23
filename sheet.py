import sys;from PIL import Image
S=sys.argv[1];vs=sys.argv[2].split(',');W=int(sys.argv[3]) if len(sys.argv)>3 else 720
ims=[Image.open(f'render/{S}_{v}.jpg') for v in vs]
ims=[i.resize((W,int(i.height*W/i.width))) for i in ims];h=max(i.height for i in ims);n=2
o=Image.new('RGB',(W*n,h*((len(ims)+1)//2)))
for k,i in enumerate(ims):o.paste(i,(k%n*W,k//n*h))
o.save('preview/sh.jpg',quality=88)
