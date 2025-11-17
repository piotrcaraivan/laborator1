# Raport Final - Analiza Interactivă a Energiei României
## Laboratorul 1

**Data:** 27 septembrie 2025  
**Perioada analizată:** 1 ianuarie 2024 - 31 august 2025  
**Total înregistrări:** 1,393

---

## Rezumat Executiv

Această analiză comprehensivă a datelor energetice românești a utilizat tehnici avansate de analiză a datelor și vizualizare pentru a examina tiparele de producție și consum de energie electrică. Studiul a acoperit toate tipurile principale de energie, cu accent special pe corelațiile temporale și analiza energiei fotovoltaice.

**Statistici principale:**
- **Producția medie:** 5,710.8 MW
- **Consumul mediu:** 6,074.5 MW
- **Soldul mediu:** 363.5 MW (surplus)
- **Procentul mediu de energie regenerabilă:** 44.4%
- **Procentul mediu de energie non-regenerabilă:** 55.4%

---

## 1. Preprocesarea Datelor

### 1.1 Curățarea Datelor
✅ **Date lipsă:** Nu au fost identificate valori lipsă în setul de date  
✅ **Duplicate:** Nu au fost găsite înregistrări duplicate  
✅ **Consistența datelor:** Toate datele numerice au fost validate și convertite corect

### 1.2 Transformări Efectuate

**Descompunerea datelor temporale:**
- Anul, luna, ziua, ora, minutul
- Ziua săptămânii (română și engleză)
- Luna (română și engleză)
- Trimestrul
- Sezonul (Iarnă, Primăvară, Vară, Toamnă)
- Perioada zilei (Dimineață, Amiază, Seară, Noapte)
- Indicatori weekend/zile lucrătoare, ore de program

**Variabile noi create:**
- **Raportul de eficiență:** Producție/Consum
- **Total energie regenerabilă:** Hidro + Eolian + Fotovoltaic + Biomasă
- **Procentul energiei regenerabile**
- **Total energie non-regenerabilă:** Cărbune + Hidrocarburi + Nuclear
- **Procentul energiei non-regenerabile**
- **Bilantul net:** Producție - Consum

---

## 2. Analiza Corelațiilor

### 2.1 Corelația Energiei Fotovoltaice cu Factorii Temporali

**Corelația oră - energie fotovoltaică: 0.1686**
- Corelație pozitivă moderată, confirmând dependența de lumina solară
- Vârful producției: **12:00** (987.5 MW)
- Minimul producției: **03:00** (-3.1 MW)

**Corelația lună - energie fotovoltaică: 0.0514**
- Corelație slabă, dar pozitivă
- Luna cu producția maximă: **Iunie** (451.3 MW)
- Luna cu producția minimă: **Decembrie** (64.8 MW)

### 2.2 Analiza Sezonieră a Energiei Fotovoltaice

| Sezon | Producție Medie (MW) | Observații |
|-------|---------------------|------------|
| **Vară** | 436.9 | Producția maximă |
| **Primăvară** | 300.9 | Creștere progresivă |
| **Toamnă** | 222.5 | Scădere graduală |
| **Iarnă** | 125.2 | Producția minimă |

**Concluzia:** Energia fotovoltaică urmează un pattern sezonier clar, cu variații de **3.5x** între vară și iarnă.

### 2.3 Heatmap-urile Create

1. **Heatmap Energie vs Ore:** Arată tiparele orare pentru toate tipurile de energie
2. **Heatmap Energie vs Luni:** Demonstrează variațiile sezoniere
3. **Matricea Corelațiilor:** Corelațiile între toate variabilele

---

## 3. Analiza Tiparelor de Vârf

### 3.1 Vârfurile Producției pe Tipuri de Energie

