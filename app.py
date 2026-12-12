import streamlit as st
import pandas as pd, numpy as np, plotly.express as px, plotly.graph_objects as go
import engine as e
st.set_page_config(page_title='GENESIS',page_icon='🧬',layout='wide')
st.markdown('''<style>.stApp{background:#0b1525;color:#e5f4f4} [data-testid="stSidebar"]{background:#10263a} h1,h2,h3{color:#65dfc5!important} .stMetric{background:#142c40;padding:15px;border-radius:12px} [data-testid="stMarkdownContainer"]{line-height:1.65}</style>''',unsafe_allow_html=True)
lang=st.sidebar.selectbox('Language / Dil / Язык',['AZ','EN','RU'])
def T(a,b,c): return {'AZ':a,'EN':b,'RU':c}[lang]
pages=[T('Layihə haqqında','About','О проекте'),T('Canlı simulyasiya','Live simulation','Симуляция'),T('Təkamül laboratoriyası','Evolution lab','Лаборатория эволюции'),T('Elmi nəticələr','Scientific results','Результаты'),T('Qlobal fayda və gələcək','Impact & future','Польза и будущее'),T('Müdafiə bələdçisi','Defense guide','Защита проекта')]
page=st.sidebar.radio('GENESIS',pages); st.title('🧬 GENESIS'); st.caption('Fairness-Aware Digital Evolution for Crisis Response')
summary=pd.read_csv(e.ROOT/'test_summary.csv'); genomes=pd.read_csv(e.ROOT/'genomes.csv')
labels={'coverage':T('Ümumi yardım (%)','Coverage (%)','Общий охват (%)'),'worst':T('Ən zəif region (%)','Worst region (%)','Слабейший регион (%)'),'violation':T('Ədalət pozuntusu (%)','Fairness violations (%)','Нарушения справедливости (%)'),'aid_per_km':T('Yardım/km','Aid/km','Помощь/км')}
if page==pages[0]:
 st.header(T('Daha çox yardım, daha ədalətli bölgü','More aid, fairer distribution','Больше помощи, справедливее распределение'))
 st.write(T('Böhran zamanı bütün insanlara eyni anda yardım etmək mümkün olmaya bilər. GENESIS virtual yardım komandalarının qərarlarını təkamül yolu ilə dəyişərək ən az yardım alan əraziləri də nəzərə alır.','During a crisis, aid is limited. GENESIS evolves virtual team strategies to account for underserved areas.','Во время кризиса ресурсы ограничены. GENESIS эволюционно изменяет стратегии виртуальных команд, учитывая районы с недостаточной помощью.'))
 for col,val,lab in zip(st.columns(3),['400','2.45M','30'],[T('Coğrafi hüceyrə','Grid cells','Ячейки'),T('Əhali təxmini','Estimated population','Оценка населения'),T('Test ssenarisi','Test scenarios','Сценарии')]): col.metric(lab,val)
 st.info(T('Real məlumat: WorldPop 2025 əhali təxminləri. Böhran və yardım komandaları sünidir. Bu, real xilasetmə sistemi deyil.','Real data: WorldPop 2025 population estimates. Crises and teams are simulated. Not an operational rescue system.','Реальные данные: оценки населения WorldPop 2025. Кризисы и команды моделируются. Это не оперативная система спасения.'))
 st.write(T('Dörd gen komandanın ehtiyaca, məsafəyə, təkrar təyinata və xidmət almayan ərazilərə münasibətini müəyyən edir. Genetik alqoritm yaxşı strategiyaları seçir və dəyişdirir.','Four genes weight need, distance, repeated assignments and unmet demand. A genetic algorithm selects and mutates strategies.','Четыре гена задают веса потребности, расстояния, повторных назначений и неудовлетворённого спроса. Генетический алгоритм отбирает и мутирует стратегии.'))
 st.markdown('[WorldPop dataset](%s) · [DOI](https://doi.org/%s)'%(e.meta['source'],e.meta['doi']))
