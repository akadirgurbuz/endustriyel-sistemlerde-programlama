#!/usr/bin/env python3
"""Statik siteyi uretir: python3 build.py  ->  tr/ ve en/ klasorleri (site ana sayfasi + her ders icin tr/<ders>/, en/<ders>/)."""
import os, shutil, html
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.abspath(__file__))
AUTHOR = "Abdulkadir Gürbüz"
GH = os.environ.get("ESP_GH_REPO", "akadirgurbuz/endustriyel-sistemlerde-programlama").strip()        # kullanici/depo-adi (Colab ve geri bildirim baglantilari icin)
SITE_URL = os.environ.get("ESP_SITE_URL", "https://akadirgurbuz.github.io/endustriyel-sistemlerde-programlama/").strip()  # yayin adresi (atif metni ve 404 sayfasi icin)
BASE = urlparse(SITE_URL).path if SITE_URL else "./"
SITE = {"tr": "Açık Ders Materyalleri", "en": "Open Course Materials"}   # site adi; dersler asagida COURSES listesindedir

UI = {
 "tr": dict(home="Ana sayfa", topics="Konular", map="Yöntem haritası", about="Hakkında", lang_name="English", lang_code="en",
   field="Endüstri mühendisliği", courses="Dersler", go="Derse git", browse="Derslere göz at", n_topics="{n} konu", n_demos="{n} etkileşimli deney", n_nb="{n} Python defteri", dl="Defteri indir (.ipynb)", dl_note="Python (Jupyter/Colab) defteri; Colab’a yükleyerek çalıştırabilirsiniz.",
   steps="Adım adım yaklaşım", take="Akılda kalsın", gl="Mini sözlük", refs="Kaynaklar", demo="Kendiniz deneyin", prev="Önceki", next="Sonraki", week="Hafta",
   footer1="Bolu Abant İzzet Baysal Üniversitesi, Mühendislik Fakültesi, Endüstri Mühendisliği Bölümü",
   footer2="Bu sayfalardaki içerik eğitim amaçlıdır; kaynak göstererek kullanabilirsiniz (<a href=\"https://creativecommons.org/licenses/by-nc-sa/4.0/deed.tr\" target=\"_blank\" rel=\"noopener\">CC BY-NC-SA 4.0</a>).",
   start="Konulara başla", maphead="Hangi problemde hangi yöntem?", maplead="Bir problemle karşılaşınca ilk soru “elimde ne var, ne istiyorum?” sorusudur. Aşağıdaki harita, dönem boyunca işlenen yöntemleri bu soruya göre dizer.",
   lang_switch="Bu sayfanın İngilizcesi", colab="Colab’da aç"),
 "en": dict(home="Home", topics="Topics", map="Method map", about="About", lang_name="Türkçe", lang_code="tr",
   field="Industrial engineering", courses="Courses", go="Go to the course", browse="Browse the courses", n_topics="{n} topics", n_demos="{n} interactive experiments", n_nb="{n} Python notebooks", dl="Download notebook (.ipynb)", dl_note="Python (Jupyter/Colab) notebook; upload it to Colab to run it. Comments inside the notebook are in Turkish.",
   steps="Step by step", take="Key takeaways", gl="Mini glossary", refs="References", demo="Try it yourself", prev="Previous", next="Next", week="Week",
   footer1="Bolu Abant İzzet Baysal University, Faculty of Engineering, Department of Industrial Engineering",
   footer2="The content is for educational use; you may reuse it with attribution (<a href=\"https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en\" target=\"_blank\" rel=\"noopener\">CC BY-NC-SA 4.0</a>).",
   start="Start with the topics", maphead="Which method for which problem?", maplead="When a problem lands on your desk, the first question is “what do I have, and what do I want?” The map below orders the methods of the course by that question.",
   lang_switch="Turkish version of this page", colab="Open in Colab"),
}

