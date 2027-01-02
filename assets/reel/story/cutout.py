from rembg import remove,new_session
from PIL import Image
import numpy as np
from scipy import ndimage as nd
s=new_session('bria-rmbg')
B={'c19':(19,(100,0,960,792)),'c13':(13,(500,40,1340,1080)),'c18':(18,(270,60,1110,900)),'c22':(22,(760,60,1740,1566))}
for k,(n,b) in B.items():
    im=Image.open(f'dl/n{n}.jpg').crop(b);o=remove(im,session=s);a=np.array(o)
    l,c=nd.label(a[...,3]>60);
    if c>1: big=1+np.argmax(nd.sum(np.ones_like(l),l,range(1,c+1)));a[...,3]=np.where(nd.binary_dilation(l==big,iterations=3),a[...,3],0)
    o=Image.fromarray(a);o=o.crop(o.getbbox());o.save(k+'.png');print(k,o.size)
S=Image.new('RGB',(1600,420),(90,120,160))
for i,k in enumerate(B): o=Image.open(k+'.png');o.thumbnail((395,415));S.paste(o,(i*400,0),o)
S.save('dl/co.jpg')
