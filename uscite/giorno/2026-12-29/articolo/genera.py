# Articolo CustomerPA del 29/12/2026 – ritardi nel pagamento delle bollette (Eurostat ilc_mdes07, agg. 16/12/2026)
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
def f1(v): return f"{v:.1f}".replace('.', ',')
BS, BLU, ITA, GR, GL = '#1a3a5c', '#1d4ed8', '#e8a020', '#9ca3af', '#e5e7eb'
FONT = "font-family=\"'Segoe UI',system-ui,sans-serif\""

anni = list(range(2017, 2026))
it = [4.8, 4.5, 4.5, 6.0, 6.5, 5.0, 4.1, 4.5, 5.9]
ue = [7.3, 6.8, 6.2, 6.5, 6.4, 6.9, 6.9, 6.9, 7.0]
paesi = {'Grecia':31.9,'Romania':17.7,'Bulgaria':17.2,'Spagna':9.2,'Irlanda':8.8,'Cipro':8.2,'Francia':8.0,'Finlandia':7.6,
 'Croazia':7.3,'Ungheria':6.3,'Italia':5.9,'Slovacchia':5.8,'Estonia':5.7,'Lettonia':5.6,'Slovenia':5.4,'Lussemburgo*':4.7,
 'Austria':4.7,'Germania':4.6,'Malta':4.5,'Svezia':4.4,'Lituania*':4.1,'Belgio':4.0,'Portogallo':3.6,'Danimarca':2.8,
 'Polonia':2.6,'Cechia':2.4,'Paesi Bassi':2.2}
assert len(paesi) == 27
gruppi = [('Tutta la popolazione',5.9,7.0),('Sotto la soglia di povertà',12.0,16.8),('Sopra la soglia di povertà',4.5,5.1),
 ('Famiglie con figli a carico',8.2,9.1),('Famiglie senza figli a carico',4.0,5.0),('Un adulto con figli',10.3,13.5),
 ('Due adulti con 3 o più figli',11.4,13.1),('Un adulto di 65 anni e più',3.6,4.8)]