# ---------------- konular ----------------
TOPICS = [
 dict(slug="process", week="1", nb=None, demos=[],
  tr=dict(title="Bilimsel Proje Süreci", sub="Problemden sonuca beş adım",
   lead="Rastgele kod yazmak çözüm üretmez. Her proje, aynı beş adımlı iskeleti izlediğinde hem düzenli hem tekrarlanabilir olur. Dönemin bütün konuları bu iskeletin içinde yer alır.",
   steps=[("Problem tanımlama", "Kim, neyi, neden iyileştirmek istiyor? Ölçüt nedir (süre, maliyet, bekleme)? Kampüs yemekhanesinde öğle kuyruğu örneğinde amaç, ortalama bekleme süresini kabul edilebilir bir sınırın altında tutmaktır."),
          ("Değişken ve veri belirleme", "Hangi büyüklükler sonucu etkiler (gelen kişi sayısı, kasa sayısı, işlem süresi) ve bunlar hangi veriden gelir? Veri yoksa nasıl toplanır?"),
          ("Metodoloji seçimi", "Problemin yapısı yöntemi belirler: karar ve kısıt varsa doğrusal programlama, rastgelelik ve kuyruk varsa benzetim, etiketli geçmiş veri varsa sınıflandırma gibi. Yöntem haritasına bakın."),
          ("Programlama ve uygulama", "Modeli koda dökün: küçük bir kuyruk benzetimi bile yirmi satırlık bir sözde kodla başlar. Önce küçük örneği elle çözüp kodun sonucuyla karşılaştırın."),
          ("Sonuçların değerlendirilmesi", "Sonuç problemi çözdü mü? Hangi varsayımlara bağlı? Duyarlılığa bakın, sınırlılıkları açıkça yazın.")],
   take=["Önce problem, sonra yöntem: yöntemi veri ve soru belirler.", "Küçük örneği elle çözmek, kodun doğruluğunu sınamanın en ucuz yoludur.", "Her sonuç varsayımlarıyla birlikte raporlanır."],
   gl=[("Karar değişkeni", "Modelde değeri bizim seçtiğimiz büyüklük."), ("Ölçüt", "Çözümün iyiliğini ölçen sayı."), ("Varsayım", "Modelin doğru kabul ettiği, ama dünyada geçerli olmayabilecek öncül.")],
   refs=["Law, A. M. (2015). Simulation Modeling and Analysis (5. bs.). McGraw-Hill. (Bir çalışmanın baştan sona kurgulanışı için bölüm 1.)"]),
  en=dict(title="The Scientific Project Process", sub="Five steps from problem to result",
   lead="Writing code at random does not produce solutions. When every project follows the same five-step skeleton it becomes orderly and repeatable. All other topics in the course sit inside this skeleton.",
   steps=[("Define the problem", "Who wants to improve what, and why? What is the criterion (time, cost, waiting)? In the campus canteen lunch-queue example the aim is to keep mean waiting time below an acceptable limit."),
          ("Identify variables and data", "Which quantities drive the outcome (arrivals, number of tills, service time) and where does the data come from? If there is none, how will it be collected?"),
          ("Choose the methodology", "The structure of the problem selects the method: decisions and constraints point to linear programming, randomness and queues to simulation, labelled historical data to classification. See the method map."),
          ("Programming and implementation", "Turn the model into code: even a small queue simulation starts as twenty lines of pseudocode. Solve the small example by hand first and compare it with the code."),
          ("Evaluate the results", "Did the result solve the problem? Which assumptions does it depend on? Check sensitivity and state the limitations plainly.")],
   take=["Problem first, method second: the question and the data decide the method.", "Solving a small example by hand is the cheapest way to test your code.", "Every result is reported together with its assumptions."],
   gl=[("Decision variable", "A quantity in the model whose value we choose."), ("Criterion", "The number that measures how good a solution is."), ("Assumption", "A premise the model treats as true but which may not hold in the world.")],
   refs=["Law, A. M. (2015). Simulation Modeling and Analysis (5th ed.). McGraw-Hill. (Chapter 1 for how a study is organised end to end.)"])),
 dict(slug="lp", week="3", nb="lp.ipynb", demos=["lp"],
  tr=dict(title="Doğrusal Programlama", sub="Kısıtlı kaynakla en iyi karar",
   lead="Sınırlı makine ve işgücü saatiyle hangi üründen kaç adet üretmeliyiz ki kâr en çok olsun? Karar değişkenleri, bir amaç fonksiyonu ve kısıtlar yazılınca soru doğrusal programlama modeline dönüşür.",
   steps=[("Özetleme", "Metni tek cümlede ve bir tabloda özetleyin: ne var, ne kısıtlı, ne istiyoruz?"), ("Karar değişkenleri", "Değerini seçeceğimiz büyüklükler: örneğin A ve B ürününden üretilecek adet."), ("Amaç fonksiyonu", "Kâr = 40A + 30B gibi, enbüyüklenecek ya da enküçüklenecek doğrusal ifade."), ("Kısıtlar", "Her kaynak için bir eşitsizlik: 2A + B ≤ makine saati. Talep üst sınırı gibi sınırlar da kısıttır."), ("İşaret kısıtlamaları", "Üretim miktarı negatif olamaz: A, B ≥ 0."), ("Çözüm", "Uygun bölgenin köşelerinden biri en iyidir. Sağdaki grafikte köşe noktalarını ve amaç doğrusunu görebilirsiniz.")],
   take=["Doğrusal modelde en iyi çözüm daima uygun bölgenin bir köşesindedir.", "Kâr katsayıları değişince en iyi köşe değişebilir (duyarlılık analizi).", "Önce modeli kâğıtta yazın, sonra çözücüye verin."],
   gl=[("Uygun bölge", "Tüm kısıtları sağlayan çözümlerin kümesi."), ("Köşe noktası", "Birden fazla kısıtın kesiştiği, uygun bölgenin tepe noktası."), ("Amaç fonksiyonu", "Enbüyüklenecek ya da enküçüklenecek ölçüt.")],
   refs=["Hillier, F. S. & Lieberman, G. J. (2021). Introduction to Operations Research (11. bs.). McGraw-Hill.", "Dantzig, G. B. (1963). Linear Programming and Extensions. Princeton University Press."]),
  en=dict(title="Linear Programming", sub="The best decision under limited resources",
   lead="With limited machine and labour hours, how many units of each product should we make to maximise profit? Once decision variables, an objective function and constraints are written down, the question becomes a linear programme.",
   steps=[("Summarise", "Condense the text into one sentence and one table: what do we have, what is limited, what do we want?"), ("Decision variables", "The quantities whose values we choose, e.g. the units of products A and B to make."), ("Objective function", "A linear expression to maximise or minimise, such as profit = 40A + 30B."), ("Constraints", "One inequality per resource: 2A + B ≤ machine hours. A demand cap is a constraint too."), ("Sign restrictions", "Production cannot be negative: A, B ≥ 0."), ("Solve", "One corner of the feasible region is optimal. The chart on the right shows the corners and the objective line.")],
   take=["In a linear model the optimum always sits at a corner of the feasible region.", "When profit coefficients change, the best corner can change (sensitivity analysis).", "Write the model on paper first, then give it to a solver."],
   gl=[("Feasible region", "The set of solutions satisfying every constraint."), ("Corner point", "A vertex of the feasible region where constraints intersect."), ("Objective function", "The criterion to maximise or minimise.")],
   refs=["Hillier, F. S. & Lieberman, G. J. (2021). Introduction to Operations Research (11th ed.). McGraw-Hill.", "Dantzig, G. B. (1963). Linear Programming and Extensions. Princeton University Press."])),
 dict(slug="forecasting", week="4", nb="forecasting.ipynb", demos=["forecast"],
  tr=dict(title="Tahminleme", sub="Geçmişten geleceğe: hangi yöntem daha iyi?",
   lead="Sipariş, talep ya da kayıt sayısını önceden kestirmek planlamanın ilk adımıdır. Tek bir “en iyi” yöntem yoktur; hata ölçütüyle yarıştırıp seçilir.",
   steps=[("Veriyi inceleme", "Önce grafiğini çizin: eğilim, mevsim ve aykırı değer var mı?"), ("Model", "Basit doğrusal regresyon bir değişkenle, çoklu regresyon birkaç değişkenle tahmin eder; zaman serisi yöntemleri geçmiş değerleri kullanır."), ("Katsayılar", "En küçük kareler yöntemi, hata kareleri toplamını en azlayan doğruyu bulur; katsayı birim başına etkiyi söyler."), ("Doğrulama", "R² ve artıkların davranışı modelin açıklama gücünü gösterir; yalnızca tek değişkene bakmak yanıltabilir."), ("Yöntem karşılaştırma", "Naif, hareketli ortalama, üstel düzeltme ve doğrusal eğilim aynı veriyle denenir; MAE ve RMSE ile kıyaslanır."), ("Karar", "En düşük hatayı veren, yeni veride de tutarlı olan yöntem seçilir.")],
   take=["Tahmin kesin değildir; hata ölçütüyle birlikte sunulur.", "Mevsimli veride hareketli ortalama penceresi mevsim uzunluğuna denk gelirse mevsimi siler.", "Eğitimde görülen veriyle başarı ölçmek yanıltır; ayrı bir test dönemi bırakın."],
   gl=[("MAE", "Ortalama mutlak hata: tahmin ile gerçek arasındaki farkın mutlak değerlerinin ortalaması."), ("RMSE", "Hataların karelerinin ortalamasının karekökü; büyük hatalara daha çok ağırlık verir."), ("Üstel düzeltme", "Son gözleme α, geçmiş tahmine 1−α ağırlık veren yöntem.")],
   refs=["Hyndman, R. J. & Athanasopoulos, G. (2021). Forecasting: Principles and Practice (3. bs.). OTexts. https://otexts.com/fpp3/"]),
  en=dict(title="Forecasting", sub="From the past to the future: which method is better?",
   lead="Predicting orders, demand or record counts in advance is the first step of planning. There is no single best method; candidates compete on an error measure and the best one is chosen.",
   steps=[("Inspect the data", "Plot it first: is there a trend, seasonality, outliers?"), ("Model", "Simple linear regression forecasts from one variable, multiple regression from several; time-series methods use past values."), ("Coefficients", "Least squares finds the line minimising the sum of squared errors; a coefficient states the effect per unit."), ("Validate", "R² and the behaviour of residuals show explanatory power; looking at a single variable alone can mislead."), ("Compare methods", "Naive, moving average, exponential smoothing and linear trend are tried on the same data and compared by MAE and RMSE."), ("Decide", "Pick the method with the lowest error that stays consistent on new data.")],
   take=["A forecast is never exact; present it together with its error.", "On seasonal data a moving-average window equal to the season length erases the season.", "Scoring on the data used for fitting misleads; keep a separate test period."],
   gl=[("MAE", "Mean absolute error: the average of absolute differences between forecast and actual."), ("RMSE", "Root of the mean squared error; weights large errors more."), ("Exponential smoothing", "Weights the latest observation by α and the previous forecast by 1−α.")],
   refs=["Hyndman, R. J. & Athanasopoulos, G. (2021). Forecasting: Principles and Practice (3rd ed.). OTexts. https://otexts.com/fpp3/"])),
 dict(slug="scheduling", week="5", nb="scheduling.ipynb", demos=["sched"],
  tr=dict(title="Çizelgeleme", sub="İşleri hangi sırayla yapalım?",
   lead="Tek makinede altı iş varsa 720 farklı sıra vardır. Doğru sıra, ortalama akış süresini ve gecikmeleri belirgin biçimde değiştirir. Basit kurallar çoğu zaman şaşırtıcı biçimde iyidir.",
   steps=[("Karar", "Karar sıradır: hangi iş ilk, hangisi son."), ("Ölçütler", "Akış süresi (işin sistemde kaldığı süre), gecikme (teslim tarihini aşan süre) ve toplam bitiş süresi."), ("SPT kuralı", "En kısa işlem süreli iş önce: ortalama akış süresini en küçükler."), ("EDD kuralı", "En erken teslim tarihli iş önce: en büyük gecikmeyi en küçükler."), ("Karşılaştırma", "Aynı işlerde iki kuralın Gantt şemaları ve ölçütleri yan yana okunur."), ("Doğrulama", "Küçük örnekte tüm sıralar denenip kuralın gerçekten en iyiyi bulduğu görülür. İki makineli hatta Johnson kuralı benzer bir güvence verir.")],
   take=["Hangi ölçütü önemsediğiniz, hangi kuralı seçeceğinizi belirler.", "SPT ve EDD hızlıdır ama her ölçüt için en iyi değildir.", "Küçük örneklerde kaba kuvvet denemesi kuralı doğrulamanın en dürüst yoludur."],
   gl=[("SPT", "Shortest Processing Time: en kısa işlem süresi önce."), ("EDD", "Earliest Due Date: en erken teslim tarihi önce."), ("Makespan", "Tüm işlerin bitiş zamanı.")],
   refs=["Pinedo, M. L. (2016). Scheduling: Theory, Algorithms, and Systems (5. bs.). Springer.", "Johnson, S. M. (1954). Optimal two- and three-stage production schedules with setup times included. Naval Research Logistics Quarterly, 1(1), 61-68."]),
  en=dict(title="Scheduling", sub="In which order should we do the jobs?",
   lead="Six jobs on one machine can be sequenced in 720 ways. The right sequence changes mean flow time and tardiness markedly, and simple rules are often surprisingly good.",
   steps=[("Decision", "The decision is the sequence: which job first, which last."), ("Criteria", "Flow time (time a job spends in the system), tardiness (time beyond the due date) and total completion time."), ("SPT rule", "Shortest processing time first: minimises mean flow time."), ("EDD rule", "Earliest due date first: minimises maximum tardiness."), ("Compare", "Read the Gantt charts and metrics of both rules on the same jobs side by side."), ("Verify", "On a small instance try every sequence and see that the rule really finds the best. For a two-machine line Johnson’s rule gives a similar guarantee.")],
   take=["Which criterion you care about decides which rule to use.", "SPT and EDD are fast but not best for every criterion.", "On small instances brute force is the most honest way to verify a rule."],
   gl=[("SPT", "Shortest Processing Time first."), ("EDD", "Earliest Due Date first."), ("Makespan", "Completion time of all jobs.")],
   refs=["Pinedo, M. L. (2016). Scheduling: Theory, Algorithms, and Systems (5th ed.). Springer.", "Johnson, S. M. (1954). Optimal two- and three-stage production schedules with setup times included. Naval Research Logistics Quarterly, 1(1), 61-68."])),
 dict(slug="tsp", week="6", nb="tsp.ipynb", demos=["tsp"],
  tr=dict(title="Gezgin Satıcı Problemi ve Sezgisel Yöntemler", sub="Tüm turları denemek mümkün olmadığında",
   lead="Bir kurye depodan çıkıp tüm durakları dolaşıp dönecek: en kısa tur hangisi? Depo dahil beş noktada 12, on beş noktada 43 milyardan fazla tur vardır. Bu yüzden kısa sürede iyi çözüm veren sezgisel yöntemler gerekir.",
   steps=[("Matematiksel model", "Her durak tam bir kez ziyaret edilir, tur depoda biter; amaç toplam uzunluğu en azlamaktır."), ("Mesafe tablosu", "Karayolu için Manhattan, drone için Öklid gibi problemin hareketine uyan mesafe ölçüsünü seçin."), ("En yakın komşu", "Bulunduğun yerden en yakın ziyaret edilmemiş durağa git. Hızlıdır ama sonlara doğru uzun atlamalar yapabilir."), ("2-opt iyileştirme", "Turdan iki kenarı çıkarın, aradaki parçayı ters çevirin; tur kısalıyorsa uygulayın, kısalmıyorsa sonrakini deneyin."), ("Karşılaştırma", "Rastgele tur, en yakın komşu ve 2-opt sonrası uzunlukları kıyaslayın."), ("Doğrulama", "Küçük örnekte tüm turlar denenerek sezgisel çözümün en iyiden ne kadar uzak olduğu ölçülür.")],
   take=["Tur sayısı (n−1)!/2 hızıyla büyür; kaba kuvvet küçük örneklerle sınırlıdır.", "Sezgisel yöntem optimumu garanti etmez ama hızlıdır; sonucu kıyas noktasıyla birlikte raporlayın.", "2-opt, başlangıç turuna bağlıdır: farklı başlangıçtan farklı yerel en iyi çıkabilir."],
   gl=[("Sezgisel", "İyi ama optimal olduğu garanti edilmeyen çözüm üreten pratik kural."), ("Yerel en iyi", "Komşu değişimlerle artık iyileştirilemeyen çözüm."), ("Depo", "Turun başladığı ve bittiği nokta.")],
   refs=["Croes, G. A. (1958). A method for solving traveling-salesman problems. Operations Research, 6(6), 791-812."]),
  en=dict(title="Travelling Salesman and Heuristics", sub="When trying every tour is impossible",
   lead="A courier leaves the depot, visits every stop and returns: which tour is shortest? Five points including the depot give 12 tours, fifteen points give more than 43 billion. That is why heuristics that find good solutions quickly are needed.",
   steps=[("Mathematical model", "Each stop is visited exactly once, the tour ends at the depot; the aim is minimum total length."), ("Distance table", "Choose the distance measure that matches the movement: Manhattan for roads, Euclidean for a drone."), ("Nearest neighbour", "From where you are, go to the nearest unvisited stop. Fast, but it may make long jumps towards the end."), ("2-opt improvement", "Remove two edges of the tour and reverse the segment between them; apply the change if the tour gets shorter, otherwise try the next."), ("Compare", "Compare the lengths of a random tour, nearest neighbour and 2-opt."), ("Verify", "On a small instance try all tours and measure how far the heuristic is from the optimum.")],
   take=["The number of tours grows like (n−1)!/2; brute force is limited to small instances.", "A heuristic does not guarantee the optimum but it is fast; report it together with a benchmark.", "2-opt depends on the starting tour: different starts can give different local optima."],
   gl=[("Heuristic", "A practical rule that yields good, not provably optimal, solutions."), ("Local optimum", "A solution that no neighbouring change can improve."), ("Depot", "The point where the tour starts and ends.")],
   refs=["Croes, G. A. (1958). A method for solving traveling-salesman problems. Operations Research, 6(6), 791-812."])),
 dict(slug="simulation", week="7", nb="simulation.ipynb", demos=["mc", "pi"],
  tr=dict(title="Benzetim ve Monte Carlo", sub="Belirsizliği tekrar tekrar deneyerek anlamak",
   lead="Bir proje takvimi “en olası” sürelerin toplamı olarak tek sayıyla verilir; oysa her görevin süresi belirsizdir. Monte Carlo benzetimi, süreleri defalarca rastgele çekip sonucun dağılımını çıkarır.",
   steps=[("Model", "Görevler ve öncelik ilişkileri bir ağdır; proje süresi kritik yolun uzunluğudur."), ("Belirsizlik", "Her görev için en az, en olası ve en çok süre üçgen dağılımla ifade edilir; bilgisayar bu dağılımdan rastgele süre çeker."), ("Benzetim", "Binlerce kez çekilip proje süresi her seferinde hesaplanır; histogram sonucu gösterir."), ("Yüzdelik dilimler", "P80, “projenin %80 olasılıkla bu sürede bitmesi” demektir; takvim taahhüdü için tek ortalamadan daha anlamlıdır."), ("Karşılaştırma", "Plan süresi ile benzetim ortalaması aynı değildir: paralel yollar uzun süreyi daha olası kılar."), ("Tekrar sayısı", "Az tekrarda sonuç oynar; arttıkça kararlılaşır (hata ~ 1/√n).")],
   take=["Ortalama aldatır: dağılımın kuyruğuna ve yüzdelik dilimlerine bakın.", "Kritik yol sabit değildir; belirsizlik altında farklı görevler kritik olabilir.", "Monte Carlo’da doğruluk tekrar sayısıyla yavaş artar: 100 kat tekrar, 10 kat doğruluk."],
   gl=[("Monte Carlo", "Rastgele örneklemeyle sayısal sonuç elde etme yöntemi."), ("Üçgen dağılım", "En az, en olası ve en çok değerle tanımlanan basit dağılım."), ("P80", "Gözlemlerin %80’inin altında kaldığı değer.")],
   refs=["Law, A. M. (2015). Simulation Modeling and Analysis (5. bs.). McGraw-Hill.", "Metropolis, N. & Ulam, S. (1949). The Monte Carlo method. Journal of the American Statistical Association, 44(247), 335-341."]),
  en=dict(title="Simulation and Monte Carlo", sub="Understanding uncertainty by trying it many times",
   lead="A project schedule is usually one number, the sum of “most likely” durations, yet every task is uncertain. Monte Carlo simulation draws durations at random many times and recovers the distribution of the outcome.",
   steps=[("Model", "Tasks and precedence relations form a network; the project duration is the length of the critical path."), ("Uncertainty", "Each task gets a minimum, most likely and maximum duration as a triangular distribution; the computer draws random durations from it."), ("Simulate", "Draw thousands of times and compute the project duration each time; the histogram shows the outcome."), ("Percentiles", "P80 means “the project finishes within this time with 80% probability”, a better basis for a deadline promise than a single mean."), ("Compare", "The plan duration and the simulated mean are not the same: parallel paths make long durations more likely."), ("Replications", "With few replications the result is noisy; it stabilises as they grow (error ~ 1/√n).")],
   take=["The mean deceives: look at the tail and the percentiles of the distribution.", "The critical path is not fixed; under uncertainty different tasks can become critical.", "Monte Carlo accuracy grows slowly with replications: 100 times as many, 10 times the accuracy."],
   gl=[("Monte Carlo", "Obtaining numerical results through random sampling."), ("Triangular distribution", "A simple distribution defined by minimum, most likely and maximum."), ("P80", "The value below which 80% of observations lie.")],
   refs=["Law, A. M. (2015). Simulation Modeling and Analysis (5th ed.). McGraw-Hill.", "Metropolis, N. & Ulam, S. (1949). The Monte Carlo method. Journal of the American Statistical Association, 44(247), 335-341."])),
 dict(slug="queues", week="8", nb="queues.ipynb", demos=["queue", "markov"],
  tr=dict(title="Kuyruk Teorisi ve Markov Zincirleri", sub="Bekleme ve geçişleri formülle ve benzetimle okumak",
   lead="Banka kasasında kaç kişi çalışmalı? Gelen hızı, hizmet hızı ve kasa sayısı bilindiğinde bekleme süresi formülle hesaplanabilir; aynı sistemi benzetimle de kurup sonuçları karşılaştırırız. Markov zincirleri ise “yarınki durum yalnızca bugünkü duruma bağlıdır” varsayımıyla geçişleri modeller.",
   steps=[("Model", "Üç parametre ve bir koşul: geliş hızı λ, hizmet hızı μ, kasa sayısı c; sistemin kararlı olması için λ < cμ olmalıdır."), ("Formül", "Beklemek zorunda kalma olasılığı (Erlang C) ile beklemenin ortalaması iki parçanın çarpımıdır."), ("Hesap", "Kasa sayısı arttıkça bekleme önce hızla, sonra yavaş düşer; kullanım %100’e yaklaşınca patlar."), ("Little yasası", "Sistemdeki ortalama kişi sayısı L = λ·W: gelen hız ile ortalama kalış süresinin çarpımı."), ("Markov zinciri", "Durumlar (uçuşta, bakımda, arızalı) ve geçiş matrisi tanımlanır; bir ve iki gün sonrası matris çarpımıyla bulunur."), ("Denge dağılımı", "Yeterince gün sonra olasılıklar başlangıç durumundan bağımsız sabit bir dağılıma oturur; benzetim aynı sonucu verir.")],
   take=["Kullanım oranı %100’e yaklaşırken bekleme doğrusal değil patlayarak artar.", "Formül ve benzetim aynı sonucu vermiyorsa biri yanlış ya da varsayımları farklıdır.", "Markov zincirinde hafıza yoktur: gelecek yalnızca şimdiki duruma bağlıdır."],
   gl=[("ρ", "Kullanım oranı: λ / (cμ)."), ("Erlang C", "Çok kasalı kuyrukta beklemek zorunda kalma olasılığı."), ("Geçiş matrisi", "Satırı bugünkü, sütunu yarınki durumu gösteren, satır toplamları 1 olan matris.")],
   refs=["Gross, D., Shortle, J. F., Thompson, J. M. & Harris, C. M. (2018). Fundamentals of Queueing Theory (5. bs.). Wiley.", "Little, J. D. C. (1961). A proof for the queuing formula: L = λW. Operations Research, 9(3), 383-387."]),
  en=dict(title="Queueing Theory and Markov Chains", sub="Reading waiting and transitions with formulas and simulation",
   lead="How many tellers should a bank branch staff? Once the arrival rate, service rate and number of tills are known the waiting time can be computed by formula; we also build the same system as a simulation and compare. Markov chains model transitions under the assumption that tomorrow’s state depends only on today’s.",
   steps=[("Model", "Three parameters and one condition: arrival rate λ, service rate μ, number of servers c; stability requires λ < cμ."), ("Formula", "The probability of having to wait (Erlang C) times the mean wait given waiting gives the mean wait."), ("Compute", "As tills are added waiting first drops fast, then slowly; as utilisation approaches 100% it explodes."), ("Little’s law", "Mean number in the system L = λ·W: arrival rate times mean time spent."), ("Markov chain", "Define states (flying, maintenance, broken) and a transition matrix; the state after one and two days follows by matrix multiplication."), ("Steady state", "After enough days the probabilities settle at a distribution independent of the start; simulation agrees.")],
   take=["Near 100% utilisation waiting does not grow linearly, it explodes.", "If formula and simulation disagree one is wrong or their assumptions differ.", "A Markov chain has no memory: the future depends only on the present state."],
   gl=[("ρ", "Utilisation: λ / (cμ)."), ("Erlang C", "Probability of having to wait in a multi-server queue."), ("Transition matrix", "A matrix whose row is today’s state, column tomorrow’s, and whose rows sum to 1.")],
   refs=["Gross, D., Shortle, J. F., Thompson, J. M. & Harris, C. M. (2018). Fundamentals of Queueing Theory (5th ed.). Wiley.", "Little, J. D. C. (1961). A proof for the queuing formula: L = λW. Operations Research, 9(3), 383-387."])),
 dict(slug="sd", week="9", nb="sd.ipynb", demos=["sir"],
  tr=dict(title="Sistem Dinamiği", sub="Stoklar, akışlar ve geri besleme döngüleri",
   lead="Bir salgın, bir kurt popülasyonu ya da bir fabrikanın stoku aynı dille anlatılabilir: stoklar birikir, akışlar onları doldurur ya da boşaltır, döngüler davranışı doğurur. Sistem dinamiği bu yapıyı kurup zamanda ilerleterek davranışı gözlemler.",
   steps=[("Nedensellik", "Kim kimi etkiliyor? Okla gösterin; işaret (+/−) ekleyin ve döngüleri (pekiştiren, dengeleyen) okuyun."), ("Stok-akış", "Havuzlar (duyarlı, hasta, iyileşen) ve musluklar (bulaşma, iyileşme) çizilir."), ("Denklemler", "Her akış “oran × stok” biçimindedir; temel üreme sayısı R₀ = temas × bulaşma olasılığı × hastalık süresi."), ("Simülasyon", "Günlük küçük adımlarla ilerleyin; önce tahmin edin, sonra eğriyi okuyun."), ("Senaryolar", "“Ya şöyle olsaydı?”: temas sayısı veya aşı oranı değişince tepe ve süre nasıl değişir?"), ("Politika analizi", "Hangi müdahale tepe hasta sayısını kapasitenin altına çekiyor?")],
   take=["R₀ < 1 ise salgın sönümlenir; müdahaleler R₀’ı düşürmeye çalışır.", "Davranış, parametrelerden çok döngülerin yapısından doğar.", "Modelin gizli varsayımlarını (herkes aynı, süre sabit, rastgelelik yok) yazın."],
   gl=[("Stok", "Zamanla birikebilen büyüklük."), ("Akış", "Stoğu doldurup boşaltan hız."), ("R₀", "Bir hastanın bağışıklıksız toplumda ortalama kaç kişiye bulaştırdığı.")],
   refs=["Sterman, J. D. (2000). Business Dynamics: Systems Thinking and Modeling for a Complex World. McGraw-Hill.", "Kermack, W. O. & McKendrick, A. G. (1927). A contribution to the mathematical theory of epidemics. Proceedings of the Royal Society A, 115(772), 700-721."]),
  en=dict(title="System Dynamics", sub="Stocks, flows and feedback loops",
   lead="An epidemic, a wolf population or a factory inventory can be described in one language: stocks accumulate, flows fill or drain them, and loops give rise to behaviour. System dynamics builds that structure and steps it through time to observe the behaviour.",
   steps=[("Causality", "Who influences whom? Draw arrows, add polarity (+/−) and read the loops (reinforcing, balancing)."), ("Stock and flow", "Draw the pools (susceptible, infected, recovered) and the taps (infection, recovery)."), ("Equations", "Each flow has the form “rate × stock”; the basic reproduction number is R₀ = contacts × transmission probability × illness duration."), ("Simulate", "Move in small daily steps; predict first, then read the curve."), ("Scenarios", "“What if?”: how do the peak and its timing change with contacts or vaccination?"), ("Policy analysis", "Which intervention pulls the peak below care capacity?")],
   take=["If R₀ < 1 the outbreak dies out; interventions aim to push R₀ down.", "Behaviour arises more from the structure of loops than from parameters.", "Write down the model’s hidden assumptions (everyone identical, fixed duration, no randomness)."],
   gl=[("Stock", "A quantity that can accumulate over time."), ("Flow", "A rate that fills or drains a stock."), ("R₀", "The mean number of people one case infects in a fully susceptible population.")],
   refs=["Sterman, J. D. (2000). Business Dynamics: Systems Thinking and Modeling for a Complex World. McGraw-Hill.", "Kermack, W. O. & McKendrick, A. G. (1927). A contribution to the mathematical theory of epidemics. Proceedings of the Royal Society A, 115(772), 700-721."])),
 dict(slug="abm", week="10", nb="abm.ipynb", demos=["abm"],
  tr=dict(title="Ajan Tabanlı Modelleme", sub="Bireysel kurallardan toplu davranışa",
   lead="Sistem dinamiği herkesi tek bir stokta toplar. Ajan tabanlı modelde her birey ayrı bir ajandır: kendi durumu ve kuralı vardır. Toplu sonuç, ajanların etkileşiminden ortaya çıkar; bu da çoğu zaman şaşırtıcıdır.",
   steps=[("Ajanlar", "Şehirdeki her insan, kendi durumu (duyarlı, hasta, iyileşen) ve özellikleriyle bir ajandır."), ("Kurallar", "Her gün her hasta aynı üç adımı uygular: temas kur, bulaştır, iyileş."), ("Bir gün", "Tek bir günü elle izleyin: örneğin 10 hasta × 5 temas = 50 zar atımı."), ("Doğrulama", "Ortalamada ABM, aynı varsayımlarla kurulan SD modeline uymalıdır."), ("Gerçekçilik", "İlk hasta sayısı, hastalık süresi, yaş grupları ve öğrenen ajanlar ABM’yi SD’nin yakalayamadığı yönlerde zenginleştirir."), ("Schelling’in mahallesi", "Her ajan yalnızca “komşularımın en az şu kadarı benim gibi olsun” der; mütevazı tercihlerle bile mahalle ayrışır: ortaya çıkış.")],
   take=["ABM’de bireysel çeşitlilik ve rastgelelik açıkça modellenir; SD’de ortalamaya sığdırılır.", "Toplu sonuç bireylerin niyetinden farklı olabilir (ortaya çıkış).", "ABM tek koşuyla değil birçok tekrarla yorumlanır."],
   gl=[("Ajan", "Kendi durumu ve karar kuralı olan bağımsız birim."), ("Ortaya çıkış", "Bireysel kurallardan kimsenin istemediği toplu örüntünün doğması."), ("Eşik", "Bir ajanın memnun kalması için gereken en düşük benzer komşu oranı.")],
   refs=["Schelling, T. C. (1971). Dynamic models of segregation. Journal of Mathematical Sociology, 1(2), 143-186.", "Wilensky, U. & Rand, W. (2015). An Introduction to Agent-Based Modeling. MIT Press."]),
  en=dict(title="Agent-Based Modelling", sub="From individual rules to collective behaviour",
   lead="System dynamics pools everyone into a single stock. In an agent-based model every individual is a separate agent with its own state and rule. The collective outcome emerges from their interaction, which is often surprising.",
   steps=[("Agents", "Every person in the city is an agent with its own state (susceptible, infected, recovered) and attributes."), ("Rules", "Each day every infected agent follows the same three steps: make contacts, transmit, recover."), ("One day", "Follow a single day by hand: for example 10 infected × 5 contacts = 50 dice rolls."), ("Validate", "On average the ABM should match an SD model built on the same assumptions."), ("Realism", "Initial cases, illness duration, age groups and learning agents enrich the ABM in ways SD cannot capture."), ("Schelling’s neighbourhood", "Each agent only says “at least this share of my neighbours should be like me”; even modest preferences segregate the neighbourhood: emergence.")],
   take=["ABM models individual diversity and randomness explicitly; SD folds them into averages.", "The collective result can differ from anyone’s intention (emergence).", "An ABM is interpreted over many replications, not a single run."],
   gl=[("Agent", "An autonomous unit with its own state and decision rule."), ("Emergence", "A collective pattern nobody intended arising from individual rules."), ("Threshold", "The minimum share of similar neighbours an agent needs to be content.")],
   refs=["Schelling, T. C. (1971). Dynamic models of segregation. Journal of Mathematical Sociology, 1(2), 143-186.", "Wilensky, U. & Rand, W. (2015). An Introduction to Agent-Based Modeling. MIT Press."])),
 dict(slug="knn", week="11", nb="knn.ipynb", demos=["knn"],
  tr=dict(title="K-En Yakın Komşu (KNN)", sub="Benzer olana bak, komşuya sor",
   lead="Bir izleyicinin dizi mi film mi seveceğini bilmek istiyoruz; elimizde türü bilinen üyeler var. KNN yeni kaydı, kendisine en yakın k kaydın etiketlerine bakarak sınıflandırır.",
   steps=[("Veri", "Türü bilinen kayıtlar ve her birinin özellikleri (örneğin haftalık izleme saati, yaş)."), ("Mesafe", "Öklid ya da Manhattan; özelliklerin birimleri farklıysa ölçekleyin, yoksa büyük sayılı özellik mesafeyi yutar."), ("Komşular ve oylama", "En yakın k kaydın çoğunluğu karardır; k = 1, 3, 5 farklı sonuç verebilir."), ("Doğrulama", "Her kaydı sırayla dışarıda bırakıp kalanlarla tahmin edin (birini dışarıda bırak)."), ("Karmaşıklık matrisi", "Doğru/yanlış alarm ve kaçırılanlar dört kutuda toplanır; doğruluk dengesiz sınıflarda yanıltır."), ("Karar", "k’yı doğrulamayla seçin, maliyet eşitsizse eşiği maliyete göre ayarlayın.")],
   take=["KNN’de “eğitim” yoktur: model veridir; tahmin anında hesap yapılır.", "Ölçekleme KNN’de zorunludur.", "Dengesiz sınıflarda yalnızca doğruluğa değil duyarlılık ve kesinliğe bakın."],
   gl=[("k", "Oylamaya katılan komşu sayısı."), ("Duyarlılık (recall)", "Gerçek pozitiflerin ne kadarının yakalandığı."), ("Kesinlik (precision)", "Pozitif denilenlerin ne kadarının gerçekten pozitif olduğu.")],
   refs=["Cover, T. M. & Hart, P. E. (1967). Nearest neighbor pattern classification. IEEE Transactions on Information Theory, 13(1), 21-27.", "James, G., Witten, D., Hastie, T. & Tibshirani, R. (2021). An Introduction to Statistical Learning (2. bs.). Springer."]),
  en=dict(title="K-Nearest Neighbours (KNN)", sub="Look at the similar ones, ask the neighbours",
   lead="We want to know whether a viewer will prefer series or films; we have members whose type is known. KNN classifies a new record by the labels of the k records nearest to it.",
   steps=[("Data", "Records with known type and their features (for example weekly viewing hours, age)."), ("Distance", "Euclidean or Manhattan; scale the features if their units differ, otherwise a large-valued feature swallows the distance."), ("Neighbours and voting", "The majority among the k nearest records is the decision; k = 1, 3, 5 can give different answers."), ("Validate", "Leave each record out in turn and predict it from the rest (leave-one-out)."), ("Confusion matrix", "True and false alarms and misses are collected in four boxes; accuracy misleads with imbalanced classes."), ("Decide", "Choose k by validation; if costs are unequal set the threshold by cost.")],
   take=["KNN has no “training”: the model is the data and the computation happens at prediction time.", "Scaling is mandatory for KNN.", "With imbalanced classes look at recall and precision, not just accuracy."],
   gl=[("k", "The number of neighbours that vote."), ("Recall", "The share of true positives that were caught."), ("Precision", "The share of predicted positives that are truly positive.")],
   refs=["Cover, T. M. & Hart, P. E. (1967). Nearest neighbor pattern classification. IEEE Transactions on Information Theory, 13(1), 21-27.", "James, G., Witten, D., Hastie, T. & Tibshirani, R. (2021). An Introduction to Statistical Learning (2nd ed.). Springer."])),
 dict(slug="nb", week="12", nb="nb-kmeans.ipynb", demos=["nb"],
  tr=dict(title="Naïve Bayes", sub="Kanıtları ayrı ayrı çarpmak",
   lead="Bir abonenin aboneliği bırakıp bırakmayacağını tahmin etmek istiyoruz. Bayes teoremi soruyu tersine çevirir: abone ayrılacaksa bu özellikleri taşıma olasılığı nedir? Naïve Bayes, özellikleri sınıf içinde bağımsız sayarak olabilirlikleri çarpar.",
   steps=[("Bayes teoremi", "P(Ayrılır | özellikler) ∝ P(Ayrılır) × P(özellikler | Ayrılır). Soldaki koşullu olasılık sonsal olasılıktır; yalnızca P(Ayrılır) öncüldür."), ("Naïve varsayım", "Özellikler sınıf içinde bağımsız kabul edilir; olabilirlikler tek tek çarpılır."), ("Sayım", "Öncüller ve olabilirlik tabloları, geçmiş kayıtlardan sayarak çıkarılır."), ("Hesap", "Her sınıf için skor = öncül × olabilirlikler; iki skor toplamı 1 olacak şekilde normalize edilir."), ("Laplace düzeltmesi", "Bir kategori sınıfta hiç görülmediyse çarpım sıfırlanır; her sayıya 1 ekleyerek bunu önleriz."), ("Doğrulama ve karar", "Ayrı bir test setiyle sınayın; taban çizgisiyle (hep “kalır” demek) kıyaslayın; teklif maliyetine göre eşik seçin.")],
   take=["Sonuç koşullu bir olasılıktır: P(Ayrılır | özellikler). Öncül ile karıştırmayın.", "Öncül, tahmini bütünüyle değiştirebilir: nadir sınıfta güçlü kanıt bile yetmeyebilir.", "Özellikler güçlü bağımlıysa naïve varsayım bozulur ve olasılıklar aşırı güvenli çıkar."],
   gl=[("Öncül", "Kanıt görmeden önceki olasılık, ör. P(Ayrılır)."), ("Olabilirlik", "Sınıf verildiğinde kanıtın olasılığı, ör. P(Şikâyet var | Ayrılır)."), ("Sonsal", "Kanıt görüldükten sonraki olasılık, ör. P(Ayrılır | özellikler).")],
   refs=["James, G., Witten, D., Hastie, T. & Tibshirani, R. (2021). An Introduction to Statistical Learning (2. bs.). Springer. (Sınıflandırma bölümü.)"]),
  en=dict(title="Naïve Bayes", sub="Multiplying the evidence piece by piece",
   lead="We want to predict whether a subscriber will cancel. Bayes’ theorem turns the question around: if a subscriber is going to cancel, how likely are these features? Naïve Bayes treats features as independent within a class and multiplies their likelihoods.",
   steps=[("Bayes’ theorem", "P(Churns | features) ∝ P(Churns) × P(features | Churns). The left side is a conditional (posterior) probability; only P(Churns) alone is the prior."), ("Naïve assumption", "Features are taken as independent within a class; likelihoods are multiplied one by one."), ("Counting", "Priors and likelihood tables are obtained by counting past records."), ("Compute", "For each class score = prior × likelihoods; normalise the two scores to sum to 1."), ("Laplace smoothing", "If a category never appeared in a class the product collapses to zero; adding 1 to each count prevents that."), ("Validate and decide", "Test on a separate set; compare with a baseline (always predict “stays”); choose the threshold by the cost of an offer.")],
   take=["The result is a conditional probability, P(Churns | features). Do not confuse it with the prior.", "The prior can change the prediction entirely: for a rare class even strong evidence may not suffice.", "If features are strongly dependent the naïve assumption breaks and probabilities come out overconfident."],
   gl=[("Prior", "Probability before seeing evidence, e.g. P(Churns)."), ("Likelihood", "Probability of the evidence given the class, e.g. P(Complaint | Churns)."), ("Posterior", "Probability after seeing the evidence, e.g. P(Churns | features).")],
   refs=["James, G., Witten, D., Hastie, T. & Tibshirani, R. (2021). An Introduction to Statistical Learning (2nd ed.). Springer. (Classification chapter.)"])),
 dict(slug="kmeans", week="13", nb="nb-kmeans.ipynb", demos=["kmeans"],
  tr=dict(title="K-Means Kümeleme", sub="Etiket yokken benzerleri gruplamak",
   lead="Kargo dağıtım noktalarını ya da müşterileri, hazır etiket olmadan benzerliklerine göre gruplamak istiyoruz. K-Means merkezleri atayıp güncelleyerek noktaları k kümeye böler.",
   steps=[("Veri ve ölçüt", "Noktalar arası uzaklık ve kümeler içi kareler toplamı (SSE) ölçüt olarak seçilir."), ("Başlangıç", "k merkez seçilir (ör. rastgele k nokta)."), ("Ata", "Her nokta en yakın merkeze atanır."), ("Güncelle", "Her merkez, kendi noktalarının ortalamasına taşınır."), ("Tekrarla", "Atama değişmeyince dur. Farklı başlangıçlar farklı çözüme varabilir; birkaç başlangıç deneyip en küçük SSE’yi alın."), ("Kaç küme?", "Dirsek grafiği: SSE’nin düşüşünün yavaşladığı K. Özellikleri ölçekleyin (gün mü, adet mi?), sonra kümeleri adlandırıp politikaya bağlayın.")],
   take=["K-Means yerel en iyiye takılabilir; çoklu başlangıç kullanın.", "Ölçekleme sonucu değiştirir: büyük birimli özellik mesafeyi belirler.", "Kümeler matematiksel olarak vardır; anlamlı olup olmadığı alan bilgisiyle sınanır."],
   gl=[("Merkez (centroid)", "Bir kümedeki noktaların ortalaması."), ("SSE", "Her noktanın kendi merkezine uzaklık karelerinin toplamı."), ("Dirsek yöntemi", "K’ya karşı SSE grafiğinde eğimin belirgin biçimde azaldığı noktayı seçmek.")],
   refs=["MacQueen, J. (1967). Some methods for classification and analysis of multivariate observations. Proceedings of the Fifth Berkeley Symposium on Mathematical Statistics and Probability, 1, 281-297.", "Rousseeuw, P. J. (1987). Silhouettes: a graphical aid to the interpretation and validation of cluster analysis. Journal of Computational and Applied Mathematics, 20, 53-65."]),
  en=dict(title="K-Means Clustering", sub="Grouping similar items when there are no labels",
   lead="We want to group delivery points or customers by similarity with no ready-made labels. K-Means assigns and updates centres to split the points into k clusters.",
   steps=[("Data and criterion", "Distance between points and the within-cluster sum of squares (SSE) serve as the criterion."), ("Start", "Choose k centres (e.g. k random points)."), ("Assign", "Every point goes to its nearest centre."), ("Update", "Each centre moves to the mean of its points."), ("Repeat", "Stop when assignments stop changing. Different starts can reach different solutions; try several and keep the smallest SSE."), ("How many clusters?", "Elbow chart: the K where the SSE drop slows down. Scale the features (days or counts?), then name the clusters and tie them to a policy.")],
   take=["K-Means can get stuck in a local optimum; use several starts.", "Scaling changes the result: a large-unit feature dominates the distance.", "Clusters always exist mathematically; whether they are meaningful is tested with domain knowledge."],
   gl=[("Centroid", "The mean of the points in a cluster."), ("SSE", "The sum of squared distances of each point to its own centre."), ("Elbow method", "Choosing the point on the SSE-versus-K chart where the slope flattens markedly.")],
   refs=["MacQueen, J. (1967). Some methods for classification and analysis of multivariate observations. Proceedings of the Fifth Berkeley Symposium on Mathematical Statistics and Probability, 1, 281-297.", "Rousseeuw, P. J. (1987). Silhouettes: a graphical aid to the interpretation and validation of cluster analysis. Journal of Computational and Applied Mathematics, 20, 53-65."])),
]


