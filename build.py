import base64,sys
src,out,url,key=sys.argv[1:5]
s=open(src).read()
d='/'.join(src.split('/')[:-1])
c='data:image/jpeg;base64,'+base64.b64encode(open(d+'/cover.jpg','rb').read()).decode()
l='data:image/png;base64,'+base64.b64encode(open(d+'/logo.png','rb').read()).decode()
s=s.replace('url(cover.jpg)','var(--cover)').replace('src="logo.png"','src="'+l+'"')
s=s.replace(':root{color-scheme:dark;',':root{--cover:url('+c+');color-scheme:dark;',1)
s=s.replace("const SB={url:'',key:''};","const SB={url:%r,key:%r};"%(url,key))
tag='<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.119.2/dist/umd/supabase.js"></script>\n'
s=s.replace('<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator',tag+'<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator',1)
assert 'cover.jpg' not in s and 'logo.png' not in s and 'supabase.js' in s
open(out,'w').write(s)
