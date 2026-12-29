# Articolo BenessereOrganizzativo del 30/12/2026 – divario occupazionale per disabilità (Eurostat hlth_dlm200, EU-SILC, agg. 16/12/2026)
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
def f1(v): return f"{v:.1f}".replace('.', ',')
UE, ALT, ITA, GL = '#1a7a6b', '#3dbfab', '#e8a020', '#e5e7eb'
FONT = "font-family=\"'Segoe UI',system-ui,sans-serif\""
gap = {'Romania':45.4,'Lituania*':42.8,'Croazia':39.7,'Grecia':35.9,'Polonia*':35.0,'Belgio':34.7,'Bulgaria':33.2,'Irlanda':30.5,'Malta':30.1,
 'Italia':25.1,'Portogallo':24.5,'Ungheria':24.3,'Paesi Bassi':24.3,'Cipro':23.9,'Cechia':23.8,'Danimarca':23.5,'Germania':23.0,'Spagna':22.6,
 'Svezia':22.6,'Francia':21.6,'Slovacchia':20.7,'Finlandia':20.5,'Lettonia':19.8,'Austria':18.8,'Estonia':16.0,'Slovenia':15.7}
assert len(gap) == 26
grp = [('Tutte le limitazioni',25.1,24.2),('Limitazioni moderate',14.6,16.0),('Limitazioni gravi',43.4,46.1),('Uomini',29.0,27.1),('Donne',20.5,20.9)]
anni = list(range(2014,2026))
it_s = [13.2,13.2,13.9,14.2,14.9,16.9,14.9,14.9,14.0,15.9,25.1,25.1]
ue_s = [22.7,23.8,24.2,23.5,23.5,24.4,24.4,23.1,21.4,21.4,24.0,24.2]

def classifica():
    righe=sorted(list(gap.items())+[('Media UE-27',24.2)], key=lambda kv:-kv[1])
    W,rh,l,r,t=720,20,170,50,6; H=t+rh*len(righe)+26; vmax=50
    sx=lambda v: l+v/vmax*(W-l-r)
    s=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Divario occupazionale per disabilità nei Paesi UE, 2025" {FONT}>']
    for g in range(0,51,10):
        s.append(f'<line x1="{sx(g):.1f}" x2="{sx(g):.1f}" y1="{t}" y2="{H-20}" stroke="{GL}"/><text x="{sx(g):.1f}" y="{H-6}" text-anchor="middle" font-size="11.5" fill="#6b7280">{g}</text>')
    for i,(n,v) in enumerate(righe):
        yy=t+i*rh; col=ITA if n=='Italia' else (UE if n.startswith('Media') else ALT); fw='700' if col!=ALT else '400'
        s.append(f'<text x="{l-8}" y="{yy+14}" text-anchor="end" font-size="12" fill="#374151" font-weight="{fw}">{n}</text>')
        s.append(f'<rect x="{l}" y="{yy+3}" width="{sx(v)-l:.1f}" height="14" rx="2" fill="{col}"/>')
        s.append(f'<text x="{sx(v)+5:.1f}" y="{yy+14}" font-size="11.5" fill="#374151" font-weight="{fw}">{f1(v)}</text>')
    s.append('</svg>'); return ''.join(s)

def gruppi():
    W,l,r,t,gh=720,180,50,6,42; H=t+gh*len(grp)+24; vmax=50
    sx=lambda v: l+v/vmax*(W-l-r)
    s=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Divario occupazionale per disabilità per gravità della limitazione e sesso, Italia e UE-27, 2025" {FONT}>']
    for g in range(0,51,10):
        s.append(f'<line x1="{sx(g):.1f}" x2="{sx(g):.1f}" y1="{t}" y2="{H-20}" stroke="{GL}"/><text x="{sx(g):.1f}" y="{H-6}" text-anchor="middle" font-size="11.5" fill="#6b7280">{g}</text>')
    for i,(n,a,b) in enumerate(grp):
        yy=t+i*gh
        s.append(f'<text x="{l-8}" y="{yy+22}" text-anchor="end" font-size="12" fill="#374151">{n}</text>')
        for k,(v,col) in enumerate(((a,ITA),(b,UE))):
            y0=yy+4+k*16
            s.append(f'<rect x="{l}" y="{y0}" width="{sx(v)-l:.1f}" height="13" rx="2" fill="{col}"/><text x="{sx(v)+5:.1f}" y="{y0+11}" font-size="11.5" fill="#374151" font-weight="{"700" if k==0 else "400"}">{f1(v)}</text>')
    s.append('</svg>'); return ''.join(s)

