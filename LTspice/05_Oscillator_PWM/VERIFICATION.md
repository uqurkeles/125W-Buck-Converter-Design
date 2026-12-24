# SIM-005 davranışsal doğrulama

LTspice 26.2.1. Düzenlenebilir iki ASC şematiği yerleşim kontrolünde sıfır uyarı verdi. A'nın 6, B'nin 20 transient koşulu tamamlandı. Netlist ve günlükler LTspice üretimidir.

| Devre | Şematik | NET | LOG | RAW | Ölçümler | Dalga şekilleri |
|---|---|---|---|---|---|---|
| A | [ASC](SIM-005A_Oscillator.asc) | [NET](SIM-005A_Oscillator.net) | [LOG](SIM-005A_Oscillator.log) | [RAW](SIM-005A_Oscillator.raw) | [CSV](SIM-005A_Oscillator_measurements.csv) | [Ramp ve reset](SIM-005A_Oscillator_waveforms.svg) |
| B | [ASC](SIM-005B_Oscillator_PWM.asc) | [NET](SIM-005B_Oscillator_PWM.net) | [LOG](SIM-005B_Oscillator_PWM.log) | [RAW](SIM-005B_Oscillator_PWM.raw) | [CSV](SIM-005B_Oscillator_PWM_measurements.csv) | [Duty platosu](SIM-005B_Oscillator_PWM_waveforms.svg), [Vc / fault / enable](SIM-005B_Oscillator_PWM_qualification.svg) |

## A — Osilatör

| Ölçüm | README nominali | 5.0 V, 2 ns ölçümü |
|---|---:|---:|
| Vset | 3.995984 V | 3.995984 V |
| Şarj akımı | 520.216 µA | 520.215603 µA |
| Ramp alt ucu | 51.446 mV | 51.431276 mV |
| Ramp üst ucu | 2.526011 V | 2.526025 V |
| Eğim, 0.5–2.0 V | 0.520216 V/µs | 0.520216 V/µs |
| Frekans | 201.000 kHz | 200.992196 kHz |
| Periyot | 4.975123 µs | 4.975318 µs |
| Reset süresi | 218.316 ns | 218.359 ns |

4.9, 5.0 ve 5.1 V beslemelerde davranışsal akım aynı kaldı. Vset sırasıyla 3.895984, 3.995984 ve 4.095984 V oldu. Maksimum adım 2 ns'den 1 ns'ye düşürüldüğünde frekans 1.26 Hz, alt uç 8.35 µV ve üst uç 4.05 µV değişti. Frekans her koşulda 190–210 kHz aralığında.

## B — PWM

On üç sabit Vc noktası [nominal_reference.csv](nominal_reference.csv) ile karşılaştırıldı. En büyük mutlak darbe genişliği farkı yaklaşık 0.115 ns, en büyük mutlak duty farkı 0.00311 yüzde puan. 2.40 ve 2.50 V komutlarda ölçülen plato %87.0605, nominal %87.0636. Platonun ölçülen ON süresi 4.33160 µs ve minimum çevrim içi OFF süresi 0.64376 µs. Tüm örnekler %90 sınırı içinde. Platonun ramp-ready → START, ramp-ready → HI ve karşılaştırıcı → HI düşüş süreleri sırasıyla yaklaşık 90.108 ns, 90.241 ns ve 50.251 ns. Kenarlar 2.5 V'tan interpolasyonla ölçüldü.

Tam çevrimlerin her birinde bir START gözlendi. Uygun sabit komutlarda bir HI darbesi, uygun olmayanlarda sıfır darbe gözlendi. 0.249 ve 0.250 V'ta darbe yok, 0.251 V'ta duty %6.907. Eşitlik sonucu davranışsal karşılaştırıcı tanımına bağlı. RESET boyunca HI ve CLR düşük, uygun sabit çevrimlerde CLR START öncesinde yüksek. Başlangıçta ilk START öncesinde HI düşük.

| Kesinti | HI düşüşü | Sonraki HI |
|---|---:|---:|
| Vc rampanın altına düşüp geri döndü | 56.027399 µs | 59.893251 µs |
| FAULT_OK düşük olup geri döndü | 55.995028 µs | 59.893244 µs |
| ENABLE düşük olup geri döndü | 55.995028 µs | 59.893244 µs |
| Tüm koşu boyunca ENABLE düşük | HI ve Q darbesi yok | — |

İlk üç testte Q kesinti sırasında temizlendi. Girişler yaklaşık 56.4 µs'de geçerli duruma döndüğünde aynı çevrimde HI yeniden açılmadı.

RAW dosyaları mevcutken `python -B measure_sim005.py` CSV'leri ve SVG grafikleri tekrar üretir. Ölçüm penceresi A'da 50–100 µs. B'de sabit durum ölçümleri 65–100 µs içindeki tam çevrimleri, kesinti ölçümleri ilgili tek çevrimi kapsar. Üretici dosyalarının erişim durumu ve açık cihaz seviyesi testleri [model kaynakları notunda](MODEL_PROVENANCE.md).