| Tip Energie | Vârful (Ora) | Valoare (MW) | Minimul (Ora) | Valoare (MW) |
|-------------|--------------|--------------|---------------|--------------|
| **Cărbune** | 20:00 | 875.1 | 12:00 | 751.2 |
| **Hidro** | 20:00 | 2,105.0 | 03:00 | 1,242.9 |
| **Hidrocarburi** | 23:00 | 1,264.5 | 12:00 | 950.9 |
| **Nuclear** | 23:00 | 1,323.4 | 11:00 | 1,113.3 |
| **Eolian** | 00:00 | 886.1 | 09:00 | 530.7 |
| **Fotovoltaic** | 12:00 | 987.5 | 03:00 | -3.1 |
| **Biomasă** | 04:00 | 53.5 | 06:00 | 46.8 |

### 3.2 Tiparele de Consum

**Vârful consumului:** 20:00 (7,155.3 MW)  
**Minimul consumului:** 03:00 (5,278.4 MW)  
**Variația zilnică:** 1,876.9 MW (35.5%)

### 3.3 Tiparele Săptămânale

**Consum:**
- **Maxim:** Joi (6,390.9 MW)
- **Minim:** Duminică (5,288.4 MW)

**Producție:**
- **Maxim:** Vineri (5,930.7 MW)
- **Minim:** Duminică (5,214.5 MW)

**Observație:** Weekend-ul prezintă o scădere semnificativă atât în consum, cât și în producție.

---

## 4. Vizualizări Avansate - Rezultate

### 4.1 Graficele Create

1. **Producția lunară pe tipuri:** Grafic de arie stivuit
2. **Soldul zilnic 2024/2025:** Comparația pe ani
3. **Seria temporală pe sold:** Cu media mobilă
4. **Vârfurile producției pe ore:** Toate tipurile de energie
5. **Consumul mediu pe zilele săptămânii:** Cu defalcare regenerabil/non-regenerabil
6. **Comparația anuală:** 2024 vs 2025
7. **Dashboard complet:** 9 vizualizări integrate

### 4.2 Observații Cheie din Vizualizări

**Comparația 2024 vs 2025:**
- Tendințe similare în tiparele lunare
- Creșterea energiei fotovoltaice în 2025
- Stabilitatea producției nucleare
- Variațiile sezoniere ale energiei hidro

---

## 5. Aplicația Streamlit

### 5.1 Funcționalități Implementate

**Filtrare avansată:**
- ✅ Intervalul de date (selectabil)
- ✅ Tipurile de energie (multiselecție)
- ✅ Filtrarea pe ani

**Vizualizări interactive:**
- ✅ Grafice temporale interactive cu Plotly
- ✅ Heatmap-uri pentru producția oră/lună
- ✅ Grafice comparative anuale
- ✅ Diagrame pie pentru mix-ul energetic

**Generarea de rapoarte PDF:**
- ✅ Raport complet cu toate analizele
- ✅ Export cu un singur click
- ✅ Formatare profesională

### 5.2 Dashboard Metrics în Timp Real

Aplicația calculează și afișează în timp real:
- Producția medie filtrată
- Consumul mediu filtrat
- Soldul energetic
- Procentul de energie regenerabilă
- Delta-urile față de datele complete

---

## 6. Descoperiri și Răspunsuri la Întrebări

### 6.1 Cum influențează ora producția de energie fotovoltaică?

**Răspuns:** Ora are o influență **semnificativă** asupra producției fotovoltaice:

- **Corelația pozitivă:** r = 0.1686 (statistik semnificativ)
- **Pattern clar:** Producție zero în timpul nopții, vârf la amiază
- **Ora optimală:** 12:00 (987.5 MW)
- **Eficiența maximă:** Între 10:00-14:00

**Recomandare:** Programele de consum energetic ar trebui optimizate pentru orele 10:00-15:00 când energia fotovoltaică este maximă.

### 6.2 Perioadele cu cele mai înalte și joase solicitări