def linee():
    W,H,l,r,t,b = 720,320,44,110,20,36
    x=lambda a: l+(a-2014)*(W-l-r)/11; y=lambda v: t+(30-v)*(H-t-b)/20
    s=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Divario occupazionale per disabilità, Italia e UE-27, 2014-2025" {FONT}>']
    for g in range(10,31,5):
        s.append(f'<line x1="{l}" x2="{W-r}" y1="{y(g):.1f}" y2="{y(g):.1f}" stroke="{GL}"/><text x="{l-8}" y="{y(g)+4:.1f}" text-anchor="end" font-size="11.5" fill="#6b7280">{g}</text>')
    for a in range(2014,2026,2):
        s.append(f'<text x="{x(a):.1f}" y="{H-12}" text-anchor="middle" font-size="11.5" fill="#6b7280">{a}</text>')
    xb=(x(2023)+x(2024))/2
    s.append(f'<line x1="{xb:.1f}" x2="{xb:.1f}" y1="{t}" y2="{H-b}" stroke="#9ca3af" stroke-dasharray="4 4"/><text x="{xb-6:.1f}" y="{t+10}" text-anchor="end" font-size="11" fill="#6b7280">rottura di serie per l’Italia</text>')
    for serie,col in ((ue_s,UE),(it_s,ITA)):
        pts=list(zip(anni,serie))
        for seg in (pts[:10],pts[10:]) if col==ITA else (pts,):
            s.append(f'<polyline points="{" ".join(f"{x(a):.1f},{y(v):.1f}" for a,v in seg)}" fill="none" stroke="{col}" stroke-width="3"/>')
        for a,v in pts: s.append(f'<circle cx="{x(a):.1f}" cy="{y(v):.1f}" r="3.5" fill="{col}"/>')
    lab=lambda xx,yy,txt,col,anc='start': f'<text x="{xx:.1f}" y="{yy:.1f}" text-anchor="{anc}" font-size="12" font-weight="700" fill="{col}" stroke="#fff" stroke-width="4" paint-order="stroke">{txt}</text>'
    s.append(lab(x(2025)+10,y(25.1)-4,'Italia 25,1',ITA)); s.append(lab(x(2025)+10,y(24.2)+14,'UE 24,2',UE))
    s.append(lab(x(2014)+6,y(13.2)+20,'13,2',ITA)); s.append(lab(x(2014)+6,y(22.7)-10,'22,7',UE))
    s.append(lab(x(2023),y(15.9)+20,'15,9',ITA,'middle'))
    s.append('</svg>'); return ''.join(s)

FONTE='Elaborazione: Andrea Troisi · BenessereOrganizzativo · Troisi Ricerche.'
def fig(titolo, sub, leg, svg, cap):
    lg=''.join(f'<span><i style="background:{c}"></i>{n}</span>' for n,c in leg)
    return f'<figure class="ti-chart">\n<div class="ti-chart-title">{titolo}</div>\n<div class="ti-chart-sub">{sub}</div>\n<div class="ti-legend">{lg}</div>\n{svg}\n<figcaption>{cap}</figcaption></figure>'

g1=fig("Divario occupazionale per disabilità nei Paesi UE, 2025","punti percentuali tra il tasso di occupazione delle persone senza e con limitazioni nelle attività, 20-64 anni",[('Italia',ITA),('Media UE-27',UE),('Altri Paesi',ALT)],classifica(),"Fonte: Eurostat, dataset hlth_dlm200, anno 2025. * Lituania: dato provvisorio; Polonia: bassa affidabilità, secondo Eurostat. Lussemburgo: dato 2025 non disponibile. "+FONTE)
g2=fig("Il divario per gravità della limitazione e per sesso, 2025","punti percentuali, persone di 20-64 anni",[('Italia',ITA),('Media UE-27',UE)],gruppi(),"Fonte: Eurostat, dataset hlth_dlm200, anno 2025. Il divario per sesso confronta uomini (o donne) con e senza limitazioni. "+FONTE)
g3=fig("Il divario occupazionale per disabilità, 2014-2025","punti percentuali, persone di 20-64 anni con limitazioni moderate o gravi",[('Italia',ITA),('Media UE-27',UE)],linee(),"Fonte: Eurostat, dataset hlth_dlm200. Per l’Italia Eurostat segnala una rottura di serie nel 2024: i valori dal 2024 non sono confrontabili con quelli degli anni precedenti. Dato UE 2021: stima. "+FONTE)

