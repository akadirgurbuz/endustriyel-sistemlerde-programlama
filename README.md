# Endüstriyel Sistemlerde Programlama / Programming for Industrial Systems

Açık ders materyali (Türkçe ve İngilizce). Open course material (Turkish and English).

**Site / Website:** https://akadirgurbuz.github.io/endustriyel-sistemlerde-programlama/

Bolu Abant İzzet Baysal Üniversitesi, Mühendislik Fakültesi, Endüstri Mühendisliği Bölümü.
Hazırlayan / Author: Abdulkadir Gürbüz.

## İçerik / Contents

On iki konu: bilimsel proje süreci, doğrusal programlama, tahminleme, çizelgeleme, gezgin satıcı ve sezgiseller, Monte Carlo benzetimi, kuyruk teorisi ve Markov zincirleri, sistem dinamiği, ajan tabanlı modelleme, K-en yakın komşu, Naïve Bayes ve K-Means. Her konuda kısa anlatım, adım adım yaklaşım, tarayıcıda çalışan etkileşimli bir deney, mini sözlük, kaynaklar ve indirilebilir bir Python defteri (Colab'da açılabilir) vardır.

Twelve topics: the scientific project process, linear programming, forecasting, scheduling, the travelling salesman problem and heuristics, Monte Carlo simulation, queueing theory and Markov chains, system dynamics, agent-based modelling, K-nearest neighbours, Naïve Bayes and K-Means clustering. Each topic has a short explanation, a step-by-step approach, an interactive experiment that runs in the browser, a mini glossary, references and a downloadable Python notebook (can be opened in Colab).

Demolarda kullanılan veriler eğitim amaçlı yapay verilerdir. / The data used in the demos are synthetic and educational.

## Yapı / Structure

- `build.py`: `tr/` ve `en/` sayfalarını iki dilli `TOPICS` verisinden üretir. / Generates the `tr/` and `en/` pages from the bilingual `TOPICS` data.
- `assets/app.js`: etkileşimli demolar (saf JavaScript, kütüphanesiz). / Interactive demos (plain JavaScript, no libraries).
- `assets/notebooks/`: Python defterleri. / Python notebooks.

## Yerelde çalıştırma / Run locally

```bash
./run.sh
```

Sonra tarayıcıda http://localhost:8765 adresini açın. / Then open http://localhost:8765 in a browser.

## Lisans / License

İçerik, kaynak gösterilerek [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.tr) koşullarıyla kullanılabilir. / The content may be reused with attribution under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en).
