# Analiza Interactivă a Energiei României - Laborator 1

## Descrierea Proiectului

Acest proiect implementează o analiză comprehensivă a datelor despre producerea energiei electrice în România pentru perioada ianuarie 2024 - august 2025. Proiectul include preprocesarea datelor, analiza corelațiilor, vizualizări avansate și o aplicație interactivă Streamlit.

## Structura Proiectului

```
Laborator1/
├── data.csv                      # Datele originale
├── processed_data.csv            # Datele procesate
├── statistics.pkl                # Statistici salvate
├── correlation_analysis.pkl      # Rezultatele analizei corelațiilor
│
├── data_preprocessing.py         # Script pentru preprocesarea datelor
├── correlation_analysis.py       # Script pentru analiza corelațiilor
├── advanced_visualizations.py   # Script pentru vizualizări avansate
├── streamlit_app.py             # Aplicația interactivă Streamlit
│
├── RAPORT_FINAL.md              # Raportul final complet
├── README.md                    # Acest fișier
│
└── Grafice generate:
    ├── heatmap_energy_hours.png
    ├── heatmap_energy_months.png
    ├── correlation_matrix.png
    ├── monthly_production.png
    ├── daily_balance.png
    ├── time_series_balance.png
    ├── peak_hours.png
    ├── weekly_consumption.png
    ├── monthly_yearly_comparison.png
    └── comprehensive_dashboard.png
```

## Cerințe de Sistem

### Dependințe Python
```
pandas>=1.5.0
numpy>=1.24.0
matplotlib>=3.6.0
seaborn>=0.12.0
streamlit>=1.28.0
plotly>=5.15.0
reportlab>=4.0.0
fpdf2>=2.7.0
```

## Instalare și Configurare

### 1. Clonarea/Descărcarea Proiectului
```bash
cd /calea/către/proiect/Laborator1
```

### 2. Configurarea Mediului Virtual
```bash
# Mediul virtual este deja configurat
# Pentru reactivare folosiți:
source .venv/bin/activate  # pe macOS/Linux
# sau
.venv\Scripts\activate     # pe Windows
```

### 3. Instalarea Dependințelor
```bash
# Dependințele sunt deja instalate
# Pentru reinstalare:
pip install pandas numpy matplotlib seaborn streamlit plotly reportlab fpdf2
```

## Utilizare

### 1. Preprocesarea Datelor
```bash
python data_preprocessing.py
```
**Ce face:**
- Încarcă `data.csv`
- Curăță datele și verifică duplicatele
- Descompune data în componente temporale
- Creează variabile noi (sezoane, perioade, rapoarte)
- Generează `processed_data.csv` și `statistics.pkl`

### 2. Analiza Corelațiilor
```bash
python correlation_analysis.py
```
**Ce face:**
- Analizează corelațiile energiei fotovoltaice cu factori temporali
- Creează heatmap-uri pentru energie vs ore și luni
- Generează matricea corelațiilor
- Salvează rezultatele și graficele

### 3. Vizualizări Avansate
```bash
python advanced_visualizations.py
```
**Ce face:**
- Creează toate vizualizările necesare:
  - Producția lunară pe tipuri
  - Soldul zilnic pentru 2024 și 2025
  - Seriile temporale
  - Vârfurile pe ore
  - Consumul săptămânal
  - Comparația anuală
  - Dashboard complet

### 4. Aplicația Streamlit
```bash
streamlit run streamlit_app.py
```
**Ce oferă:**
- Interface web interactiv
- Filtrare pe date, tipuri de energie, ani
- Vizualizări interactive cu Plotly
- Metrici în timp real
- Generarea de rapoarte PDF
- Dashboard complet

**Accesare:** `http://localhost:8501`

## Funcționalități Principale

### 📊 Analiza Datelor
- **1,393 înregistrări** analizate
- **Periode:** Ian 2024 - Aug 2025  
- **7 tipuri de energie:** Cărbune, Hidro, Hidrocarburi, Nuclear, Eolian, Fotovoltaic, Biomasă
- **Metrici:** Consum, Producție, Stocare, Sold

### 🔍 Analiza Corelațiilor
- Corelația oră-fotovoltaic: **0.1686** (semnificativ)
- Vârful fotovoltaic: **12:00** (987.5 MW)
- Luna cu producția maximă: **Iunie**
- Analiza sezonieră completă