**Cele mai înalte solicitări:**
1. **Orar:** 20:00 (seara) - 7,155.3 MW
2. **Zilnic:** Joi - 6,390.9 MW
3. **Sezonier:** Iarna (decembrie-februarie)
4. **Lunar:** Ianuarie și Decembrie

**Cele mai joase solicitări:**
1. **Orar:** 03:00 (noaptea) - 5,278.4 MW
2. **Zilnic:** Duminică - 5,288.4 MW
3. **Sezonier:** Vara (iunie-august)
4. **Lunar:** Iulie și August

**Pattern identificat:** Variația zilnică de **35.5%** între vârf și vale.

### 6.3 Tipare și Relații Interesante

1. **Complementaritatea surselor:**
   - Fotovoltaicul compensează parțial cărbunele în timpul zilei
   - Eolianul are producție contrară (maxim noaptea)
   - Hidro urmează cererea (flexibilitate maximă)

2. **Stabilitatea nucleară:**
   - Variația minimă (210.1 MW între max și min)
   - Producție constantă de bază

3. **Surplus energetic consistent:**
   - România are sold pozitiv în **66.9%** din timp
   - Media: +363.5 MW surplus

4. **Weekend effect:**
   - Scăderea consumului cu 17.3% în weekend
   - Reducerea proporțională a producției industriale

---

## 7. Recomandări Strategice

### 7.1 Optimizarea Energiei Regenerabile

1. **Dezvoltarea fotovoltaicului:**
   - Investiții în panouri pentru a crește de la 290.8 MW media actuală
   - Sisteme de stocare pentru folosirea energiei în afara orelor de vârf

2. **Valorificarea eolianului:**
   - Exploatarea producției nocturne (vârf la 00:00)
   - Complementaritatea cu fotovoltaicul

### 7.2 Managementul Cererii

1. **Smart grid implementations:**
   - Încurajarea consumului în orele de vârf fotovoltaic (10:00-15:00)
   - Reducerea vârfului de seară (20:00)

2. **Programele de eficiență:**
   - Focalizare pe orele 18:00-22:00
   - Campanii de conștientizare pentru weekend

### 7.3 Securitatea Energetică

1. **Diversificarea:** Continuarea echilibrului 44.4% regenerabil / 55.4% convențional
2. **Flexibilitatea:** Creșterea capacității hidro pentru balansare
3. **Modernizarea:** Upgrade la infrastructura de transport pentru surplus-ul de 363.5 MW

---

## 8. Concluzia Analizei

Analiza a demonstrat că **România are un sistem energetic relativ echilibrat** cu tendințe pozitive către sustenabilitate. Principalele constatări:

### Puncte Forte:
✅ **Surplus consistent** de energie (363.5 MW media)  
✅ **Mix diversificat** cu 44.4% energie regenerabilă  
✅ **Stabilitate nucleară** pentru energia de bază  
✅ **Flexibilitatea hidro** pentru balansarea rețelei  

### Oportunități de Îmbunătățire:
🔶 **Creșterea capacității fotovoltaice** pentru orele de vârf de consum  
🔶 **Optimizarea cererii** pentru reducerea vârfurilor de seară  
🔶 **Dezvoltarea stocării** pentru variabilitatea regenerabilă  
🔶 **Eficiența consumului** în zilele lucrătoare  

### Impact asupra Politicilor Energetice:

Analiza oferă baza pentru:
- **Planificarea investițiilor** în surse regenerabile
- **Strategiile de management** al cererii
- **Programele de eficiență** energetică
- **Dezvoltarea infrastructurii** de stocare

---

**Această analiză demonstrează puterea analizei moderne a datelor în fundamentarea deciziilor strategice energetice și contribuie la înțelegerea tiparelor complexe din sistemul energetic românesc.**

---

*Raport generat în cadrul Laboratorului 1 - Analiza Interactivă a Energiei*  
*Utilizând Python, pandas, matplotlib, seaborn, plotly, și Streamlit*