html=f'''<p>Nel 2025 in Italia il tasso di occupazione delle persone tra 20 e 64 anni con limitazioni nelle attività per motivi di salute è inferiore di 25,1 punti percentuali a quello delle persone senza limitazioni. Nella media UE il divario è di 24,2 punti. L’Italia è decima su 26 Paesi con dato disponibile, dal divario più ampio.</p>

<style>.tr-art .ti-kpi{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:1.4em 0 1.8em}}.tr-art .ti-kpi div{{background:#f8f9fa;border:1px solid #e5e7eb;border-radius:10px;padding:14px 16px}}.tr-art .ti-kpi b{{display:block;font-size:1.6rem;line-height:1.1;color:#1a7a6b;font-weight:800}}.tr-art .ti-kpi span{{display:block;font-size:.78rem;color:#6b7280;margin-top:4px;line-height:1.35}}.tr-art .ti-chart{{margin:1.8em 0 2em;background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:18px 18px 12px}}.tr-art .ti-chart-title{{font-size:1rem;font-weight:800;color:#1a7a6b;line-height:1.3}}.tr-art .ti-chart-sub{{font-size:.8rem;color:#6b7280;margin:2px 0 10px}}.tr-art .ti-chart svg{{width:100%;height:auto;display:block;overflow:visible;font-family:'Segoe UI',system-ui,sans-serif}}.tr-art .ti-chart figcaption{{font-size:.74rem;color:#6b7280;border-top:1px solid #e5e7eb;margin-top:10px;padding-top:8px;line-height:1.45}}.tr-art .ti-legend{{display:flex;flex-wrap:wrap;gap:14px;font-size:.78rem;color:#374151;margin-bottom:6px}}.tr-art .ti-legend i{{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:5px;vertical-align:-1px}}.tr-art .ti-box{{background:#f8f9fa;border-left:4px solid #e8a020;border-radius:6px;padding:16px 18px;margin:2em 0 1em;font-size:.9rem;line-height:1.6;color:#374151}}.tr-art .ti-box strong{{display:block;color:#1a7a6b;margin-bottom:4px}}.tr-art table.ti-tab{{border-collapse:collapse;width:100%;font-size:.88rem;margin:1.2em 0}}.tr-art table.ti-tab th,.tr-art table.ti-tab td{{border-bottom:1px solid #e5e7eb;padding:7px 8px;text-align:left}}.tr-art table.ti-tab th{{color:#1a7a6b}}</style>

<div class="tr-art">
<p>Con l’aggiornamento del 16 dicembre 2026 Eurostat pubblica per il 2025 il divario occupazionale per disabilità, calcolato sull’indagine europea sul reddito e le condizioni di vita (EU-SILC) e usato per seguire la strategia europea sui diritti delle persone con disabilità. L’indicatore confronta il tasso di occupazione di chi dichiara di essere limitato da almeno sei mesi, per problemi di salute, nelle attività che le persone svolgono abitualmente, con quello di chi non ha limitazioni.</p>
<p>In Italia la distanza è di <strong>25,1 punti percentuali</strong>, come nel 2024; nella media UE è di <strong>24,2 punti</strong> (24,0 nel 2024). Per le persone con limitazioni gravi il divario italiano sale a <strong>43,4 punti</strong>.</p>
<div class="ti-kpi">
<div><b>25,1 punti</b><span>divario occupazionale per disabilità, Italia 2025, persone di 20-64 anni (UE 24,2)</span></div>
<div><b>10ª su 26</b><span>posizione dell’Italia tra i Paesi UE con dato 2025, dal divario più ampio</span></div>
<div><b>43,4 punti</b><span>divario per le persone con limitazioni gravi, Italia 2025 (UE 46,1)</span></div>
</div>
<h2>L’Italia poco sopra la media europea</h2>
<p>I divari più ampi sono in Romania (45,4 punti), Lituania (42,8) e Croazia (39,7), seguite da Grecia (35,9), Polonia (35,0) e Belgio (34,7). L’Italia, con 25,1, è decima, subito prima di Portogallo (24,5), Ungheria e Paesi Bassi (24,3). La Germania è a 23,0, la Spagna a 22,6, la Francia a 21,6. I divari più contenuti sono in Austria (18,8), Estonia (16,0) e Slovenia (15,7).</p>
{g1}
<h2>Il peso della gravità e la differenza tra uomini e donne</h2>
<p>La distanza dipende molto dalla gravità della limitazione. Per chi ha limitazioni moderate il divario italiano è di 14,6 punti, sotto la media UE (16,0). Per chi ha limitazioni gravi arriva a 43,4 punti (UE 46,1).</p>
<p>Tra gli uomini il divario italiano è di 29,0 punti (UE 27,1), tra le donne di 20,5 (UE 20,9). Il divario più basso tra le donne non indica che le donne con limitazioni lavorino di più: dipende anche dal tasso di occupazione più basso delle donne senza limitazioni, che fa da termine di confronto.</p>
{g2}
<h2>Un confronto nel tempo da leggere con cautela</h2>
<p>Fino al 2023 il divario italiano era tra 13,2 e 16,9 punti, molto sotto la media UE, che oscillava tra 21,4 e 24,4. Dal 2024 il dato italiano è a 25,1 punti, ma per quell’anno Eurostat segnala una rottura di serie: il salto non va letto come un peggioramento, perché le stime prima e dopo il 2024 non sono confrontabili. Il confronto valido è quello con gli altri Paesi nello stesso anno e quello tra il 2024 e il 2025, quando il valore italiano è rimasto invariato.</p>
{g3}
<h2>Che cosa significa per un’organizzazione</h2>
<p>Un divario di 25 punti significa che, nella fascia tra 20 e 64 anni, lavora una quota di persone con limitazioni nelle attività molto più bassa che tra le altre. Per un datore di lavoro, pubblico o privato, il tema non si esaurisce negli obblighi di assunzione della legge 68/1999 sul collocamento mirato: riguarda anche la capacità di trattenere chi sviluppa una limitazione durante la vita lavorativa, cioè persone già in organico.</p>
<p>Gli strumenti sono noti: adattamento delle mansioni e delle postazioni, flessibilità degli orari, rientro graduale dopo assenze lunghe, una figura di riferimento interna. Nelle indagini di clima e nella valutazione dei rischi prevista dal D.Lgs. 81/2008 conviene chiedere esplicitamente se le persone con problemi di salute di lunga durata trovano le condizioni per continuare a lavorare, e leggere i risultati separatamente per questo gruppo.</p>
<aside class="ti-box"><strong>Metodo e fonti</strong>
<p>Fonte: Eurostat, indagine europea sul reddito e le condizioni di vita (EU-SILC), dataset <a href="https://ec.europa.eu/eurostat/databrowser/view/hlth_dlm200/default/table" target="_blank" rel="noopener">hlth_dlm200</a> (Disability employment gap by level of activity limitation and sex), aggiornato il 16 dicembre 2026. Il divario è la differenza, in punti percentuali, tra il tasso di occupazione delle persone di 20-64 anni senza limitazioni e quello delle persone con limitazioni nelle attività abituali, moderate o gravi, dovute a problemi di salute che durano da almeno sei mesi (indicatore GALI). La limitazione è dichiarata dall’intervistato. Per l’Italia Eurostat segnala una rottura di serie nel 2024; il dato UE 2021 è una stima. Lituania: dato 2025 provvisorio; Polonia: bassa affidabilità; Lussemburgo: dato 2025 non disponibile. Le posizioni sono calcolate sui 26 Paesi UE con dato 2025. I valori sono stime campionarie arrotondate a un decimale.</p>
</aside>
</div>'''

meta={'title':"Disabilità e lavoro: in Italia il tasso di occupazione delle persone con limitazioni è 25,1 punti sotto quello degli altri (UE 24,2)",
 'slug':'divario-occupazionale-disabilita-italia-europa-2025','date':'2026-12-30T00:01:00','status':'publish',
 'excerpt':"Nel 2025 in Italia il tasso di occupazione delle persone di 20-64 anni con limitazioni nelle attività per motivi di salute è 25,1 punti sotto quello di chi non ne ha, contro i 24,2 della media UE. Per le limitazioni gravi il divario sale a 43,4 punti.",
 'categories':[9,59],'comment_status':'closed','ping_status':'closed'}
open(os.path.join(D,'contenuto.html'),'w').write(html)
json.dump(meta,open(os.path.join(D,'meta.json'),'w'),ensure_ascii=False,indent=1)
testo=re.sub(r'<style.*?</style>','',html,flags=re.S); testo=re.sub(r'<svg.*?</svg>','',testo,flags=re.S); testo=re.sub(r'<[^>]+>',' ',testo)
print('parole',len(testo.split()),'svg',html.count('<svg'))