ABOUT = {
 "tr": dict(h1="Hakkında", body="""
<p class="lead">Bu sitede, <b>Abdulkadir Gürbüz</b> tarafından Bolu Abant İzzet Baysal Üniversitesi Endüstri Mühendisliği Bölümü’ndeki dersler için hazırlanan açık ders materyalleri yer alır; herkesin serbestçe kullanabilmesi için yayımlanmıştır.</p>
<h2>Amaç</h2><p>Mühendislik problemlerini tanımlamaktan sonucu yorumlamaya kadar bütün süreci, yöneylem araştırması ve veri biliminin temel yöntemleriyle ve Python ile uygulamalı olarak öğretmek.</p>
<h2>Dersler</h2>{courses}
<h2>Yaklaşım</h2><ul><li><b>Önce elle, sonra kodla:</b> her yöntem küçük bir örnekte elle çözülür, sonra kodla yinelenir.</li><li><b>Neden çalıştığını görmek:</b> yöntemler “Python hesaplıyor” denmeden, adım adım ve görsel olarak açıklanır.</li><li><b>Doğrulama:</b> sonuçlar ikinci bir yolla sınanır (kaba kuvvet denemesi, formül ile benzetimin karşılaştırılması, ayrı test seti).</li><li><b>Varsayımlar açık:</b> her modelin gizli varsayımları yazılır.</li></ul>
<h2>Notlar</h2><ul><li>Demolarda kullanılan veriler eğitim amaçlı <b>yapay</b> verilerdir; gerçek bir kurumun verisi değildir.</li><li>Kaynakça, her konudaki iddiayı doğrudan destekleyen hakemli makale ve ders kitaplarıyla sınırlı tutulmuştur.</li><li>İçerik <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.tr" target="_blank" rel="noopener">CC BY-NC-SA 4.0</a> koşullarıyla kaynak gösterilerek kullanılabilir.</li></ul>
<h2>Nasıl atıf yapılır?</h2><p>Kullandığınız dersin adı ve sayfa adresiyle birlikte atıf yapın:</p>{cites}
{issues}"""),
 "en": dict(h1="About", body="""
<p class="lead">This site holds the open course materials prepared by <b>Abdulkadir Gürbüz</b> for courses in the Department of Industrial Engineering at Bolu Abant İzzet Baysal University, published for anyone to use freely.</p>
<h2>Aim</h2><p>To teach, hands-on, the whole path from defining an engineering problem to interpreting the result, using core methods of operations research and data science with Python.</p>
<h2>Courses</h2>{courses}
<h2>Approach</h2><ul><li><b>By hand first, then in code:</b> each method is solved by hand on a small example and then repeated in code.</li><li><b>See why it works:</b> methods are explained step by step and visually, never as “Python computes it”.</li><li><b>Verification:</b> results are checked a second way (brute-force trial, comparing formula with simulation, a separate test set).</li><li><b>Assumptions in the open:</b> the hidden assumptions of each model are written down.</li></ul>
<h2>Notes</h2><ul><li>The data used in the demos are <b>synthetic</b> and educational; they are not the data of any real organisation.</li><li>References are limited to peer-reviewed papers and textbooks that directly support the claim made in each topic.</li><li>The content may be reused under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en" target="_blank" rel="noopener">CC BY-NC-SA 4.0</a> with attribution.</li></ul>
<h2>How to cite</h2><p>Please cite the course you used, with its page address:</p>{cites}
{issues}"""),
}

