# 3-sonli ish. Linux serveriga takroriy SSH urinishlari

[Bosh sahifa](../README_UZ.md) · [English](ssh.md)

**Qaror.** Ruxsatli laboratoriya sinovida qoida takroriy urinishlarni to‘g‘ri aniqladi. Shu sabab ishni «True Positive» deb yopdim. Blok paytida sinov mijozidan ulanishlar javobsiz qoldi, boshqaruv aloqasi saqlandi. Tekshirilgan yozuvlarda ruxsatsiz kirish yoki ma’lumot yo‘qolishi belgilarini topmadim.

## Nega boshqaruvga alohida yo‘l kerak bo‘ldi?

Kali Linux Windows kompyuterimdagi VirtualBox ichida ishladi. Ikkalasi ham bir tashqi manzildan foydalandi. Target shu manzilni bloklasa, Windows’dan bevosita yangi ulanish ham to‘xtashi mumkin edi. Sinovdan oldin Wazuh serveri orqali alohida boshqaruv ulanishini tekshirdim. Oxirgi ulanishni Wazuh serveri ochgani uchun Target shu serverni manba deb ko‘rdi. Windows manzili o‘zgarishsiz qoldi.

## Voqealar ketma-ketligi

2026-yil 12-dekabrda bir manbadan mavjud bo‘lmagan bitta foydalanuvchi nomi bilan sakkizta urinish qayd etildi. Jadvalda UTC vaqti berilgan. Paneldagi Toshkent vaqti undan besh soat oldinda.

| Vaqt | Kuzatilgan holat |
| --- | --- |
| 14:50:55 | Shu manbani bloklaydigan qoida yo‘q edi. |
| 14:51:27, :30, :34, :37 | SSH jurnalida dastlabki to‘rtta yozuv paydo bo‘ldi. |
| 14:51:40, :43, :46, :49 | Yana to‘rtta urinish qayd etildi. Oxirgisi guruhdagi sakkizinchi yozuv bo‘ldi. |
| 14:51:51.496 | Wazuh 5712-qoida bo‘yicha 10-darajali ogohlantirish chiqardi. |
| 14:51:51, soniya aniqligida | Agent jurnalida Active Response’ning `add` buyrug‘i qayd etildi. |
| 14:52:21 | Target’da blok qoidasi borligini tekshirdim. |
| Belgilangan besh daqiqa o‘tgach | Jurnalda `delete` ko‘rindi. Qoida olib tashlandi va SSH yana javob berdi. |

**Hisoblash usuli.** `previous_output` maydonidagi yettita oldingi yozuvga `full_log` maydonidagi bitta joriy yozuvni qo‘shdim. Birinchi va oxirgi urinish orasida 22 soniya o‘tdi. Oxirgi urinishdan xabar chiqquncha taxminan ikki soniya o‘tdi. Bu ikki o‘lchovdan blok aynan qachon kuchga kirganini aniqlab bo‘lmaydi. Buyruq va ogohlantirish vaqtlari turli aniqlikda yozilgan.

![Kali terminalida kirishni rad etish javobidan keyin ulanishlar javobsiz qoldi](../screenshots/client-response.png)

Terminalda sinovning davomiy qismi ham ko‘rinadi. Jadvaldagi sakkizta yozuv bitta ogohlantirishga tegishli. Ulanish turli sabablarga ko‘ra javobsiz qolishi mumkin. Shu sabab agent jurnali bilan birga himoya qoidasini ham tekshirdim. Blokdan keyin `Permission denied` qaytishi SSH yana ishlaganini va tizim kirishga ruxsat bermaganini ko‘rsatdi.

## Xabarni hodisaga bog‘lash

![TheHive’da 12-dekabrdagi 5712-qoida va T1110 kodi](../screenshots/thehive-5712.png)

TheHive tavsifidagi Wazuh identifikatori bilan javob jurnalidagi identifikatorning oxirgi raqamlari farq qildi. Ikkalasini ham ichki qaydlarimda saqladim. Vaqt, agent, qoida, foydalanuvchi va manba mos keldi. Raqamlar nega farq qilganini aniqlay olmadim.

[16-dekabrdagi alohida xabar](../screenshots/separate-alert.png) ham shu qoidaga mos keldi. Manba boshqa bo‘lgani uchun uni 3-sonli ishga qo‘shmadim. [MITRE ATT&CK T1110](https://attack.mitre.org/techniques/T1110/) bu xatti-harakat turini tavsiflaydi. Kodga qarab insonning shaxsi yoki niyatini aniqlab bo‘lmaydi.

## Tahlilchi qarori

TheHive orqali MaxMind GeoIP tahlilini o‘zim ishga tushirdim. Cortex sinov manbasi uchun O‘zbekiston va Osiyoni ko‘rsatdi. Shahar maydoni bo‘sh edi. Bu natijadan manzil haqida qo‘shimcha ma’lumot sifatida foydalandim.

SSH yozuvlari, agent buyruqlari, himoya qoidasi va mijoz javoblarini solishtirib ishni yopdim. Keyingi sinovda blokni qisqaroq oraliqlarda tekshirish va asl ogohlantirish raqamini har bir bosqichda kuzatish kerak.

[Laboratoriyani qurish](../docs/lab.uz.md) · [Barqarorlik va zaxiralar](../docs/operations.uz.md)
