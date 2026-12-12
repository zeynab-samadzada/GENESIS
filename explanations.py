# Additional teaching content; executed in the app's existing namespace.
if page==pages[0]:
 explain('''### Niyə bu layihə lazımdır?
 Təsəvvür et ki, şəhərdə 1000 yardım vahidinə ehtiyac var, amma komandalar ən çox 800 vahid çatdıra bilər. Hamısını mərkəzə göndərsək, kənar ərazilər köməksiz qala bilər. Məqsəd həm çox yardım çatdırmaq, həm də ən zəif təmin olunan regionu unutmamaqdır.

 **Real və virtual məlumat:** Bakı ətrafındakı 400 hüceyrənin əhali təxminləri WorldPop-dandır. Böhran mərkəzi, ehtiyac və komandalar isə kompüterdə yaradılır. 1000 vahid 1000 insan demək deyil.

 **Sistem necə işləyir?** Hər komanda mümkün hüceyrələrə bal verir, ən yüksək balı seçir, yardım çatdırır və qalan ehtiyacı yeniləyir. Təkamül alqoritmi bu balın dörd çəkisini təkrar sınaqdan keçirir. Nəticədə bütün komandaların istifadə etdiyi ortaq qərar qaydası yaranır.''','''### Why does this project matter?
 Imagine a city needing 1,000 aid units, while teams can deliver at most 800. Sending everything downtown may leave outlying areas without help. We want both high total delivery and protection against neglect of the least-served region.

 **Real versus virtual:** WorldPop provides population estimates for 400 cells around Baku. Crisis locations, demand and teams are simulated. 1,000 units do not mean 1,000 people.

 **How it works:** Each team scores feasible cells, chooses the highest score, delivers aid and updates remaining demand. Evolution repeatedly tests four scoring weights, producing a shared decision rule for all teams.''','''### Зачем нужен проект?
 Представьте город, которому нужно 1000 единиц помощи, а команды могут доставить максимум 800. Если направить всё в центр, окраины могут остаться без помощи. Цель — высокий общий охват без игнорирования слабейшего региона.

 **Реальные и виртуальные данные:** WorldPop предоставляет оценки населения 400 ячеек вокруг Баку. Очаги кризиса, потребности и команды моделируются. 1000 единиц не означают 1000 человек.

 **Как работает система:** Команда оценивает доступные ячейки, выбирает лучшую, доставляет помощь и обновляет остаток потребности. Эволюция многократно проверяет четыре веса общей стратегии.''')
elif page==pages[1]:
 explain('''### Təcrübəni necə aparmalı?
 1. Böhran mərkəzini seç. Yayılma parametrini artıranda ehtiyac daha geniş əraziyə yayılır; ümumi ehtiyac yenə 1000 vahiddir.
 2. Standart və GENESIS metodlarını seç. Eyni başlanğıc kodu eyni agent mövqelərini yaradır. Beləliklə müqayisə ədalətlidir.
 3. Raundu 0-dan 4-ə dəyiş. Qırmızı nöqtələr qalan ehtiyacı, firuzəyi nöqtələr agentləri göstərir. Raund 0-da yardım hələ çatdırılmayıb.
 4. Yekun cədvəldə ümumi yardım, ən zəif region, məsafə və yardım/km göstəricilərini müqayisə et. Bir ssenari bütün metodun üstünlüyünü sübut etmir.

 Hər agent raundda maksimum 10 vahid çatdırır və bütün simulyasiyada 12 km düz xətt məsafəsi qət edə bilər. Xəritədə küçələr görünsə də, alqoritm yol şəbəkəsi ilə marşrut hesablamır.''','''### How to conduct the experiment
 1. Choose a crisis center. Increasing spread distributes need more widely; total demand remains 1,000 units.
 2. Select Standard and GENESIS. The same seed gives identical initial team positions for a fair comparison.
 3. Move the round slider from 0 to 4. Red points show remaining need; teal points show agents. No aid has been delivered at round 0.
 4. Compare total coverage, worst region, distance and aid/km in the final table. One scenario cannot establish overall superiority.

 Each agent delivers at most 10 units per round and travels at most 12 straight-line km in total. Street tiles are context, not a road-routing model.''','''### Как провести эксперимент
 1. Выберите очаг. Увеличение ширины распределяет потребность по большей территории; сумма остаётся 1000.
 2. Выберите обычную эволюцию и GENESIS. Одинаковое начальное число задаёт одинаковые позиции команд.
 3. Перемещайте раунд от 0 до 4. Красные точки — остаток потребности, бирюзовые — агенты. В раунде 0 помощь ещё не доставлена.
 4. Сравните общий охват, слабейший регион, расстояние и помощь/км. Один сценарий не доказывает превосходство.

 Агент доставляет до 10 единиц за раунд и проходит до 12 км по прямой за всю симуляцию. Уличная подложка не используется для маршрутизации.''')