DEMO_TITLES = {"lp": ("Etkileşimli: kâr katsayıları ve kaynaklar", "Interactive: profits and resources"),
 "forecast": ("Etkileşimli: tahmin yöntemlerini yarıştırın", "Interactive: race the forecasting methods"),
 "sched": ("Etkileşimli: SPT, EDD ve geliş sırası", "Interactive: SPT, EDD and listed order"),
 "tsp": ("Etkileşimli: en yakın komşu ve 2-opt", "Interactive: nearest neighbour and 2-opt"),
 "mc": ("Etkileşimli: proje süresi benzetimi", "Interactive: project duration simulation"),
 "pi": ("Etkileşimli: π’yi rastgele noktalarla bulmak", "Interactive: estimating π with random points"),
 "queue": ("Etkileşimli: kasa sayısı ve bekleme", "Interactive: number of tills and waiting"),
 "markov": ("Etkileşimli: Markov zinciri ve denge dağılımı", "Interactive: Markov chain and steady state"),
 "sir": ("Etkileşimli: salgın modeli (SIR)", "Interactive: epidemic model (SIR)"),
 "abm": ("Etkileşimli: Schelling’in mahallesi", "Interactive: Schelling’s neighbourhood"),
 "knn": ("Etkileşimli: KNN ile sınıflandırma", "Interactive: classifying with KNN"),
 "nb": ("Etkileşimli: Naïve Bayes hesaplayıcı", "Interactive: Naïve Bayes calculator"),
 "kmeans": ("Etkileşimli: K-Means adım adım", "Interactive: K-Means step by step")}