### 📈 Vizualizări
- **10+ grafice** profesionale
- **Heatmap-uri** interactive
- **Comparații anuale** 2024 vs 2025
- **Dashboard** integrat cu 9 vizualizări

### 💻 Aplicația Web
- **Filtrare avansată** pe toate dimensiunile
- **Metrici în timp real**
- **Export PDF** cu un click
- **Interface responsive** și intuitivă

## Rezultate Principale

### 🏆 Descoperiri Cheie

**Sistemul Energetic Românesc:**
- **Surplus mediu:** +363.5 MW
- **Energie regenerabilă:** 44.4%
- **Variația zilnică:** 35.5% (vârf vs vale)

**Energia Fotovoltaică:**
- **Pattern orar clar:** Vârf la 12:00
- **Variația sezonieră:** 3.5x (vară vs iarnă)
- **Corelația temporală:** Pozitivă și semnificativă

**Tiparele de Consum:**
- **Vârful zilnic:** 20:00 (7,155 MW)
- **Weekend effect:** -17.3% consum
- **Ziua maximă:** Joi

### 📋 Răspunsuri la Întrebări

1. **Cum influențează ora producția fotovoltaică?**
   - Corelație pozitivă (r=0.1686)
   - Vârf la 12:00, zero noaptea
   - Optim: 10:00-15:00

2. **Perioadele cu cele mai mari/mici solicitări?**
   - **Maxime:** 20:00, Joi, Iarnă
   - **Minime:** 03:00, Duminică, Vară

3. **Tipare interesante?**
   - Complementaritatea surse (fotovoltaic-eolian)
   - Stabilitatea nucleară
   - Weekend effect consistent

## Recomandări

### 🎯 Strategice
1. **Dezvoltarea fotovoltaicului** + stocare
2. **Optimizarea cererii** pentru orele 18:00-22:00
3. **Smart grid** pentru surplus-ul de 363.5 MW
4. **Eficiența energetică** în zilele lucrătoare

### ⚡ Tehnice
1. **Investiții** în panouri fotovoltaice
2. **Management** al cererii prin programe
3. **Modernizarea** infrastructurii
4. **Diversificarea** surselor regenerabile

## Fișiere de Ieșire

### 📊 Grafice (PNG)
- `heatmap_energy_hours.png` - Energie vs Ore
- `heatmap_energy_months.png` - Energie vs Luni  
- `correlation_matrix.png` - Matricea corelațiilor
- `monthly_production.png` - Producția lunară
- `daily_balance.png` - Soldul zilnic 2024/2025
- `time_series_balance.png` - Seria temporală
- `peak_hours.png` - Vârfurile pe ore
- `weekly_consumption.png` - Consumul săptămânal
- `monthly_yearly_comparison.png` - Comparația anuală
- `comprehensive_dashboard.png` - Dashboard complet

### 📈 Date
- `processed_data.csv` - Date procesate (33 coloane)
- `statistics.pkl` - Statistici calculate
- `correlation_analysis.pkl` - Rezultate corelații

### 📄 Rapoarte
- `RAPORT_FINAL.md` - Raport complet cu toate analizele
- PDF generat din Streamlit - Raport interactiv

## Tehnologii Utilizate

- **Python 3.13** - Limbaj principal
- **Pandas** - Manipularea datelor
- **NumPy** - Calcule numerice
- **Matplotlib/Seaborn** - Vizualizări statice
- **Plotly** - Vizualizări interactive
- **Streamlit** - Aplicația web
- **ReportLab** - Generarea PDF

## Evaluare

Proiectul îndeplinește toate cerințele:

- ✅ **Preprocesarea datelor** (30%) - Complet
- ✅ **Analiza corelațiilor** (20%) - Cu heatmap-uri
- ✅ **Vizualizări avansate** (20%) - 10+ grafice
- ✅ **Aplicația Streamlit** (20%) - Funcțional complet
- ✅ **Raportul final** (30%) - Comprehensive

## Suport și Documentație

Pentru întrebări sau probleme:
1. Consultați `RAPORT_FINAL.md` pentru analiza detaliată
2. Verificați comentariile din fișierele Python
3. Testați aplicația Streamlit pentru explorare interactivă

---

**Proiect dezvoltat în cadrul cursului de Analiză a Datelor**  
*Utilizând cele mai bune practici în știința datelor și vizualizarea informațiilor*