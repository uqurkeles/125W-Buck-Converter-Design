# SIM-005 model kaynakları

## Çalıştırılan LTspice modeli

Her iki ASC, LTspice 26.2.1 ile gelen `srflop`, `dflop`, `buf` ve standart sembolleri kullanır. Harici model dosyası gerekmez. Sıfır voltluk Ctim başlangıç koşulu ve `uic` ile başlatılır. B'de dijital arming flip-flop'u ilk RESET yükselişini görmeden START üretilmesini önler. Başlangıçtan sonraki START kenarları, RESET'in düşmesiyle oluşan ramp-ready işaretinden türetilir.

| Blok | Kullanılan model |
|---|---|
| Referans ve akım kaynağı | 5 V, 2.5 V, `Vset = V5 − (10k/24.9k)·VREF` ve `I = (V5 − Vset)/1.93k`. Bu model servo bant genişliğini, PMOS uyum gerilimini ve kanal/parazit etkilerini kapsamaz. |
| Osilatör | 1 nF, 2.5 V üst eşik ve 24 kΩ / 1 kΩ bölücü ile 0.1 V alt eşik. Karşılaştırıcılar davranışsal, reset latch'inde her yönde tek 50 ns etkili gecikme var. |
| Deşarj | 47 Ω fiziksel seri direnç ve 1 Ω davranışsal anahtar. Akım kaynağı reset boyunca etkin. |
| PWM | 750 Ω / 10 kΩ duty bölücüsü ve 90 kΩ / 10 kΩ eligibility bölücüsü, ideal karşılaştırıcılar, 90 ns START yolu, 50 ns karşılaştırıcıdan kesmeye giden yol ve asenkron temizlemeli LTspice DFLOP. `CLR` düşük aktiftir. Flip-flop'un aktif-yüksek girişine terslenerek gider. RESET, fault ve enable temizleme yolunu doğrudan kontrol eder. |
| HI | Reset, fault ve enable kapıları ile 0–5 V ideal çıkış. Ölçüm duty'yi 2.5 V eşiğinden geçen kenarlardan çıkarır. |

## Üretici modeli durumu

- **OPA2325/OPA325**. TI, OPAx325 PSpice SBOMA82C ve TINA-TI SBOMA80B model paketlerini listeliyor. [TI OPA2325 tasarım kaynakları](https://www.ti.com/product/OPA2325#design-development)
- **TLV3202 / TLV3201**. TLV3202 sayfası tek kanallı TLV3201 TINA-TI dosyasına yönlendiriyor. TI, TLV3201 için ayrıca SBOMBT6 PSpice paketini listeliyor. TLV3202-Q1 modeli ayrı bir parça olarak listeleniyor. [TI TLV3202](https://www.ti.com/product/TLV3202#design-development), [TI TLV3201](https://www.ti.com/product/TLV3201#design-development)
- **SN74LVC2G02 / SN74LVC1G74**. TI, NOR kapısı için SCEM624 PSpice davranışsal makromodelini listeliyor. SN74LVC1G74 için LTspice'a alınabilir bir transient SPICE makromodeli doğrulanamadı. [TI SN74LVC2G02](https://www.ti.com/product/SN74LVC2G02#design-development), [TI SN74LVC1G74](https://www.ti.com/product/SN74LVC1G74#design-development)
- **BSS84 / 2N7002KQB**. Diodes Incorporated, BSS84 için bir SPICE dosyası listeliyor. Nexperia 2N7002KQB için doğrudan kullanılabilir aday SPICE dosyası doğrulanamadı. [Diodes Incorporated BSS84](https://www.diodes.com/part/view/BSS84), [Nexperia 2N7002KQB](https://www.nexperia.com/product/2N7002KQB)

Projede aday model dosyası bulunmadı. SBOMA82, SBOMBT6 ve SCEM624 arşivlerinin doğrudan indirmeleri bu oturumdaki ağ erişimiyle tamamlanamadı. Üretici dosyası eklenmedi ve cihaz seviyesinde simülasyon sonucu elde edilmedi. Kullanılabilir paketler için yukarıdaki üretici sayfalarının **Design & development → Simulation model** bölümü kullanılabilir.

Gerçek servo doğrulamasında BSS84'ün source ucu 1.93 kΩ üzerinden 5 V'a, drain ucu VRAMP'a ve body source'a bağlanır. PMOS gövde diyodu drain'den source'a yönelir. Servo uyum gerilimi, yerel kararlılık, gerçek latch başlangıcı, START için kesin RC/Schmitt devresi, DFF recovery/removal ve setup/hold, minimum temizleme darbe genişliği ile tolerans/sıcaklık burada ölçülmedi.