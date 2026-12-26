# Laboratoriya barqarorligi va zaxira nusxalari

[Bosh sahifa](../README_UZ.md) · [English](operations.md) · [Laboratoriyani qurish](lab.uz.md) · [3-sonli ish](../incident-reports/ssh.uz.md)

## TheHive’dagi xabarlarni qanday talqin qildim?

![TheHive’da 2 638 ta yangi va ikkita ishga o‘tkazilgan xabar](../screenshots/alert-queue.png)

Rasm olingan paytda TheHive’da Wazuh’dan kelgan 2 640 ta xabar bor edi. Shundan ikkitasi «Imported», 2 638 tasi «New» holatida edi. Bir hodisaga bir nechta xabar tegishli bo‘lishi mumkin. Ro‘yxatda sinov yozuvlari va kundalik boshqaruv amallari ham bor. Jami xabarlar sonidan hujumlar sonini aniqlab bo‘lmaydi.

Yana uch turdagi xabar TheHive’ga yetib kelishini alohida tekshirdim.

| Qoida | Qanday tekshirdim? | Natija nimani ko‘rsatdi? |
| --- | --- | --- |
| 5402 · sudo | Ruxsatli seansda `sudo id -u` buyrug‘ini bajardim. Natija `0` bo‘ldi. | TheHive’da `sudo-root` belgisi bilan past darajali xabar paydo bo‘ldi. Amal kutilgan yoki kutilmaganini bilish uchun uni kim va nima sababdan bajarganini tekshirish kerak. |
| 550 · fayl yaxlitligi | Avval qayd etilgan `grub.cfg` hodisasini qayta yubordim. | Faylning `inode` raqami o‘zgargan. Faqat o‘zgarishdan keyingi xeshga qarab fayl mazmuni ham o‘zgarganini isbotlab bo‘lmaydi. |
| 5902 · foydalanuvchi yaratish | BMI SIMULATION deb belgilangan sun’iy yozuvdan foydalandim. | Xabar `account-created` belgisi bilan yetib keldi. Sinovda yangi hisob ochilmadi. |

![TheHive’da kuzatilayotgan server uchun 5402-qoida bo‘yicha past darajali xabar](../screenshots/sudo-check.png)

Bu tekshiruvlarni [SSH manbasini bloklash sinovidan](../incident-reports/ssh.uz.md) alohida olib bordim. 5403-qoidani hali alohida sinash kerak.

## Kichik serverda SSH nega uzilib qoldi?

1 GB tezkor xotirali server ba’zan SSH orqali javob bermay qoldi. Linux yadrosi jurnalida tizim miqyosida xotira yetishmagani qayd etilgan. Men DNF paketlar haqidagi ma’lumotlarni yangilayotgan jarayonni vaqtincha to‘xtatdim. Rejali ishga tushirish taymerini faol qoldirdim. So‘ng foydalanish mumkin bo‘lgan xotira miqdorini solishtirdim.

| Sana | To‘xtatishdan avval | Darhol keyin | Keyingi o‘lchov |
| --- | ---: | ---: | ---: |
| 2026-yil 16-dekabr | 104 MiB | 322 MiB | 300 MiB |
| 2026-yil 17-dekabr | 122 MiB | 307 MiB | 223 MiB |

Kuzatuv davomida uchta SSH tekshiruvi muvaffaqiyatli o‘tdi. Dastlab xotira birinchi kuni 218 MiB, ikkinchi kuni 185 MiB ga ko‘paydi. Keyin yana kamaydi. Bu qisqa kuzatuvlar barcha uzilishlarning yagona sababini aniqlashga yetmaydi. Server hajmini o‘zgartirishdan oldin navbatdagi rejali yangilanish vaqtida xotira sarfini kuzatgan bo‘lardim.

## Xizmatlar ishga tushganini tekshirish

Bir safar qayta ishga tushirishda Elasticsearch dastlabki tekshiruvdan o‘tmadi. Docker Compose unga bog‘liq ilovalarni ishga tushirmadi.

![Elasticsearch hali tayyor bo‘lmagani sababli ilovalar ishga tushmagan holat](../screenshots/startup-delay.png)

Avval mavjud konteynerlarni tekshirdim. Keyin to‘xtagan xizmatlarni ishga tushirib, tekshiruvlar tugashini kutdim. Bu buyruqlarni tahlil serveridagi laboratoriyaning Docker Compose papkasida bajardim.

```sh
docker compose ps -a
docker compose start --wait --wait-timeout 600
docker compose ps -a
```

![Cassandra, Elasticsearch, Cortex va TheHive xizmatlari healthy holatida](../screenshots/containers-ready.png)

Keyingi tekshiruvda to‘rtta xizmat ham `healthy` holatiga o‘tdi. TheHive va Cortex brauzerda SSH tunneli orqali ochilishini alohida tekshirdim. Konteyner ishlayotgan bo‘lsa ham, brauzerdan unga boradigan tunnel uzilgan bo‘lishi mumkin.

## Zaxiralarni tekshirish

Har bir server uchun alohida shifrlangan arxiv saqladim. Tahlil serveri zaxirasiga Elasticsearch indekslarining barcha o‘nta bo‘lagi saqlangan nusxa, Cassandra ma’lumotlari, ilova sozlamalari va biriktirilgan fayllar kirdi. Ko‘chirilgan arxivlarning SHA-256 qiymatlarini asl nazorat summalari bilan solishtirdim va arxivlar tarkibini tekshirdim.

| Server | Arxivdagi yozuvlar soni |
| --- | ---: |
| Kuzatiladigan server | 119 |
| Wazuh serveri | 12 193 |
| Tahlil serveri | 852 |

![Tahlil serveridagi arxiv tekshiruvi, shaxsiy fayl yo‘llari yashirilgan](../screenshots/archive-check.png)

**Tiklash holati.** Fayllar tekshiruvdan o‘tdi. Alohida muhitda tizimni boshidan tiklash hali sinalmagan. Tiklashni tasdiqlash uchun xizmatlar ishga tushishini, avvalgi ish unga biriktirilgan ma’lumotlar bilan ochilishini va yangi sinov xabari TheHive’ga yetib kelishini tekshirish kerak.
