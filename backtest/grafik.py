"""Erzeugt docs/backtest-matrix.png aus backtest/ampeln_ki_und_baseline.csv (aus dem Projektordner starten)."""
import csv, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
rows=list(csv.DictReader(open('backtest/ampeln_ki_und_baseline.csv'),delimiter=';'))
amp={}
for r in rows:
    if r['Modus']=='ki': amp.setdefault((r['Firma'],r['Jahr']),{})[r['Kategorie']]=r['Ampel']
faelle=[("VARTA AG","2022","VARTA · GB 2022","2024 Sanierung (StaRUG)"),
 ("LEONI AG","2021","LEONI · GB 2021","2023 Sanierung (StaRUG)"),
 ("SolarWorld AG","2016","SolarWorld · GB 2016","2017 Insolvenz"),
 ("euromicron AG","2018","euromicron · GB 2018","2020 Insolvenz"),
 ("Mynaric AG","2023","Mynaric · GB 2023","2025 Sanierung (StaRUG)"),
 ("BigBear.ai Holdings","2023","BigBear.ai · 10-K 2023","2025 Abschluss korrigiert"),
 ("Praktiker AG","2012","Praktiker · GB 2012","2013 Insolvenz"),
 ("Loewe AG","2012","Loewe · GB 2012","2013 Insolvenz"),
 ("Centrosolar Group AG","2012","Centrosolar · GB 2012","2013 Schutzschirmverfahren"),
 ("Vapiano SE","2018","Vapiano · GB 2018","2020 Insolvenz"),
 ("PAION AG","2021","PAION · GB 2021","2023 Insolvenz"),
 ("Gigaset AG","2022","Gigaset · GB 2022","2023 Insolvenz"),
 ("Adler Group","2020","Adler Group · GB 2020","2022 Testat verweigert"),
 ("Gerresheimer AG","2024","Gerresheimer · GB 2024","2025/26 Bilanzierungskrise"),
 ("BayWa AG","2023","BayWa · GB 2023","2024 Sanierungsfall"),
 ("IVG Immobilien AG","2012","IVG · GB 2012","2013 Schutzschirmverfahren"),
 ("Q-Cells SE","2010","Q-Cells · GB 2010","2012 Insolvenz"),
 ("Senvion S.A.","2017","Senvion · GB 2017","2019 Insolvenz"),
 ("Nanogate SE","2018","Nanogate · GB 2018","2020 Schutzschirmverfahren"),
 ("GRENKE AG","2019","GRENKE · GB 2019","2020 BaFin-Sonderprüfung"),
 None,
 ("GESCO SE","2023","GESCO · GB 2023","Vergleichsunternehmen"),
 ("Nemetschek SE","2024","Nemetschek · GB 2024","Vergleichsunternehmen"),
 ("Jungheinrich AG","2023","Jungheinrich · GB 2023","Vergleichsunternehmen"),
 ("Bertrandt AG","2023","Bertrandt · GB 2022/23","Vergleichsunternehmen"),
 ("RATIONAL AG","2023","Rational · GB 2023","Vergleichsunternehmen"),
 ("Bechtle AG","2023","Bechtle · GB 2023","Vergleichsunternehmen"),
 ("FUCHS SE","2023","Fuchs · GB 2023","Vergleichsunternehmen"),
 ("Stabilus SE","2023","Stabilus · GB 2022/23","Vergleichsunternehmen"),
 ("STEICO SE","2023","Steico · GB 2023","Vergleichsunternehmen"),
 ("ATOSS Software AG","2023","ATOSS · GB 2023","Vergleichsunternehmen")]
kat=[("fortbestand","Fortbestand"),("finanzierung","Finanzierung"),("bilanzqualitaet","Bilanzqualität"),("abhaengigkeiten","Abhängig-\nkeiten"),("rechtliches","Rechtliches")]
farbe={"rot":"#dc3c3d","gelb":"#fbb315","gruen":"#0aac23","keine_angaben":"#c2c2c2"}
txt={"rot":"rot","gelb":"gelb","gruen":"grün","keine_angaben":"k. A."}
ink="#0b0b0b"; sub="#5f6368"
fig=plt.figure(figsize=(9.5,13.6)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,95); ax.set_ylim(-4,132); ax.axis('off')
ax.text(2,129.4,"Ex-ante-Backtest: Ampeln im Bericht des Jahres vor der Krise (Regelwerk v2)",fontsize=14,weight='bold',color=ink,va='top')
ax.text(2,126.6,"Krisenfälle: 18 von 20 mindestens „Erhöhtes Risiko“, 11 mit „Hohes Risiko“\nVergleichsunternehmen: keines mit „Hohes Risiko“, 1 von 10 mit „Erhöhtes Risiko“",fontsize=10.5,color=sub,va='top',linespacing=1.4)
x0=36; cw=10.6; ch=3.5; y=117.6
for j,(k,n) in enumerate(kat): ax.text(x0+j*cw+cw/2,y+0.6,n,ha='center',va='bottom',fontsize=9,color=sub)
y-=0.5
for f in faelle:
    if f is None:
        y-=1.2; ax.plot([2,x0+5*cw],[y+0.7,y+0.7],color="#c2c2c2",lw=0.8); y-=0.6; continue
    a=amp[(f[0],f[1])]; y-=ch+0.25
    ax.text(2,y+ch/2+0.55,f[2],fontsize=9.5,color=ink,va='center',weight='bold')
    ax.text(2,y+ch/2-0.95,f[3],fontsize=8,color=sub,va='center')
    for j,(k,_) in enumerate(kat):
        v=a[k]; ax.add_patch(FancyBboxPatch((x0+j*cw+0.15,y+0.1),cw-0.3,ch-0.2,boxstyle="round,pad=0,rounding_size=0.5",fc=farbe[v],ec='none'))
        ax.text(x0+j*cw+cw/2,y+ch/2,txt[v],ha='center',va='center',fontsize=8.5,color=ink if v in("gelb","keine_angaben") else "#ffffff",weight='bold')
ax.text(2,-3.4,"Ampeln vom Code aus belegten Fakten berechnet, jeder Fakt mit Seite und geprüftem Zitat. Regelwerk v2 entstand nach den ersten 21 Fällen\nund wurde vor den 9 Berichten aus Runde 4 festgelegt (dort: 5 von 7 Krisenfällen „Hohes Risiko“, beide Vergleichsfirmen ohne Rot).\nZum Vergleich: Eine reine Stichwortsuche ohne Bewertung färbt 30 von 30 Berichten rot.",fontsize=8,color=sub,linespacing=1.4)
fig.savefig('docs/backtest-matrix.png',dpi=170,facecolor='white')