elif page==pages[2]:
 explain('''### Dörd gen nə deməkdir?
 G1 — qalan böyük ehtiyaca üstünlük; G2 — uzaq məsafəyə cərimə; G3 — eyni raundda artıq seçilmiş hüceyrəyə cərimə; G4 — ehtiyacının böyük hissəsi hələ qarşılanmamış hüceyrəyə üstünlük. Bunlar bioloji gen deyil, 0–1 arası rəqəmlərdir.

 **Seçim və mutasiya:** 12 namizəd strategiya eyni ssenarilərdə yoxlanılır. Ən yaxşı dördü saxlanır, səkkiz yeni namizəd onların çəkilərinə kiçik təsadüfi dəyişiklik etməklə yaradılır. 12 nəsil qiymətləndirilir. Çarpazlaşdırma yoxdur.

 **Yaddaş:** əvvəlki böhran ailəsinin üç yaxşı strategiyası yeni axtarışa başlanğıc kimi verilir. Bu, insan yaddaşı deyil. Əlavə faydası testdə təsdiqlənməyib.

 **Ədalət cəriməsi:** məsələn, ümumi yardım 60%, ən zəif region 5% olarsa, bir ssenarinin balı 60 − 4×5 = 40 olur. Ən zəif region 10% və yuxarıdırsa cərimə sıfırdır. Qrafikdə üfüqi ox nəsil, şaquli ox yardım faizi və ya çatışmazlıqdır. Fitness yaxşılaşsa da hər göstərici ayrıca artmaya bilər. Canlı laboratoriya kiçik inkişaf nümunəsidir, yekun test deyil.''','''### What are the four genes?
 G1 rewards large remaining demand; G2 penalizes distance; G3 penalizes a cell already assigned in the current round; G4 rewards a high fraction of unmet demand. These are numbers between 0 and 1, not biological genes.

 **Selection and mutation:** 12 candidate policies face identical scenarios. Four survive and eight new candidates are produced by small random changes to their weights. Twelve generations are evaluated, without crossover.

 **Memory:** three strong policies from a previous crisis family seed the new search. This is not human memory, and its additional benefit was not established.

 **Fairness penalty:** if coverage is 60% and the weakest region gets 5%, the scenario score is 60 − 4×5 = 40. At 10% or above, the penalty is zero. The chart's horizontal axis is generation; the vertical axis shows coverage or deficit. Fitness can improve without every metric increasing. The live lab is a small development demonstration, not the final test.''','''### Что означают четыре гена?
 G1 поощряет большую остаточную потребность; G2 штрафует расстояние; G3 штрафует повторное назначение в текущем раунде; G4 поощряет высокую долю неудовлетворённой потребности. Это числа от 0 до 1, а не биологические гены.

 **Отбор и мутация:** 12 стратегий проверяются в одинаковых сценариях. Четыре сохраняются, восемь создаются небольшими случайными изменениями весов. Оцениваются 12 поколений без скрещивания.

 **Память:** три хорошие стратегии прежнего семейства кризисов используются при старте нового поиска. Дополнительная польза не доказана.

 **Штраф:** при охвате 60% и охвате слабейшего региона 5% балл равен 60 − 4×5 = 40. При 10% и выше штраф нулевой. Горизонтальная ось — поколение, вертикальная — охват или дефицит. Улучшение целевой функции не гарантирует роста каждой метрики. Это демонстрация, не итоговый тест.''')