elif page==pages[1]:
 st.header(pages[1]); st.write(T('Xəritə avtomatik açılır. Böhran mərkəzini və yayılma parametrini seç. Eyni ehtiyac və başlanğıc mövqeləri bütün metodlara verilir.','The map loads automatically. Choose a crisis center and spread. All methods share demand and starting positions.','Карта загружается автоматически. Выберите центр и ширину кризиса. Все методы получают одинаковые условия.'))
 seed=st.number_input('Seed',0,999999,42); occupied=e.occupied.tolist(); center=st.selectbox(T('Böhran mərkəzi (hüceyrə)','Crisis center (cell)','Центр кризиса (ячейка)'),occupied,index=len(occupied)//2,format_func=lambda i:f'{i} · {e.grid.lat[i]:.3f}, {e.grid.lon[i]:.3f}'); spread=st.slider(T('Yayılma parametri (km)','Spread parameter (km)','Ширина (км)'),1.,6.,2.)
 methods=st.multiselect(T('Metodlar','Methods','Методы'),['Standard','GENESIS','Fixed','Nearest','Need_first','Balanced','Memory'],['Standard','GENESIS']); rep=st.slider(T('Saxlanmış strategiya təkrarı','Saved strategy replicate','Повтор сохранённой стратегии'),0,9,0)
 rng=np.random.default_rng(seed); starts=rng.choice(e.occupied,20,replace=True,p=e.pop[e.occupied]/e.pop.sum()); demand=e.pop*(.05+.95*np.exp(-e.D[center]**2/(2*spread**2))); demand=demand/demand.sum()*1000
 frame=e.grid.copy(); frame['demand']=demand
 def mapfig(served=None,trace=None,step=4):
  f=frame.copy(); f['remaining']=demand if served is None else demand-served
  fig=px.scatter_mapbox(f,lat='lat',lon='lon',color='remaining',size='population',size_max=17,zoom=10,mapbox_style='open-street-map',color_continuous_scale='YlOrRd',hover_data=['cell','population','demand'])
  pos=starts.copy()
  if trace:
   for t,j,k,a,d in trace:
    if t<step: pos[j]=k
  fig.add_trace(go.Scattermapbox(lat=e.grid.lat.iloc[pos],lon=e.grid.lon.iloc[pos],mode='markers',marker=dict(size=9,color='#008b80'),name='Agents'))
  fig.update_layout(height=460,margin=dict(l=0,r=0,t=0,b=0)); return fig
 st.plotly_chart(mapfig(),use_container_width=True)
 step=st.slider(T('Simulyasiya addımı (0–4)','Simulation round (0–4)','Раунд (0–4)'),0,4,4)
 rows=[]
 for name,col in zip(methods,st.columns(max(1,len(methods)))):
  w={'Fixed':[1,.5,.5,.25],'Nearest':[0,1,0,0],'Need_first':[1,0,0,0]}.get(name)
  if w is None: w=genomes.query('method==@name and rep==@rep')[[f'g{i}' for i in range(1,5)]].iloc[0].to_numpy()
  m,served,trace=e.simulate(demand,starts,w); partial=np.zeros(400)
  for t,j,k,a,d in trace:
   if t<step: partial[k]+=a
  with col:
   st.subheader(name); st.plotly_chart(mapfig(partial,trace,step),use_container_width=True,key='map'+name); st.metric(labels['coverage'],f'{partial.sum()/10:.2f}%'); st.caption(T('Firuzəyi: agentlər. Qırmızı: qalan ehtiyac.','Teal: agents. Red: unmet demand.','Бирюзовый: агенты. Красный: остаток потребности.'))
  rows.append(dict(method=name,**m))
 if rows: st.caption(T('Aşağıdakı cədvəl dörd raundun yekunudur. Canlı ssenari test ortalaması deyil.','Table shows final four-round results, not historical averages.','Таблица показывает итог четырёх раундов, не средние тестовые результаты.')); st.dataframe(pd.DataFrame(rows),hide_index=True)
 st.caption(T('20 agent × 4 raund × 10 vahid = maksimum 800/1000 yardım vahidi. Məsafələr düz xətt üzrədir.','20 agents × 4 rounds × 10 units = at most 800/1000 aid units. Straight-line distances.','20 агентов × 4 раунда × 10 единиц = максимум 800/1000. Расстояния по прямой.'))
elif page==pages[2]:
 st.header(pages[2]); st.write(T('12 strategiya yarışır. Ən yaxşı 4 strategiya saxlanılır, 8 yeni strategiya mutasiya ilə yaranır. Bu proses 12 nəsil davam edir.','12 strategies compete; the best 4 survive and 8 mutated children are created, for 12 generations.','12 стратегий конкурируют; 4 лучшие сохраняются, 8 потомков мутируют. Всего 12 поколений.'))
 st.latex(r'F=C-4\max(10-W,0)'); st.caption(T('C ümumi yardım, W ən zəif regionun yardım faizidir. 10%-dən aşağı nəticə cərimələnir; bu sərt təhlükəsizlik qaydası deyil.','C is coverage, W is worst-region coverage. Below 10% incurs a penalty, not a hard safety guarantee.','C — общий охват, W — охват слабейшего региона. Ниже 10% начисляется штраф, без гарантии безопасности.'))
 if st.button(T('Canlı təkamülü başlat','Run live evolution','Запустить эволюцию')):
  with st.spinner('Evolution…'):
   cases=[e.crisis(i) for i in range(20,24)]; _,archive,_=e.evolve([e.scenario(i) for i in range(6)],500); w,_,h=e.evolve(cases,600,archive,4); st.session_state['evo']=(w,h)
 if 'evo' in st.session_state:
  w,h=st.session_state['evo']; st.dataframe(pd.DataFrame({'gene':['G1','G2','G3','G4'],'weight':w}),hide_index=True); st.line_chart(pd.DataFrame(h,columns=['generation','coverage','worst','deficit']).set_index('generation'))
 st.write(T('Qrafikdə nəsillər üzrə strategiyanın dəyişməsi görünür. Bu inkişaf ssenariləridir, müstəqil test deyil.','The graph shows changes across generations on development cases, not independent tests.','График показывает изменения на обучающих сценариях, не независимый тест.'))
elif page==pages[3]:
 st.header(pages[3]); st.write(T('30 yeni böhran, 10 müstəqil təkamül təkrarı. Aşağıdakı nəticələr Stage 03 faylından götürülüb.','30 held-out crises, 10 independent evolutionary repetitions. Results are from Stage 03.','30 новых кризисов, 10 независимых повторов эволюции. Данные Stage 03.'))
 s=summary.copy(); s.violation*=100
 explanations=[T('100 vahid ehtiyacdan neçə vahid qarşılanıb? Fixed burada daha yaxşıdır.','How much of 100 demand units was met? Fixed is better here.','Сколько из 100 единиц потребности покрыто? Fixed лучше.'),T('Ən az yardım alan dörd coğrafi regiondan birinin təminatı. GENESIS Standard-dan yaxşıdır.','Coverage in the least-served of four regions. GENESIS improves on Standard.','Охват наименее обслуженного из четырёх регионов. GENESIS лучше Standard.'),T('Ən zəif regionun 10%-dən aşağı qaldığı sınaqların faizi. Az olması yaxşıdır.','Share of runs with worst-region coverage below 10%. Lower is better.','Доля испытаний с охватом слабейшего региона ниже 10%. Меньше — лучше.'),T('Hər modelləşdirilmiş kilometrə düşən yardım vahidi. Çox olması yaxşıdır.','Aid units per modeled kilometer. Higher is better.','Единицы помощи на моделируемый километр. Больше — лучше.')]
 for (metric,label),ex in zip(labels.items(),explanations):
  st.subheader(label); st.plotly_chart(px.bar(s,x='method',y=metric,color='method',text_auto='.2f'),use_container_width=True); st.write(ex)
 st.info(T('GENESIS Standard ilə müqayisədə üç metrikdə statistik üstünlük göstərib. Yaddaşın əlavə faydası təsdiqlənməyib. Fixed ümumi yardımda daha yaxşıdır.','GENESIS improved three metrics versus Standard with statistical support. Memory benefit was not established. Fixed has higher coverage.','GENESIS статистически улучшил три метрики относительно Standard. Польза памяти не подтверждена. Fixed имеет больший охват.'))
 st.dataframe(pd.read_csv(e.ROOT/'paired_ci.csv'),hide_index=True); st.caption(T('95% etibar intervalı sıfırı əhatə edirsə, fərq qeyri-müəyyəndir. violation burada 0–1 şkalasındadır.','If the 95% interval includes zero, the difference is uncertain. Violation is on a 0–1 scale here.','Если 95% интервал включает ноль, различие неопределённо. violation здесь в шкале 0–1.'))
else:
 st.header(page)
 if page==pages[4]:
  sections=[(T('İnsanlar və dövlət','People and government','Люди и государство'),T('Gələcəkdə yardım planlarının müqayisəsi, az xidmət alan ərazilərin aşkarlanması və resurs bölgüsünün təhlili üçün istifadə oluna bilər.','Potential decision support for comparing aid plans, identifying underserved areas and analyzing resource allocation.','Потенциальная поддержка решений: сравнение планов помощи, поиск недостаточно обслуженных районов и анализ распределения ресурсов.')),(T('Qlobal potensial','Global potential','Глобальный потенциал'),T('Başqa şəhərlərin əhali məlumatları ilə metod yenidən sınaqdan keçirilə bilər. Logistika və enerji bölgüsü gələcək tədqiqat mövzularıdır.','Other cities could be tested with their population data. Logistics and energy allocation are future research directions.','Можно испытать метод на данных других городов. Логистика и энергетика — будущие направления.')),(T('Məhdudiyyətlər','Limitations','Ограничения'),T('Sintetik böhranlar, düz xətt məsafələri, təxmini əhali, real xəstəxana tutumu yoxdur. Yaddaş faydası sübut edilməyib; yenilik auditi tamamlanmayıb.','Synthetic crises, straight-line distances, estimated population, no hospital capacities. Memory benefit unproven; novelty audit incomplete.','Синтетические кризисы, расстояния по прямой, оценки населения, нет вместимости больниц. Польза памяти не доказана; аудит новизны не завершён.')),(T('Növbəti addımlar','Next steps','Следующие шаги'),T('Real yollar, tarixi fəlakət məlumatları, digər şəhərlər və mütəxəssis yoxlaması. İnsan qərarverici olaraq qalmalıdır.','Real roads, historical disasters, other cities and expert validation. Humans must retain decision authority.','Реальные дороги, исторические бедствия, другие города и экспертная проверка. Решения остаются за людьми.'))]
 else:
  sections=[(T('Hansı AI?','Which AI?','Какой ИИ?'),T('Genetik alqoritm: seçim, irsiyyət və mutasiya. Neyron şəbəkəsi deyil.','Genetic algorithm: selection, inheritance and mutation. Not a neural network.','Генетический алгоритм: отбор, наследование, мутация. Не нейросеть.')),(T('Real insanlar xilas edilib?','Were real people rescued?','Спасены реальные люди?'),T('Xeyr. Real əhali təxminləri üzərində sintetik yardım vahidləri modelləşdirilib.','No. Synthetic aid units are modeled on real population estimates.','Нет. Синтетические единицы помощи моделируются на оценках населения.')),(T('GENESIS həmişə qalibdir?','Does GENESIS always win?','GENESIS всегда побеждает?'),T('Xeyr. Fixed daha çox ümumi yardım göstərir. GENESIS Standard ilə müqayisədə ədalət və effektivlikdə yaxşı kompromis yaradır.','No. Fixed delivers more total aid. GENESIS offers a better fairness/efficiency tradeoff versus Standard.','Нет. Fixed обеспечивает больше общей помощи. GENESIS улучшает компромисс справедливости и эффективности относительно Standard.')),(T('Yenilik nədir?','What is the contribution?','В чём вклад?'),T('Real əhali məlumatlı simulyasiyada ədalət cəriməsinin və təkamül yaddaşının müqayisəli qiymətləndirilməsi. Dünya üzrə ilk metod olduğunu iddia etmirik.','Comparative evaluation of fairness penalties and evolutionary memory in a population-based simulation. No world-first claim.','Сравнительная оценка штрафа справедливости и эволюционной памяти в симуляции населения. Не заявляем мировое первенство.'))]
 for h,b in sections: st.subheader(h); st.write(b)
st.sidebar.caption('GENESIS · Research prototype · WorldPop 2025')