def linee():
    W,H,l,r,t,b = 720,340,44,110,20,36
    x=lambda i: l+i*(W-l-r)/(len(anni)-1); y=lambda v: t+(8-v)*(H-t-b)/8
    s=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Popolazione in famiglie in ritardo con le bollette, Italia e UE-27, 2017-2025" {FONT}>']
    for g in range(0,9,2):
        s.append(f'<line x1="{l}" x2="{W-r}" y1="{y(g):.1f}" y2="{y(g):.1f}" stroke="{GL}"/><text x="{l-8}" y="{y(g)+4:.1f}" text-anchor="end" font-size="11.5" fill="#6b7280">{g}%</text>')
    for i,a in enumerate(anni):
        s.append(f'<text x="{x(i):.1f}" y="{H-12}" text-anchor="middle" font-size="11.5" fill="#6b7280">{a}</text>')
    for serie,col in ((ue,BS),(it,ITA)):
        s.append(f'<polyline points="{" ".join(f"{x(i):.1f},{y(v):.1f}" for i,v in enumerate(serie))}" fill="none" stroke="{col}" stroke-width="3"/>')
        for i,v in enumerate(serie): s.append(f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="3.5" fill="{col}"/>')
    lab=lambda xx,yy,txt,col,anc='start': f'<text x="{xx:.1f}" y="{yy:.1f}" text-anchor="{anc}" font-size="12" font-weight="700" fill="{col}" stroke="#fff" stroke-width="4" paint-order="stroke">{txt}</text>'
    s.append(lab(x(8)+10,y(7.0)+4,'UE 7,0%',BS)); s.append(lab(x(8)+10,y(5.9)+4,'Italia 5,9%',ITA))
    s.append(lab(x(4),y(6.5)-10,'6,5%',ITA,'middle')); s.append(lab(x(6),y(4.1)+20,'4,1%',ITA,'middle'))
    s.append(lab(x(0),y(7.3)-10,'7,3%',BS,'middle')); s.append(lab(x(0),y(4.8)+20,'4,8%',ITA,'middle'))
    s.append('</svg>'); return ''.join(s)

def classifica():
    righe=sorted(list(paesi.items())+[('Media UE-27',7.0)], key=lambda kv:-kv[1])
    W,rh,l,r,t=720,20,170,50,6; H=t+rh*len(righe)+26; vmax=35
    sx=lambda v: l+v/vmax*(W-l-r)
    s=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Popolazione in famiglie in ritardo con le bollette nei Paesi UE, 2025" {FONT}>']
    for g in range(0,36,5):
        s.append(f'<line x1="{sx(g):.1f}" x2="{sx(g):.1f}" y1="{t}" y2="{H-20}" stroke="{GL}"/><text x="{sx(g):.1f}" y="{H-6}" text-anchor="middle" font-size="11.5" fill="#6b7280">{g}</text>')
    for i,(n,v) in enumerate(righe):
        yy=t+i*rh; col=ITA if n=='Italia' else (BS if n.startswith('Media') else GR); fw='700' if col!=GR else '400'
        s.append(f'<text x="{l-8}" y="{yy+14}" text-anchor="end" font-size="12" fill="#374151" font-weight="{fw}">{n}</text>')
        s.append(f'<rect x="{l}" y="{yy+3}" width="{sx(v)-l:.1f}" height="14" rx="2" fill="{col}"/>')
        s.append(f'<text x="{sx(v)+5:.1f}" y="{yy+14}" font-size="11.5" fill="#374151" font-weight="{fw}">{f1(v)}</text>')
    s.append('</svg>'); return ''.join(s)

def gruppi_svg():
    W,l,r,t,gh=720,230,50,6,40; H=t+gh*len(gruppi)+24; vmax=18
    sx=lambda v: l+v/vmax*(W-l-r)
    s=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Popolazione in famiglie in ritardo con le bollette per tipo di famiglia, Italia e UE-27, 2025" {FONT}>']
    for g in range(0,19,3):
        s.append(f'<line x1="{sx(g):.1f}" x2="{sx(g):.1f}" y1="{t}" y2="{H-20}" stroke="{GL}"/><text x="{sx(g):.1f}" y="{H-6}" text-anchor="middle" font-size="11.5" fill="#6b7280">{g}</text>')
    for i,(n,a,b) in enumerate(gruppi):
        yy=t+i*gh
        s.append(f'<text x="{l-8}" y="{yy+22}" text-anchor="end" font-size="12" fill="#374151">{n}</text>')
        for k,(v,col) in enumerate(((a,ITA),(b,BS))):
            y0=yy+4+k*16
            s.append(f'<rect x="{l}" y="{y0}" width="{sx(v)-l:.1f}" height="13" rx="2" fill="{col}"/><text x="{sx(v)+5:.1f}" y="{y0+11}" font-size="11.5" fill="#374151" font-weight="{"700" if k==0 else "400"}">{f1(v)}</text>')
    s.append('</svg>'); return ''.join(s)

FONTE='Fonte: Eurostat, dataset ilc_mdes07. Elaborazione: Andrea Troisi · CustomerPA · Troisi Ricerche.'
def fig(titolo, sub, leg, svg, cap):
    lg=''.join(f'<span><i style="background:{c}"></i>{n}</span>' for n,c in leg)
    return f'<figure class="ti-chart">\n<div class="ti-chart-title">{titolo}</div>\n<div class="ti-chart-sub">{sub}</div>\n<div class="ti-legend">{lg}</div>\n{svg}\n<figcaption>{cap}</figcaption>\n</figure>'

g1=fig("Ritardi nel pagamento delle bollette: Italia e media UE","Persone che vivono in famiglie in ritardo con le bollette negli ultimi 12 mesi per difficoltà economiche, % della popolazione, 2017-2025",[('Italia',ITA),('Media UE-27',BS)],linee(),FONTE)
g2=fig("Ritardi nel pagamento delle bollette nei Paesi dell&#8217;Unione","Persone che vivono in famiglie in ritardo con le bollette negli ultimi 12 mesi, % della popolazione, 2025",[('Italia',ITA),('Media UE',BS),('Altri Paesi UE',GR)],classifica(),"* Lussemburgo: rottura di serie; Lituania: dato provvisorio, secondo Eurostat. "+FONTE)
g3=fig("Chi resta indietro con le bollette","Persone che vivono in famiglie in ritardo con le bollette per condizione economica e tipo di famiglia, % del gruppo, 2025",[('Italia',ITA),('Media UE-27',BS)],gruppi_svg(),"Soglia di povertà: 60% del reddito disponibile equivalente mediano nazionale. Figli a carico: under 18 e giovani di 18-24 anni inattivi che vivono con almeno un genitore. "+FONTE)

html=f'''<div class="tr-art">
<p>Per chi gestisce acqua, energia, gas o rifiuti, il ritardo nel pagamento di una bolletta è il primo segnale che un servizio essenziale sta diventando difficile da sostenere per una famiglia. Le statistiche europee sul reddito e le condizioni di vita (EU-SILC) lo misurano chiedendo se, negli ultimi dodici mesi, la famiglia non è riuscita a pagare in tempo le utenze per difficoltà economiche. Eurostat ha pubblicato i dati del 2025 il 16 dicembre.</p>
<p>Nel 2025 in Italia il <strong>5,9% delle persone</strong> vive in una famiglia che è rimasta indietro con le bollette. Nel 2024 era il 4,5%: un aumento di 1,4 punti in un anno, che porta il dato al livello più alto dal 2021. La media dell&#8217;Unione è il 7,0%, quasi ferma rispetto al 6,9% del 2024. Tra le persone sotto la soglia di povertà la quota italiana sale dal 9,6% al <strong>12,0%</strong>.</p>
<div class="ti-kpi">
<div><b>5,9%</b><span>persone in famiglie in ritardo con le bollette, Italia 2025 (UE 7,0%)</span></div>
<div><b>+1,4 punti</b><span>rispetto al 2024 (4,5%): il valore più alto dal 2021</span></div>
<div><b>12,0%</b><span>tra le persone sotto la soglia di povertà, Italia 2025 (era il 9,6%)</span></div>
</div>
<h2>Ancora sotto la media europea, ma la distanza si riduce</h2>
<p>Dal 2017 l&#8217;Italia è sotto la media UE in tutti gli anni tranne il 2021, quando la supera di un decimo (6,5% contro 6,4%). Il dato italiano era al 4,8% nel 2017, è salito al 6,0% nel 2020 e al 6,5% nel 2021, poi è sceso fino al 4,1% del 2023. Nel 2024 e nel 2025 è tornato a crescere. La distanza dalla media europea, che nel 2023 era di 2,8 punti, nel 2025 è di 1,1 punti.</p>
<p>I dati non dicono perché le famiglie restino indietro: l&#8217;indagine registra il ritardo e la sua causa economica dichiarata, non l&#8217;importo delle bollette né il tipo di utenza. Un confronto utile, dallo stesso dataset del 16 dicembre, è la quota di persone che non riescono a riscaldare adeguatamente la casa: in Italia è l&#8217;8,6% nel 2025, come nel 2024, contro l&#8217;8,8% della media UE (dataset ilc_mdes01).</p>
{g1}
<h2>L&#8217;Italia in Europa: undicesima su 27</h2>
<p>Ordinando i Paesi dal valore più alto al più basso, l&#8217;Italia è undicesima su 27. La Grecia è un caso a parte, con il 31,9%; seguono Romania (17,7%) e Bulgaria (17,2%), poi Spagna (9,2%), Irlanda (8,8%), Cipro (8,2%) e Francia (8,0%). La Germania è al 4,6%. I valori più bassi sono nei Paesi Bassi (2,2%), in Cechia (2,4%) e in Polonia (2,6%).</p>
{g2}
<h2>Più esposti i poveri e le famiglie con figli</h2>
<p>Il ritardo con le bollette segue il reddito. In Italia lo dichiara il 12,0% delle persone sotto la soglia di povertà e il 4,5% di quelle sopra; nell&#8217;Unione i valori sono 16,8% e 5,1%. Rispetto al 2024 la quota cresce in entrambi i gruppi: dal 9,6% al 12,0% sotto la soglia, dal 3,3% al 4,5% sopra.</p>
<p>Pesa anche la composizione della famiglia. Vive in una famiglia in ritardo l&#8217;8,2% delle persone in famiglie con figli a carico, contro il 4,0% di quelle senza figli. I valori più alti riguardano le famiglie con un solo adulto e figli (10,3%) e le coppie con tre o più figli (11,4%). Gli anziani che vivono soli sono al 3,6%. In tutti i gruppi considerati il dato italiano resta sotto la media UE.</p>
{g3}
<h2>Cosa significa per chi gestisce servizi pubblici</h2>
<p>Per un gestore di servizi locali la morosità non è solo un problema di bilancio: è un indicatore di accessibilità economica del servizio. Il dato del 2025 suggerisce di guardare con attenzione a tre aspetti. Il primo è la tendenza: dopo due anni di calo, la quota è risalita per il secondo anno consecutivo. Il secondo è la concentrazione: nuclei monogenitore, famiglie numerose e famiglie a basso reddito hanno quote vicine al doppio della media. Il terzo è la misura: rateizzazioni, bonus sociali e tariffe agevolate funzionano se raggiungono queste famiglie, e incrociare i dati di morosità con quelli sulle agevolazioni permette di verificarlo.</p>
<p>In sintesi: nel 2025 il 5,9% delle persone in Italia vive in famiglie in ritardo con le bollette, contro il 4,5% del 2024 e il 7,0% della media UE. Tra le persone sotto la soglia di povertà la quota è del 12,0%.</p>
<aside class="ti-box"><strong>Metodo e fonti</strong>
<p>Dati Eurostat dall&#8217;indagine europea sul reddito e le condizioni di vita (EU-SILC), dataset <a href="https://ec.europa.eu/eurostat/databrowser/view/ilc_mdes07/default/table" target="_blank" rel="noopener">ilc_mdes07</a> (Arrears on utility bills), aggiornato il 16 dicembre 2026. L&#8217;indicatore è la quota di persone che vivono in famiglie che negli ultimi 12 mesi non hanno pagato in tempo, per difficoltà economiche, le bollette di riscaldamento, elettricità, gas, acqua e simili. Confronto con <a href="https://ec.europa.eu/eurostat/databrowser/view/ilc_mdes01/default/table" target="_blank" rel="noopener">ilc_mdes01</a> (Inability to keep home adequately warm), stesso aggiornamento. Soglia di povertà: 60% del reddito disponibile equivalente mediano nazionale. I valori sono stime campionarie arrotondate a un decimale. Le posizioni sono calcolate sui 27 Paesi UE con dato 2025; per la Lituania il dato è provvisorio, per il Lussemburgo Eurostat segnala una rottura di serie.</p>
</aside>
</div>'''

meta={'title':"Bollette: nel 2025 il 5,9% degli italiani vive in famiglie in ritardo con i pagamenti, era il 4,5%. In Europa il 7,0%",
 'slug':'ritardi-pagamento-bollette-italia-europa-2025','date':'2026-12-29T00:01:00','status':'publish',
 'excerpt':"Nel 2025 il 5,9% delle persone in Italia vive in una famiglia rimasta indietro con le bollette, contro il 4,5% del 2024 e il 7,0% della media UE. Tra chi è sotto la soglia di povertà la quota sale al 12,0%.",
 'categories':[3,24],'comment_status':'closed','ping_status':'closed'}
open(os.path.join(D,'contenuto.html'),'w').write(html)
json.dump(meta,open(os.path.join(D,'meta.json'),'w'),ensure_ascii=False,indent=1)
testo=re.sub(r'<svg.*?</svg>','',html,flags=re.S); testo=re.sub(r'<[^>]+>',' ',testo)
print('parole',len(testo.split()),'svg',html.count('<svg'))