elif page==pages[3]:
 explain('''### Eksperimentlərin məntiqi
 **Mərhələ 1:** sadə qərar qaydaları ilə simulyatorun davranışını yoxladıq. **Mərhələ 2:** ədaləti birinci yerə qoyduqda ümumi yardımın ciddi azaldığını gördük. **Mərhələ 3:** yardım və ədalət arasında yumşaq cərimə ilə balans axtardıq. 12 ayrıca validasiya ssenarisi cərimə çəkisini seçmək üçün, 30 yeni ssenari yekun test üçün istifadə edildi. Təkamül 10 dəfə təkrarlandı.

 **Yeddi metod:** ən yaxın məsafəni seçir; ən böyük ehtiyac qalan ehtiyacı seçir; sabit strategiya əvvəlcədən müəyyən edilmiş çəkilərdən istifadə edir; standart təkamül ümumi yardımı optimallaşdırır; yaddaşlı təkamül əvvəlki strategiyalardan başlayır; ədalətli təkamül cərimə əlavə edir; GENESIS yaddaş və cəriməni birləşdirir.

 **Qrafiklərin oxunuşu:** üfüqi ox metod, şaquli ox göstəricinin qiymətidir. Sütun rəngi metodu fərqləndirir, yaxşı və ya pis olmasını yox.

 - Ümumi yardım: GENESIS 55.02%, standart 57.18%, sabit 58.53%. GENESIS daha çox ümumi yardım göstərmir.
 - Ən zəif region: 9.26%-dən 12.85%-ə yüksəliş, +3.59 faiz bəndi. Bu, ən zəif regionun orta təminatının artmasıdır.
 - 10% həddinin pozulması: 68.67%-dən 51.33%-ə düşüb. Problem azalıb, amma həll olunmayıb.
 - Yardım/km: 2.86-dan 3.43-ə yüksəlib. Bu, hər modelləşdirilmiş kilometrə daha çox yardım deməkdir; real yanacaq qənaəti deyil.

 **Elmi nəticə:** standartla müqayisədə üç göstəricinin etibar intervalı sıfırı əhatə etmir. Ümumi yardım fərqinin intervalı sıfırı əhatə edir. Ədalətli təkamüllə müqayisədə yaddaşın əlavə faydası təsdiqlənmir. Sabit strategiya ümumi yardımda daha yaxşıdır.

 **Hədəflər:** 54% ümumi yardım və 12% ən zəif region hədəfləri ödənib; maksimum 45% pozuntu və minimum 3.5 yardım/km hədəfləri ödənməyib.''','''### Experimental logic
 **Stage 1:** tested simple decision rules. **Stage 2:** prioritizing fairness first caused a large coverage loss. **Stage 3:** searched for a balance using a soft penalty. Twelve separate validation scenarios selected the penalty; 30 new scenarios formed the final test. Evolution was repeated ten times.

 **Seven methods:** Nearest chooses short distances; Need first chooses large remaining demand; Fixed uses preset weights; Standard evolves total coverage; Memory seeds from earlier policies; Balanced adds a fairness penalty; GENESIS combines memory and penalty.

 **Reading charts:** the horizontal axis is the method, the vertical axis is the metric. Colors identify methods, not success or failure.

 - Coverage: GENESIS 55.02%, Standard 57.18%, Fixed 58.53%. GENESIS does not deliver the most total aid.
 - Worst region: 9.26% to 12.85%, +3.59 percentage points in average weakest-region coverage.
 - Threshold violations: 68.67% to 51.33%. The problem is reduced, not solved.
 - Aid/km: 2.86 to 3.43. More aid per modeled kilometer, not measured fuel savings.

 **Scientific conclusion:** three differences versus Standard have intervals excluding zero; coverage does not. Additional memory benefit versus Balanced is not established. Fixed has higher total coverage.

 **Targets:** 54% coverage and 12% worst-region coverage were met; at most 45% violations and at least 3.5 aid/km were not.''','''### Логика экспериментов
 **Этап 1:** проверка простых правил. **Этап 2:** приоритет справедливости сильно снизил общий охват. **Этап 3:** поиск баланса мягким штрафом. 12 отдельных сценариев валидации использованы для выбора штрафа, 30 новых — для теста. Эволюция повторена 10 раз.

 **Семь методов:** ближайшая ячейка; максимальная потребность; фиксированные веса; обычная эволюция охвата; эволюция с памятью; эволюция со штрафом; GENESIS объединяет память и штраф.

 **Графики:** горизонтальная ось — метод, вертикальная — значение метрики. Цвет обозначает метод, а не успех.

 - Общий охват: GENESIS 55.02%, обычная эволюция 57.18%, фиксированная 58.53%.
 - Слабейший регион: рост с 9.26% до 12.85%, +3.59 процентного пункта.
 - Нарушения порога: снижение с 68.67% до 51.33%. Проблема не решена полностью.
 - Помощь/км: рост с 2.86 до 3.43. Это модельная эффективность, не измеренная экономия топлива.

 **Вывод:** три интервала различий с обычной эволюцией исключают ноль; интервал общего охвата включает ноль. Дополнительная польза памяти не доказана. Фиксированная стратегия лучше по общему охвату.

 **Цели:** 54% общего охвата и 12% слабейшего региона достигнуты; максимум 45% нарушений и минимум 3.5 помощи/км — нет.''')