MAP = {
 "tr": [("Kaynak kısıtlı, karar vermem lazım", "Doğrusal programlama", "lp"), ("Geçmiş veriden geleceği kestirmek istiyorum", "Tahminleme", "forecasting"), ("İşlerin sırası sonucu değiştiriyor", "Çizelgeleme", "scheduling"), ("Çok durak var, en kısa tur lazım", "Gezgin satıcı ve sezgiseller", "tsp"), ("Süreler belirsiz, sonucun dağılımı lazım", "Monte Carlo benzetimi", "simulation"), ("Bekleme ve kasa/makine sayısı", "Kuyruk teorisi, Markov zincirleri", "queues"), ("Geri besleme döngüleri, stoklar", "Sistem dinamiği", "sd"), ("Bireylerin etkileşimi toplu sonucu belirliyor", "Ajan tabanlı modelleme", "abm"), ("Etiketli veri var, sınıf tahmin edeceğim", "KNN ve Naïve Bayes", "knn"), ("Etiket yok, grupları keşfetmek istiyorum", "K-Means kümeleme", "kmeans")],
 "en": [("Resources are limited and I must decide", "Linear programming", "lp"), ("I want to predict the future from past data", "Forecasting", "forecasting"), ("The order of jobs changes the result", "Scheduling", "scheduling"), ("Many stops, I need the shortest tour", "Travelling salesman and heuristics", "tsp"), ("Durations are uncertain, I need the distribution of the result", "Monte Carlo simulation", "simulation"), ("Waiting and the number of tills/machines", "Queueing theory, Markov chains", "queues"), ("Feedback loops, stocks", "System dynamics", "sd"), ("Interaction among individuals shapes the outcome", "Agent-based modelling", "abm"), ("I have labelled data and will predict a class", "KNN and Naïve Bayes", "knn"), ("No labels, I want to discover groups", "K-Means clustering", "kmeans")]}

