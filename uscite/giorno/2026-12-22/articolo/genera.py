# Genera l'articolo CustomerPA del 22/12/2026 (contenuto WordPress, senza blocco <style>:
# al momento della pubblicazione va anteposto il <style> identico all'ultimo articolo del sito, letto con context=edit).
import json, os
D = os.path.dirname(os.path.abspath(__file__))

def f1(v): return f"{v:.1f}".replace('.', ',')

BLU_SCURO, BLU, ITA, GRIGIO, GRIGIO_CH = '#1a3a5c', '#1d4ed8', '#e8a020', '#9aa3ad', '#e5e7eb'
FONT = "font-family=\"-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif\""

# --- Dati Eurostat edat_lfse_14 (wstatus=POP, 18-24 anni, %), aggiornato 30/10/2026
anni = list(range(2015, 2026))
it_T = [14.7, 13.8, 14.0, 14.3, 13.3, 14.2, 12.7, 11.5, 10.5, 9.8, 8.2]
ue_T = [11.0, 10.6, 10.5, 10.5, 10.1, 10.0, 9.7, 9.6, 9.6, 9.6, 9.1]
paesi = {  # 2025, totale
 'Croazia': (2.1, 'u'), 'Grecia': (3.0, ''), 'Irlanda': (3.6, ''), 'Polonia': (4.0, ''), 'Lussemburgo': (5.2, 'u'),
 'Slovenia': (5.5, ''), 'Lituania': (5.9, ''), 'Cechia': (6.1, ''), 'Portogallo': (6.1, ''), 'Svezia': (6.7, ''),
 'Slovacchia': (6.8, ''), 'Francia': (7.2, 'd'), 'Belgio': (7.3, ''), 'Paesi Bassi': (7.4, ''), 'Italia': (8.2, ''),
 'Malta': (8.6, ''), 'Bulgaria': (8.6, ''), 'Lettonia': (8.8, ''), 'Ungheria': (9.3, ''), 'Cipro': (9.8, ''),
 'Finlandia': (9.9, ''), 'Danimarca': (10.0, 'b'), 'Austria': (10.0, ''), 'Estonia': (10.2, ''), 'Spagna': (12.8, 'd'),
 'Germania': (13.1, ''), 'Romania': (15.5, '')}
# edat_lfse_16, 2025, aggiornato 10/12/2026 (Valle d'Aosta e Molise senza valore)
regioni = {'Sicilia': (13.7, ''), 'Sardegna': (13.6, ''), 'Toscana': (9.8, ''), 'Campania': (9.7, ''), 'Liguria': (9.3, ''),
 'P.A. Bolzano': (9.0, ''), 'Puglia': (8.6, ''), 'Basilicata': (7.7, 'u'), 'Marche': (7.7, ''), 'Veneto': (7.6, ''),
 'Piemonte': (7.2, ''), 'Lazio': (6.9, ''), 'Lombardia': (6.6, ''), 'Calabria': (6.5, ''), 'Emilia-Romagna': (6.0, ''),
 'Friuli-Venezia Giulia': (5.5, ''), 'Abruzzo': (5.3, ''), 'P.A. Trento': (5.2, 'u'), 'Umbria': (4.9, 'u')}
assert len(paesi) == 27