elif page==pages[4]:
 explain('''### Praktik tətbiq ssenariləri və inkişaf planı
 **Dövlət:** fövqəladə hallar qurumu gələcəkdə müxtəlif anbar və komanda yerləşdirmələrini sınaqdan keçirə, hansı ərazilərin davamlı olaraq az yardım aldığını görə bilər. Bu, real qərardan əvvəl virtual məşqdir.

 **İnsanlar:** kənar məhəllələrin nəzərdən qaçması riskini azaltmaq məqsədi daşıyır. Hazırkı model fərdi yaş, əlillik və tibbi ehtiyacları bilmir; coğrafi ədalət sosial ədalətin yalnız bir hissəsidir.

 **Dünya:** eyni yanaşma başqa şəhərlərdə yerli əhali, yollar və risk məlumatları ilə yenidən qiymətləndirilə bilər. Bir şəhərin nəticəsi digər şəhərə avtomatik keçmir.

 **İnkişaf ardıcıllığı:** (1) yol şəbəkəsi və bağlanmış yollar; (2) real hadisə və anbar məlumatları; (3) həssas əhali və tibbi prioritetlər; (4) müxtəlif şəhərlərdə müstəqil test; (5) mütəxəssis nəzarətində pilot. Hər addımda sabit strategiya ilə müqayisə və səhv qərarların təhlili aparılmalıdır.

 **Etik sərhəd:** sistem insan həyatının dəyərini hesablamır və real yardım qərarını müstəqil verməməlidir. Hazırkı nəticələr potensialı göstərir, real xilasetmə və maliyyə qənaətini sübut etmir.''','''### Practical applications and development roadmap
 **Government:** emergency agencies could eventually test alternative depot and team placements and identify persistently underserved areas. This would be virtual rehearsal before real decisions.

 **People:** the aim is to reduce neglect of outlying neighborhoods. The current model does not know individual age, disability or medical needs; geographic fairness is only one part of social fairness.

 **Global:** the approach could be reevaluated in other cities with local population, road and hazard data. Results from one city do not automatically transfer.

 **Roadmap:** (1) road networks and closures; (2) historical events and depot data; (3) vulnerable populations and medical priorities; (4) independent tests across cities; (5) expert-supervised pilot. Compare against fixed policies and analyze failures at each step.

 **Ethics:** the system does not value human lives or make autonomous real aid decisions. Current results demonstrate potential, not actual rescues or financial savings.''','''### Практическое применение и план развития
 **Государство:** службы ЧС в будущем смогут проверять размещение складов и команд и выявлять районы с устойчиво низким охватом. Это виртуальная тренировка перед решениями.

 **Люди:** цель — снизить риск игнорирования окраин. Модель не учитывает индивидуальный возраст, инвалидность и медицинские потребности; географическая справедливость — лишь часть социальной.

 **Мир:** подход можно заново проверить в других городах с местными данными населения, дорог и рисков. Результаты одного города не переносятся автоматически.

 **План:** (1) дорожная сеть и перекрытия; (2) реальные события и склады; (3) уязвимые группы и медицинские приоритеты; (4) независимые тесты в разных городах; (5) пилот под контролем специалистов. На каждом этапе сравнивать с фиксированной стратегией и анализировать ошибки.

 **Этика:** система не оценивает ценность человеческой жизни и не должна самостоятельно принимать реальные решения о помощи. Результаты показывают потенциал, а не реальные спасения или экономию.''')