HOME = {
 "tr": dict(h1="Endüstriyel Sistemlerde Programlama", p1="Problemi tanımlamaktan sonucu yorumlamaya, mühendislik problemlerini Python ve basit modellerle çözmeyi adım adım öğrenin.",
   p2="Doğrusal programlamadan ajan tabanlı modellemeye, kuyruk teorisinden K-Means’e kadar on iki konu; çoğunda tarayıcıda çalışan etkileşimli bir deney ve indirilebilir Python defteri.",
   who="Kimler için?", whop="Endüstri mühendisliği, işletme ve ilgili bölümlerin öğrencileri ve yöneylem araştırması ile veri biliminin temel yöntemlerini uygulamalı öğrenmek isteyen herkes için hazırlanmıştır. Ön koşul, temel olasılık ve Python bilgisidir; her konu küçük bir örnekle başlar."),
 "en": dict(h1="Programming for Industrial Systems", p1="Learn, step by step, to solve engineering problems with Python and simple models, from defining the problem to interpreting the result.",
   p2="Twelve topics from linear programming to agent-based modelling, from queueing theory to K-Means; most with an interactive experiment that runs in your browser and a downloadable Python notebook.",
   who="Who is it for?", whop="It is written for students of industrial engineering, business and related fields, and for anyone who wants to learn the core methods of operations research and data science hands-on. The prerequisites are basic probability and Python; each topic starts from a small example.")}

