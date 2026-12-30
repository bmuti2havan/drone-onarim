# uzun çekimi yan yana sütunlara böler
import sys
from PIL import Image
def bol(ad,cik,yuk=1700):
    i=Image.open(ad).convert('RGB');n=-(-i.height//yuk);o=Image.new('RGB',(n*(i.width+16)-16,min(yuk,i.height)),'white')
    for k in range(n):o.paste(i.crop((0,k*yuk,i.width,min(i.height,(k+1)*yuk))),(k*(i.width+16),0))
    o.save(cik,quality=88);print(cik,o.size)
for a in sys.argv[1:]:bol(f'ek/{a}.png',f'ek/{a}_k.jpg')