else:
 explain('''### Münsif qarşısında 60 saniyəlik izah
 Biz Bakı əhali məlumatları üzərində virtual böhran yaratdıq. Məqsəd məhdud yardımı həm səmərəli, həm də daha ədalətli bölməkdir. Komandaların qərar qaydasını dörd rəqəm idarə edir. Təkamül yaxşı qaydaları seçir və mutasiya edir. Standart təkamüllə müqayisədə ən zəif regionun təminatı 9.26%-dən 12.85%-ə qalxdı, amma ümumi yardım bir qədər azaldı. Bu prototipdir, real xilasetmə sistemi deyil.

 **Niyə neyron şəbəkəsi yox?** Burada etiketli proqnoz problemi deyil, məhdud resursla qərar qaydasının optimallaşdırılması problemi var.

 **Niyə 30 test?** Bir təsadüfi böhran uğurlu ola bilər. Ayrı test ssenariləri və 10 təkrar nəticənin sabitliyini qiymətləndirməyə kömək edir.

 **Niyə 10%?** Tədqiqatda seçilmiş regional xidmət hədəfidir, rəsmi humanitar standart deyil.

 **Yaddaş işlədimi?** Əlavə üstünlük statistik olaraq təsdiqlənmədi. Mənfi nəticəni gizlətmirik.

 **Növbəti sınaq nədir?** Real yol şəbəkəsi, tarixi hadisələr və başqa şəhərlərdə müqayisə.''','''### A 60-second defense
 We created virtual crises using Baku population data. The aim is to distribute limited aid efficiently and more fairly. Four numbers control the teams' shared decision rule. Evolution selects and mutates good rules. Compared with Standard, weakest-region coverage rose from 9.26% to 12.85%, while total coverage fell slightly. This is a prototype, not an operational rescue system.

 **Why not a neural network?** This is constrained policy optimization, not labeled prediction.

 **Why 30 tests?** One random crisis can be lucky. Separate scenarios and ten repetitions help assess stability.

 **Why 10%?** It is a research service target, not an official humanitarian standard.

 **Did memory work?** Its additional benefit was not statistically established. We report negative results too.

 **Next experiment?** Real road networks, historical events and comparisons in other cities.''','''### Защита за 60 секунд
 Мы создали виртуальные кризисы на данных населения Баку. Цель — эффективно и справедливее распределять ограниченную помощь. Четыре числа управляют общей стратегией команд. Эволюция отбирает и мутирует хорошие правила. Охват слабейшего региона вырос с 9.26% до 12.85%, но общий охват немного снизился. Это прототип, не оперативная система спасения.

 **Почему не нейросеть?** Это оптимизация стратегии с ограничениями, а не прогноз по размеченным данным.

 **Почему 30 тестов?** Один кризис может оказаться удачным. Отдельные сценарии и десять повторов помогают оценить устойчивость.

 **Почему 10%?** Это исследовательская цель, не официальный гуманитарный стандарт.

 **Работает ли память?** Дополнительная польза статистически не подтверждена. Отрицательные результаты тоже важны.

 **Следующий эксперимент?** Реальные дороги, исторические события и другие города.''')