def esc(s): return html.escape(s, quote=False)
def attr(s): return html.escape(s, quote=True)
SITE_ROOT = (SITE_URL.rstrip("/") + "/") if SITE_URL else ""

# ---------------- dersler ----------------
# Her ders: slug (adres klasoru: tr/<slug>/ ve en/<slug>/), topics, map (yontem haritasi), home (ders sayfasi metni; h1 = ders adi),
# scope (Hakkinda sayfasindaki kapsam metni), legacy (eski adreslerden yonlendirme sayfasi uret). Yeni ders eklemek icin README'ye bakin.
COURSES = [
 dict(slug="esp", topics=TOPICS, map=MAP, home=HOME, legacy=True,
  scope={"tr": "On iki konu: bilimsel proje süreci, doğrusal programlama, tahminleme, çizelgeleme, gezgin satıcı ve sezgiseller, Monte Carlo benzetimi, kuyruk teorisi ve Markov zincirleri, sistem dinamiği, ajan tabanlı modelleme, K-en yakın komşu, Naïve Bayes ve K-Means kümeleme. Her konuda kısa anlatım, adım adım yaklaşım, mini sözlük ve kaynaklar vardır; ilk konu dışındaki on bir konuda ayrıca tarayıcıda çalışan etkileşimli bir deney ve indirilebilir bir Python defteri bulunur.",
         "en": "Twelve topics: the scientific project process, linear programming, forecasting, scheduling, the travelling salesman problem and heuristics, Monte Carlo simulation, queueing theory and Markov chains, system dynamics, agent-based modelling, K-nearest neighbours, Naïve Bayes and K-Means clustering. Every topic has a short explanation, a step-by-step approach, a mini glossary and references; the eleven topics after the first also have an interactive experiment that runs in the browser and a downloadable Python notebook."}),
]

SITEHOME = {
 "tr": dict(h1="Açık Ders Materyalleri",
   p1="Endüstri mühendisliği derslerine yönelik, herkesin serbestçe kullanabileceği materyaller: konu anlatımları, tarayıcıda çalışan etkileşimli deneyler ve indirilebilir Python defterleri.",
   p2="Her ders kendi sayfasında konu konu ilerler; yöntemler önce küçük bir örnekle, adım adım ve görsel olarak anlatılır."),
 "en": dict(h1="Open Course Materials",
   p1="Freely usable materials for industrial engineering courses: topic explanations, interactive experiments that run in the browser and downloadable Python notebooks.",
   p2="Each course has its own page and moves topic by topic; methods are explained on a small example first, step by step and visually."),
}
MOVED = {"tr": "Bu sayfa taşındı, yeni adresine gidin", "en": "This page has moved, go to its new address"}

def ctitle(c, lang): return c["home"][lang]["h1"]

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)

