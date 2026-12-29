# Lê o site de reservas (público) e escreve dados.json para o www: datas dos avisos e preço de cada passeio.
# Se algo vier estranho, para com erro e NÃO mexe no arquivo: o www segue com o último dado bom.
import json,re,subprocess,sys,datetime as D
u='https://reservas.passeioempipa.com.br/'
h=subprocess.run(['curl','-sSf','--max-time','40','--retry','3','-A','Mozilla/5.0 (compatible; atualiza-www/1.0)',u],capture_output=True,check=True).stdout.decode('utf8')
d=json.loads(re.search(r'var DADOS = (\{.*\});',h).group(1)); vale=re.search(r"var VALE = '(\d{4}-\d\d-\d\d)'",h).group(1)
# passeio: (preço mínimo, preço máximo) aceitos
P={'554':(150,600),'538':(80,400),'545':(900,5000),'552':(50,250),'806':(250,800),'14418':(50,250),'596':(40,250),'29062':(150,700)}
preco={}
for k,(a,b) in P.items():
    i=h.find('product-card-%s '%k); assert i>0,'sem cartão '+k
    m=re.search(r'R\$(?:\s|&nbsp;)*([\d.]+),(\d\d)',h[i:i+12000]); assert m,'sem preço '+k
    v=int(m.group(1).replace('.','')); assert a<=v<=b,'preço fora do esperado %s %s'%(k,v)
    preco[k]=m.group(1)+('' if m.group(2)=='00' else ','+m.group(2))
for k,v in d.items():
    assert re.fullmatch(r'\d+',k) and set(v)<={'a','e','q','i'}
    for t in 'aeq':
        for x in v.get(t,[]): D.date.fromisoformat(x)
    if 'i' in v: assert len(v['i'])==3 and '<' not in v['i'][2]
novo={'vale':vale,'avisos':{k:d[k] for k in P if k in d},'preco':preco}
arq=sys.argv[1] if len(sys.argv)>1 else 'dados.json'
try: velho=json.load(open(arq,encoding='utf8'))
except Exception: velho=None
if velho==novo: print('nada mudou')
else: json.dump(novo,open(arq,'w',encoding='utf8'),ensure_ascii=False,indent=1); print('mudou')
print(preco)
