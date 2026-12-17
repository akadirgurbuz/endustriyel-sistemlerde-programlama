# Açık Ders Materyalleri / Open Course Materials

Endüstri mühendisliği dersleri için açık ders materyalleri (Türkçe ve İngilizce). Open course materials for industrial engineering courses (Turkish and English).

**Site / Website:** https://akadirgurbuz.github.io/endustriyel-sistemlerde-programlama/

Bolu Abant İzzet Baysal Üniversitesi, Mühendislik Fakültesi, Endüstri Mühendisliği Bölümü.
Hazırlayan / Author: Abdulkadir Gürbüz.

## Dersler / Courses

### Endüstriyel Sistemlerde Programlama / Programming for Industrial Systems

[Türkçe](https://akadirgurbuz.github.io/endustriyel-sistemlerde-programlama/tr/esp/) · [English](https://akadirgurbuz.github.io/endustriyel-sistemlerde-programlama/en/esp/)

On iki konu: bilimsel proje süreci, doğrusal programlama, tahminleme, çizelgeleme, gezgin satıcı ve sezgiseller, Monte Carlo benzetimi, kuyruk teorisi ve Markov zincirleri, sistem dinamiği, ajan tabanlı modelleme, K-en yakın komşu, Naïve Bayes ve K-Means. Her konuda kısa anlatım, adım adım yaklaşım, mini sözlük ve kaynaklar vardır; ilk konu dışındaki on bir konuda ayrıca tarayıcıda çalışan etkileşimli bir deney ve indirilebilir bir Python defteri (Colab'da açılabilir) bulunur.

Twelve topics: the scientific project process, linear programming, forecasting, scheduling, the travelling salesman problem and heuristics, Monte Carlo simulation, queueing theory and Markov chains, system dynamics, agent-based modelling, K-nearest neighbours, Naïve Bayes and K-Means clustering. Every topic has a short explanation, a step-by-step approach, a mini glossary and references; the eleven topics after the first also have an interactive experiment that runs in the browser and a downloadable Python notebook (can be opened in Colab).

Demolarda kullanılan veriler eğitim amaçlı yapay verilerdir. / The data used in the demos are synthetic and educational.

## Yapı / Structure

- `build.py`: sayfaları üretir. Site ana sayfası dersleri listeler; her ders `tr/<ders>/` ve `en/<ders>/` altındadır (ör. `tr/esp/`). Dersler `COURSES` listesinde tanımlıdır. / Generates the pages. The site home lists the courses; each course lives under `tr/<course>/` and `en/<course>/` (e.g. `tr/esp/`). Courses are defined in the `COURSES` list.
- `assets/app.js`: etkileşimli demolar (saf JavaScript, kütüphanesiz). / Interactive demos (plain JavaScript, no libraries).
- `assets/notebooks/`: Python defterleri. / Python notebooks.
- `tr/<konu>.html` gibi eski adresler, yeni adreslere yönlendiren sayfalardır. / Old addresses such as `tr/<topic>.html` are redirect pages to the new addresses.

## Yeni ders ekleme / Adding a course

1. `build.py` içinde dersin konularını (`TOPICS` ile aynı biçimde), yöntem haritasını (`MAP`) ve ders sayfası metnini (`HOME`) tanımlayın. / In `build.py`, define the course's topics (same shape as `TOPICS`), its method map (`MAP`) and its course page text (`HOME`).
2. `COURSES` listesine yeni bir kayıt ekleyin: `slug` (adres klasörü), `topics`, `map`, `home`, `scope` (Hakkında sayfasındaki kapsam metni). / Add an entry to `COURSES`: `slug` (address folder), `topics`, `map`, `home`, `scope` (the scope text on the About page).
3. Python defterlerini `assets/notebooks/` altına, yeni demolar varsa `assets/app.js` içine ekleyin. / Put the Python notebooks in `assets/notebooks/` and any new demos in `assets/app.js`.
4. `./run.sh` ile yerelde bakın, sonra `git push` ile yayımlayın. / Check it locally with `./run.sh`, then publish with `git push`.

## Yerelde çalıştırma / Run locally

```bash
./run.sh
```

Sonra tarayıcıda http://localhost:8765 adresini açın. / Then open http://localhost:8765 in a browser.

## Lisans / License

İçerik, kaynak gösterilerek [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.tr) koşullarıyla kullanılabilir. / The content may be reused with attribution under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en).