def linee():
    W, H, l, r, t, b = 720, 380, 50, 90, 30, 40
    x = lambda i: l + i * (W - l - r) / (len(anni) - 1)
    y = lambda v: t + (16 - v) * (H - t - b) / 16
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="Abbandono precoce di studi e formazione, Italia e UE-27, 2015-2025" xmlns="http://www.w3.org/2000/svg" {FONT} font-size="13">']
    for g in range(0, 17, 4):
        s.append(f'<line x1="{l}" x2="{W-r}" y1="{y(g):.1f}" y2="{y(g):.1f}" stroke="{GRIGIO_CH}"/><text x="{l-8}" y="{y(g)+4:.1f}" text-anchor="end" fill="#555">{g}%</text>')
    for i, a in enumerate(anni):
        if a % 2 == 1 or a == 2025:
            s.append(f'<text x="{x(i):.1f}" y="{H-14}" text-anchor="middle" fill="#555">{a}</text>')
    for serie, col, nome in ((ue_T, BLU, 'UE-27'), (it_T, ITA, 'Italia')):
        pts = ' '.join(f'{x(i):.1f},{y(v):.1f}' for i, v in enumerate(serie))
        s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3"/>')
        for i, v in enumerate(serie):
            s.append(f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="3.5" fill="{col}"/>')
    # etichette finali (Italia sotto, UE sopra) e iniziali
    s.append(f'<text x="{x(10)+10:.1f}" y="{y(9.1)-2:.1f}" fill="{BLU}" font-weight="700">UE 9,1%</text>')
    s.append(f'<text x="{x(10)+10:.1f}" y="{y(8.2)+14:.1f}" fill="{ITA}" font-weight="700">Italia 8,2%</text>')
    s.append(f'<text x="{x(0):.1f}" y="{y(14.7)-10:.1f}" fill="{ITA}" font-weight="700" text-anchor="start">14,7%</text>')
    s.append(f'<text x="{x(0):.1f}" y="{y(11.0)+20:.1f}" fill="{BLU}" font-weight="700" text-anchor="start">11,0%</text>')
    s.append('</svg>')
    return ''.join(s)

def barre(dati, evid, media=None, titolo=''):
    righe = sorted(dati.items(), key=lambda kv: -kv[1][0])
    if media: righe.append(media)
    righe = sorted(righe, key=lambda kv: -kv[1][0])
    W, rh, l, r, t = 720, 20, 170, 60, 10
    H = t + rh * len(righe) + 10
    vmax = max(v for _, (v, _) in righe)
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="{titolo}" xmlns="http://www.w3.org/2000/svg" {FONT} font-size="12.5">']
    for i, (nome, (v, fl)) in enumerate(righe):
        yy = t + i * rh
        col = ITA if nome == evid else (BLU if media and nome == media[0] else GRIGIO)
        w = v / vmax * (W - l - r)
        peso = ' font-weight="700"' if col != GRIGIO else ''
        s.append(f'<text x="{l-8}" y="{yy+14}" text-anchor="end" fill="#333"{peso}>{nome}</text>')
        s.append(f'<rect x="{l}" y="{yy+3}" width="{w:.1f}" height="{rh-6}" rx="2" fill="{col}"/>')
        s.append(f'<text x="{l+w+6:.1f}" y="{yy+14}" fill="#333"{peso}>{f1(v)}{" (" + fl + ")" if fl in ("u","d") else ""}</text>')
    s.append('</svg>')
    return ''.join(s)

fonte14 = 'Fonte: Eurostat, dataset edat_lfse_14. Elaborazione: Andrea Troisi · CustomerPA · Troisi Ricerche.'
fonte16 = 'Fonte: Eurostat, dataset edat_lfse_16. Elaborazione: Andrea Troisi · CustomerPA · Troisi Ricerche.'
def fig(svg, cap): return f'<figure class="ti-chart">{svg}<figcaption>{cap}</figcaption></figure>'

g1 = linee()
g2 = barre(paesi, 'Italia', ('Media UE-27', (9.1, '')), 'Abbandono precoce di studi e formazione nei Paesi UE, 2025')
g3 = barre(regioni, None, ('Italia', (8.2, '')), 'Abbandono precoce di studi e formazione per regione, 2025')
g3 = g3.replace(f'fill="{BLU}"', f'fill="{ITA}"')  # nella figura regionale la barra evidenziata è l'Italia

html = f'''<div class="tr-art">
<p class="lead">Nel 2025 in Italia l'8,2% dei giovani tra 18 e 24 anni ha lasciato studi e formazione con al massimo la licenza media. La media dell'Unione europea è del 9,1%. Nel 2015 il dato italiano era del 14,7%, quasi quattro punti sopra l'Europa. Fra le regioni, però, lo scarto resta ampio: in Sicilia e in Sardegna il valore supera il 13%.</p>

<div class="ti-kpi">
<div><strong>8,2%</strong><span>giovani 18-24 anni usciti presto da studi e formazione in Italia, 2025</span></div>
<div><strong>9,1%</strong><span>media UE-27, 2025</span></div>
<div><strong>13,7%</strong><span>Sicilia, il valore regionale più alto, 2025</span></div>
</div>

<h2>Che cosa misura l'indicatore</h2>
<p>Eurostat definisce «early leavers from education and training» le persone di 18-24 anni che hanno completato al massimo l'istruzione secondaria inferiore e che, nelle quattro settimane precedenti l'intervista, non frequentavano corsi di istruzione o di formazione. È l'indicatore con cui l'Unione segue la capacità dei sistemi scolastici di accompagnare i ragazzi fino a un titolo superiore o a una qualifica professionale. Per chi gestisce servizi educativi è una misura di esito, non di soddisfazione: dice quanti giovani il sistema non è riuscito a trattenere.</p>

<h2>Dal 14,7% all'8,2% in dieci anni</h2>
<p>Nel 2015 l'Italia era al 14,7%, contro l'11,0% della media UE. Da allora il dato italiano è sceso con qualche oscillazione (14,2% nel 2020) e, dal 2021, ogni anno: 12,7%, 11,5%, 10,5%, 9,8% e infine 8,2% nel 2025. L'ultimo anno segna il calo annuo più ampio dal 2015: 1,6 punti. Nello stesso periodo la media europea è passata dall'11,0% al 9,1%.</p>
<p>Il risultato è che nel 2025, per la prima volta nel periodo 2015-2025, l'Italia si trova sotto la media dell'Unione. Nella serie italiana disponibile dal 2008, quando il valore era del 19,6%, l'8,2% è il più basso. Il dato è anche sotto la soglia del 9% che l'Unione si è data come obiettivo per il 2030.</p>
{fig(g1, "Giovani di 18-24 anni con al massimo la licenza media e fuori da istruzione e formazione, % (Italia in arancio, UE-27 in blu), 2015-2025. Rotture di serie nel 2018 e nel 2021. " + fonte14)}

<h2>Ragazzi e ragazze</h2>
<p>Il divario di genere resta netto. Nel 2025 ha lasciato presto gli studi il 10,1% dei ragazzi e il 6,2% delle ragazze; nell'UE i valori sono 10,6% e 7,5%. Rispetto al 2015 (17,5% e 11,8%) il calo italiano riguarda entrambi, ma per le ragazze il dato è ora oltre un punto sotto la media europea, per i ragazzi di mezzo punto.</p>

<h2>L'Italia in Europa: quindicesima su 27</h2>
<p>Ordinando i Paesi dal valore più basso al più alto, l'Italia è quindicesima su 27. I valori più bassi sono in Croazia (2,1%, dato a bassa affidabilità) e Grecia (3,0%), i più alti in Romania (15,5%), Germania (13,1%) e Spagna (12,8%). Francia (7,2%) e Spagna seguono una definizione nazionale in parte diversa, segnalata da Eurostat; per la Danimarca il 2025 è un anno di rottura di serie.</p>
{fig(g2, "Giovani di 18-24 anni usciti presto da istruzione e formazione, % per Paese, 2025. (u) bassa affidabilità; (d) definizione diversa. " + fonte14)}

<h2>Il divario fra le regioni</h2>
<p>La media nazionale nasconde distanze ampie. Nelle Isole il valore è del 13,7%, circa il doppio del Nord-Est (6,8%); il Sud è all'8,4%, il Centro al 7,7%, il Nord-Ovest al 7,0%. Fra le regioni i valori più alti sono in Sicilia (13,7%) e Sardegna (13,6%), seguite da Toscana (9,8%) e Campania (9,7%). I più bassi in Umbria (4,9%), nella Provincia autonoma di Trento (5,2%), entrambi a bassa affidabilità, e in Abruzzo (5,3%). Il quadro non segue una semplice linea Nord-Sud: Calabria (6,5%) e Abruzzo hanno valori inferiori a Lombardia (6,6%) e Veneto (7,6%).</p>
{fig(g3, "Giovani di 18-24 anni usciti presto da istruzione e formazione, % per regione e provincia autonoma, 2025 (Italia in arancio). Valle d'Aosta e Molise: valore non pubblicato. (u) bassa affidabilità. " + fonte16)}

<h2>Che cosa ne ricava chi gestisce servizi educativi</h2>
<p>Il dato nazionale migliora e oggi è in linea con l'obiettivo europeo. Restano due punti di attenzione. Il primo è territoriale: nelle Isole un giovane su sette circa esce presto dal percorso di studi, e le stime regionali poggiano su campioni piccoli, da leggere su più anni. Il secondo è di genere: i ragazzi restano sopra il 10%. L'indicatore non spiega le cause del calo; per capirle servono dati amministrativi sulle iscrizioni e sui percorsi, che l'indagine sulle forze di lavoro non contiene.</p>

<aside class="ti-box"><h3>Metodo e fonti</h3>
<p>Dati Eurostat dall'indagine europea sulle forze di lavoro (LFS). Indicatore: quota di persone di 18-24 anni con al massimo l'istruzione secondaria inferiore (ISCED 0-2) che non partecipano a istruzione o formazione. Italia e UE-27 (EU27_2020), totale e per sesso: <a href="https://ec.europa.eu/eurostat/databrowser/view/edat_lfse_14/default/table">edat_lfse_14</a> (aggiornamento del 30/10/2026). Regioni (NUTS 2): <a href="https://ec.europa.eu/eurostat/databrowser/view/edat_lfse_16/default/table">edat_lfse_16</a> (aggiornamento del 10/12/2026). Rotture di serie per l'Italia nel 2014, 2018 e 2021. Le stime regionali e quelle di alcuni Paesi sono segnalate da Eurostat a bassa affidabilità (u); per Francia e Spagna la definizione è in parte diversa (d).</p></aside>
</div>'''

meta = {
 'title': "Abbandono scolastico: l'Italia scende all'8,2% nel 2025, sotto la media UE",
 'slug': 'abbandono-scolastico-italia-europa-2025',
 'date': '2026-12-22T00:01:00', 'status': 'publish',
 'excerpt': "Nel 2025 l'8,2% dei giovani italiani di 18-24 anni ha lasciato presto studi e formazione, contro il 9,1% della media UE. In Sicilia e Sardegna il valore supera il 13%.",
 'categories': [3, 20], 'comment_status': 'closed', 'ping_status': 'closed'}
open(os.path.join(D, 'contenuto.html'), 'w').write(html)
json.dump(meta, open(os.path.join(D, 'meta.json'), 'w'), ensure_ascii=False, indent=1)
import re
testo = re.sub(r'<svg.*?</svg>', '', html, flags=re.S); testo = re.sub(r'<[^>]+>', ' ', testo)
print('parole', len(testo.split()), 'svg', html.count('<svg'))
