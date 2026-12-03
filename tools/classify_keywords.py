#!/usr/bin/env python3
"""volume-naver CSV를 규칙 기반으로 의도·Flapfx 랜딩 페이지·블로그 적합도로 분류한다. 출력: research/keywords/keyword-universe.csv"""
import csv,re,sys,os,collections
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=sys.argv[1] if len(sys.argv)>1 else os.path.join(ROOT,'research/keywords/volume-naver-2026-12-03.csv')
REL=re.compile(r'환율|환전|여행|경비|물가|항공|비행기|직구|관세|관부가세|통관|합산과세|면세|한국돈|원화|트래블')
NOISE=re.compile(r'물갈이|물값|물가지수|물가상승|상승률|물가지표|발표|pce|쇼크|이민|세금계산서|경비처리|경비정산|비과세|지원금|경비 지원|자유화|유심|숙소|신생아|아기|메이플|주가|증시|선물|코인|eth|사마귀|벼잎|알락|제주')
CUR=[('JPY',r'엔|일본|도쿄|오사카|후쿠오카|삿포로'),('AUD',r'호주'),('HKD',r'홍콩'),('CAD',r'캐나다'),('SGD',r'싱가포르'),('TWD*',r'대만'),('VND*',r'베트남|다낭|^동 환전|^동환전'),('THB',r'바트|태국|방콕'),('EUR',r'유로|유럽|파리|프랑스'),('CNH',r'위안|중국'),('USD',r'달러|미국|뉴욕')]
CTY=[('JPN',r'일본|도쿄|오사카|후쿠오카|삿포로'),('THA',r'태국|방콕'),('VNM',r'베트남|다낭'),('USA',r'미국|뉴욕'),('FRA',r'파리|프랑스'),('SGP',r'싱가포르'),('TWN*',r'대만'),('',r'유럽|해외|나라')]
def pick(table,k):
    for code,p in table:
        if re.search(p,k): return code
    return ''
def classify(k):
    if NOISE.search(k) or not REL.search(k): return ('noise','', '')
    if re.search(r'관세사|관세법인|관세사무소|관세청 채용|^관세$|관세율표|미국 관세|트럼프|상호관세',k): return ('noise','','')
    if re.search(r'직구사이트|직구 사이트|^해외직구$|^직구$',k): return ('E_직구세금','직구-사이트·일반','/calc')
    if re.search(r'직구|관세|관부가세|통관|합산과세|면세|과세환율',k):
        if re.search(r'합산과세',k): s='직구-합산과세'
        elif re.search(r'목록통관|일반통관|간이통관',k): s='직구-통관규칙'
        elif re.search(r'납부|조회|환급|신고|내는|언제내',k): s='직구-납부절차'
        elif re.search(r'블랙프라이데이|사이버먼데이|광군제',k): s='직구-시즌'
        elif re.search(r'계산',k): s='직구-세금계산'
        else: s='직구-면세기준'
        return ('E_직구세금',s,'/calc')
    if re.search(r'항공|비행기',k):
        if re.search(r'대한항공|아시아나|진에어|제주항공|티웨이|에어부산|이스타|마일리지|항공사|항공편|항공주|항공기|^항공$|^비행기$',k): return ('noise','','')
        if re.search(r'싼 시기|싼시기|싸게|저렴|싼 달|싼달|비수기|성수기|언제',k): s='항공-싼시기'
        elif re.search(r'최저가|사이트|검색|알림|특가|땡처리',k): s='항공-최저가검색'
        else: s='항공-예약(거래의도)'
        return ('D_항공권·여행시기',s,'/flights')
    if re.search(r'경비|예산|물가',k):
        s='여행-경비' if re.search(r'경비|예산',k) else '여행-물가비교'
        c=pick(CTY,k); return ('C_여행물가·경비',s,f'/prices/{c}' if c and not c.endswith('*') else ('/prices' if not c else f'GAP:{c}'))
    if re.search(r'언제',k): return ('D_항공권·여행시기','여행-시기','/flights')
    if re.search(r'한국돈|원화|계산',k): s='환산'
    elif re.search(r'전망|예상|떨어지는|오르는|이유',k): s='환율-전망(예측의도)'
    elif re.search(r'트래블|트레블|하나은행|신한|국민은행|우리은행|농협|외환은행|기업은행|토스|카드',k): s='환전-은행·카드(브랜드)'
    elif re.search(r'수수료|우대|은행|어디서|공항|환전소|방법|팁|단위|권종|싸게|하는법|하는 법',k): s='환전-방법·수수료'
    elif re.search(r'시기|타이밍|낮을때',k): s='환전-시기'
    else: s='환율-조회'
    c=pick(CUR,k)
    lp=f'/currencies/{c}' if c and not c.endswith('*') else ('/currencies' if not c else f'GAP:{c}')
    return ('A_환전·환율',s,lp)
BLOG_LOW={'환율-조회','항공-최저가검색','항공-예약(거래의도)','직구-사이트·일반'}
def blog_fit(k,sub):
    if sub in BLOG_LOW: return 'low'
    if sub=='환산' and not re.search(r'방법|얼마인|차이',k): return 'low'
    if re.search(r'^환율 계산기$|^관세 계산기$|^관부가세 계산기$',k): return 'low'
    if sub in ('환율-전망(예측의도)','환전-은행·카드(브랜드)'): return 'caution'
    return 'high'
rows=list(csv.DictReader(open(SRC,encoding='utf-8')))
out=[];seen=set()
for r in rows:
    k=r['keyword'];key=r['keyword_nospace']
    if key in seen: continue
    seen.add(key)
    cl,sub,lp=classify(k)
    if cl=='noise': continue
    out.append({'keyword':k,'source':'input' if r['is_input']=='True' else 'related','cluster':cl,'sub_intent':sub,
      'monthly_pc':r['monthly_pc'],'monthly_mobile':r['monthly_mobile'],'monthly_total':int(r['monthly_total_sortable']),
      'ad_comp_idx':r['comp_idx'],'flapfx_landing':lp,'blog_fit':blog_fit(k,sub),'collected_at':r['collected_at']})
out.sort(key=lambda x:-x['monthly_total'])
dst=os.path.join(ROOT,'research/keywords/keyword-universe.csv')
with open(dst,'w',newline='',encoding='utf-8') as w:
    wr=csv.DictWriter(w,fieldnames=list(out[0])); wr.writeheader(); wr.writerows(out)
print('kept',len(out),'of',len(rows))