def head(lang, title, depth, desc, suffix):
    other = UI[lang]["lang_code"]
    t = esc(title) if title == suffix else esc(title) + " | " + esc(suffix)
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title><meta name="description" content="{attr(desc)}">
<link rel="alternate" hreflang="{other}" href="{{ALT}}"><link rel="stylesheet" href="{depth}assets/style.css"></head><body>"""

def header(lang, depth, active, alt, course=None):
    u = UI[lang]
    up = "" if course is None else "../"          # site duzeyindeki sayfalara goreli yol
    cls = lambda k: ' class="active"' if active == k else ""
    nav = f'<a href="{up}index.html"{cls("courses")}>{u["courses"]}</a><a href="{up}about.html"{cls("about")}>{u["about"]}</a><a class="lang" href="{alt}">{u["lang_name"]}</a>'
    bar = ""
    if course is not None:                          # ders cubugu: ders adi + dersin kendi gezinmesi
        bar = (f'<div class="coursebar"><div class="in"><a class="ctitle" href="index.html">{esc(ctitle(course, lang))}</a>'
               f'<nav><a href="index.html#konular">{u["topics"]}</a><a href="map.html"{cls("map")}>{u["map"]}</a></nav></div></div>')
    return f'<header class="top"><div class="in"><a class="brand" href="{up}index.html">{SITE[lang]}<small>{u["field"]}</small></a><nav class="main">{nav}</nav></div></header>{bar}<main>'

def footer(lang, depth):
    u = UI[lang]
    return f"""</main><footer><div class="in"><div><b>{AUTHOR}</b><br>{u['footer1']}</div><div>{u['footer2']}</div></div></footer><script src="{depth}assets/app.js"></script></body></html>"""

def page(lang, title, desc, active, body, alt_name, course=None):
    depth = "../" if course is None else "../../"
    alt = f"{depth}{UI[lang]['lang_code']}/" + (f"{course['slug']}/" if course is not None else "") + alt_name
    suffix = ctitle(course, lang) if course is not None else SITE[lang]
    h = head(lang, title, depth, desc, suffix).replace("{ALT}", alt)
    return h + header(lang, depth, active, alt, course) + body + footer(lang, depth)

def stub(lang, target):
    """Eski adresten yeni adrese yonlendirme sayfasi (paylasilmis baglantilar kirilmasin)."""
    canon = f'<link rel="canonical" href="{SITE_ROOT}{lang}/{target}">' if SITE_ROOT else ""
    msg = MOVED[lang]
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{esc(msg)}</title><meta name="robots" content="noindex">{canon}'
            f'<meta http-equiv="refresh" content="0; url={target}"></head><body><p><a href="{target}">{esc(msg)}</a></p>'
            f'<script>location.replace("{target}"+location.hash)</script></body></html>')

def site_pages(lang, out):
    u = UI[lang]; S = SITEHOME[lang]
    # site ana sayfasi: ders listesi
    items = ""
    for c in COURSES:
        H = c["home"][lang]; T = c["topics"]
        counts = (("n_topics", len(T)), ("n_demos", sum(len(t["demos"]) for t in T)), ("n_nb", len({t["nb"] for t in T if t["nb"]})))
        chips = "".join('<span class="chip">' + u[k].format(n=n) + "</span>" for k, n in counts)
        items += (f'<a class="course" href="{c["slug"]}/index.html"><div><h3>{esc(H["h1"])}</h3><p>{esc(H["p1"])}</p>'
                  f'<div class="chips">{chips}</div></div><span class="go">{u["go"]} →</span></a>')
    body = (f'<section class="hero"><h1>{S["h1"]}</h1><p>{S["p1"]}</p><p>{S["p2"]}</p>'
            f'<div class="cta"><a class="btn" href="#dersler">{u["browse"]}</a><a class="btn sec" href="about.html">{u["about"]}</a></div></section>\n'
            f'<h2 id="dersler">{u["courses"]}</h2><div class="courses">{items}</div>')
    write(f"{out}/index.html", page(lang, S["h1"], S["p1"], "courses", body, "index.html"))
    # hakkinda (site duzeyi)
    A = ABOUT[lang]
    kind = "açık ders materyali" if lang == "tr" else "open course material"
    inst = "Bolu Abant İzzet Baysal Üniversitesi, Endüstri Mühendisliği Bölümü" if lang == "tr" else "Bolu Abant İzzet Baysal University, Department of Industrial Engineering"
    courses = "".join(f'<p><a href="{c["slug"]}/index.html"><b>{esc(ctitle(c, lang))}</b></a>. {c["scope"][lang]}</p>' for c in COURSES)
    cites = '<ul class="refs">' + "".join(f'<li>Gürbüz, A. (2026). <i>{esc(ctitle(c, lang))}: {kind}.</i> {inst}.' + (f' {SITE_ROOT}{lang}/{c["slug"]}/' if SITE_ROOT else "") + "</li>" for c in COURSES) + "</ul>"
    issues = (f'<h2>{"Geri bildirim" if lang=="tr" else "Feedback"}</h2><p>' + (f'Bir hata görürseniz ya da öneriniz varsa <a href="https://github.com/{GH}/issues" target="_blank" rel="noopener">GitHub sayfasından</a> bildirebilirsiniz.' if lang == "tr" else f'If you spot an error or have a suggestion, please report it on the <a href="https://github.com/{GH}/issues" target="_blank" rel="noopener">GitHub page</a>.') + '</p>') if GH else ""
    body = f'<div class="crumbs"><a href="index.html">{u["home"]}</a></div><h1 style="color:var(--navy)">{A["h1"]}</h1>' + A["body"].replace("{courses}", courses).replace("{cites}", cites).replace("{issues}", issues)
    write(f"{out}/about.html", page(lang, A["h1"], A["h1"], "about", body, "about.html"))

def course_pages(lang, c, out):
    u = UI[lang]; H = c["home"][lang]; T = c["topics"]; cdir = f"{out}/{c['slug']}"; ct = H["h1"]
    # ders sayfasi (konu listesi)
    cards = "".join(f'<a class="card" href="{t["slug"]}.html"><span class="num">{u["week"]} {t["week"]}</span><h3>{esc(t[lang]["title"])}</h3><p>{esc(t[lang]["sub"])}</p>' + ('<span class="tag">' + ("Etkileşimli" if lang == "tr" else "Interactive") + '</span>' if t["demos"] else '') + '</a>' for t in T)
    body = f'''<section class="hero"><h1>{H['h1']}</h1><p>{H['p1']}</p><p>{H['p2']}</p><div class="cta"><a class="btn" href="#konular">{u['start']}</a><a class="btn sec" href="map.html">{u['map']}</a></div></section>
<h2>{H['who']}</h2><p class="lead">{H['whop']}</p><h2 id="konular">{u['topics']}</h2><div class="grid">{cards}</div>'''
    write(f"{cdir}/index.html", page(lang, ct, H['p1'], "course", body, "index.html", c))
    # yontem haritasi
    items = "".join(f'<div class="q"><b>{esc(q)}</b><a href="{s}.html">→ {esc(m)}</a></div>' for q, m, s in c["map"][lang])
    body = f'<div class="crumbs"><a href="index.html">{esc(ct)}</a></div><h1 style="color:var(--navy)">{u["maphead"]}</h1><p class="lead">{u["maplead"]}</p><div class="map">{items}</div>'
    write(f"{cdir}/map.html", page(lang, u["maphead"], u["maplead"], "map", body, "map.html", c))
    # konu sayfalari
    for i, t in enumerate(T):
        tc = t[lang]
        steps = "".join(f"<li><b>{esc(a)}.</b> {esc(b)}</li>" for a, b in tc["steps"])
        take = "".join(f"<li>{esc(x)}</li>" for x in tc["take"])
        gl = "".join(f"<dt>{esc(a)}</dt><dd>{esc(b)}</dd>" for a, b in tc["gl"])
        refs = "".join(f"<li>{esc(r)}</li>" for r in tc["refs"])
        demos = "".join(f'<div class="demo"><h3>{DEMO_TITLES[d][0 if lang=="tr" else 1]}</h3><div data-demo="{d}"></div></div>' for d in t["demos"])
        colab = (f' <a class="btn ghost" target="_blank" rel="noopener" href="https://colab.research.google.com/github/{GH}/blob/main/assets/notebooks/{t["nb"]}">{u["colab"]}</a>' if (GH and t["nb"]) else "")
        nbl = f'<p><a class="btn dark" href="../../assets/notebooks/{t["nb"]}" download>{u["dl"]}</a>{colab}<br><span class="hint">{u["dl_note"]}</span></p>' if t["nb"] else ""
        prev = T[i-1] if i else None; nxt = T[i+1] if i < len(T)-1 else None
        pn = '<div class="pn">' + (f'<a href="{prev["slug"]}.html">← {u["prev"]}: {esc(prev[lang]["title"])}</a>' if prev else '<span></span>') + (f'<a href="{nxt["slug"]}.html">{u["next"]}: {esc(nxt[lang]["title"])} →</a>' if nxt else '') + '</div>'
        body = f'''<div class="crumbs"><a href="index.html">{esc(ct)}</a> / {u['week']} {t['week']}</div>
<h1 style="color:var(--navy);margin:4px 0">{esc(tc['title'])}</h1><p class="hint" style="margin-top:0">{esc(tc['sub'])}</p><p class="lead">{esc(tc['lead'])}</p>
{('<h2>' + u['demo'] + '</h2>' + demos) if demos else ''}
<h2>{u['steps']}</h2><ol class="steps">{steps}</ol>
<div class="take"><b>{u['take']}</b><ul>{take}</ul></div>
<h2>{u['gl']}</h2><dl class="gl">{gl}</dl>{nbl}
<h2>{u['refs']}</h2><ul class="refs">{refs}</ul>{pn}'''
        write(f"{cdir}/{t['slug']}.html", page(lang, tc["title"], tc["lead"][:150], "", body, f"{t['slug']}.html", c))
    # eski adresler (ders klasorune tasinmadan once yayimlanmisti): yonlendirme sayfalari
    if c.get("legacy"):
        for name in [t["slug"] + ".html" for t in T] + ["map.html"]:
            write(f"{out}/{name}", stub(lang, f"{c['slug']}/{name}"))

def build():
    for lang in ("tr", "en"):
        out = os.path.join(ROOT, lang); shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
        site_pages(lang, out)
        for c in COURSES:
            course_pages(lang, c, out)
    # kok yonlendirme
    write(os.path.join(ROOT, "index.html"), '''<!doctype html><meta charset="utf-8"><title>Açık Ders Materyalleri | Open Course Materials</title>
<script>var l=(navigator.language||"tr").toLowerCase().indexOf("tr")===0?"tr":"en";location.replace(l+"/index.html");</script>
<p><a href="tr/index.html">Türkçe</a> | <a href="en/index.html">English</a></p>''')
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    write(os.path.join(ROOT, "404.html"), '<!doctype html><meta charset="utf-8"><title>404</title><style>body{font-family:sans-serif;max-width:560px;margin:80px auto;padding:0 20px;color:#1c2433}</style><h1>404</h1><p>Sayfa bulunamadı / Page not found.</p><p><a href="' + BASE + 'tr/index.html">Türkçe</a> | <a href="' + BASE + 'en/index.html">English</a></p>')
    print("ok:", len(COURSES), "ders,", sum(len(c["topics"]) for c in COURSES), "konu x 2 dil")
build()
