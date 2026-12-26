# Bulutdagi SOC laboratoriyasi

[English](README.md) / **O‘zbekcha**

[Hodisa tahlili](incident-reports/ssh.uz.md) · [Laboratoriyani qurish](docs/lab.uz.md) · [Barqarorlik va zaxiralar](docs/operations.uz.md) · [Python namunasi](integrations/preview.py)

**Takroriy SSH urinishlarini to‘xtatganda administrator serverni boshqara oladimi?** Shu savolni tekshirish uchun Oracle Cloud va Google Cloud’da uchta serverdan iborat xavfsizlik operatsiyalari markazini (SOC) qurdim. Sinov mijozi va Windows kompyuterim bir xil tashqi manzildan foydalangani uchun boshqaruvga oldindan alohida SSH tunneli ochdim.

**Natija.** Wazuh 22 soniya davomida qayd etilgan sakkizta urinishni bitta ogohlantirishga birlashtirdi. Himoya qilinayotgan server manbani vaqtincha blokladi. Boshqaruv aloqam saqlanib qoldi. TheHive’da xabarni tekshirdim va Cortex orqali manbani tahlil qildim.

![Wazuh panelida 5710, 5712 va 657 yozuvlari](screenshots/wazuh-ssh.png)

*Rasmdagi satrlar pastdan yuqoriga qarab o‘qiladi. 5712-qoida takroriy urinishlarni birlashtirdi. Uning tepasidagi 657-yozuv javob buyrug‘i ishga tushganini ko‘rsatadi. Blok ishlaganini serverda alohida tekshirdim.*

## Tizim qanday ishlaydi?

```mermaid
flowchart LR
    subgraph OCI["Oracle Cloud"]
        T["Linux serveri<br/>Wazuh agenti va firewalld"]
        W["Wazuh Manager"]
        I["Filebeat → Indexer → Dashboard"]
        T -->|SSH jurnali| W
        W -->|Avtomatik javob| T
        W --> I
    end
    subgraph GCP["Google Cloud"]
        H["TheHive"]
        C["Cortex"]
        H -->|Tahlilchi GeoIP tahlilini boshlaydi| C
        C -->|Hisobot| H
    end
    W -->|Tanlangan xabarlar SSH tunneli orqali| H
```

| Bosqich | Laboratoriyada olingan dalil |
| --- | --- |
| Kuzatish | [Agentni himoya qilinayotgan serverga](screenshots/wazuh-agent.png) o‘rnatdim. Manba maydonini asl SSH yozuvi bilan solishtirdim. |
| Cheklash | [Sinov mijozida](screenshots/client-response.png) avval SSH kirishni rad etdi, keyin ulanish javobsiz qoldi. 300 soniyalik cheklov tugagach, SSH yana javob berdi. |
| Tahlil | [TheHive’dagi xabarda](screenshots/thehive-5712.png) 5712-qoida va ATT&CK T1110 kodi ko‘rindi. Boshqa kundagi hodisani alohida qoldirdim. |
| Qaror | Ruxsatli sinovdagi urinishlar to‘g‘ri aniqlangani uchun 3-sonli ishni «True Positive» deb yopdim. Ruxsatsiz kirish yoki ma’lumot yo‘qolishi kuzatilmadi. |

## Xabar qanday tayyorlanishini kompyuterda sinash

[Python namunasi](integrations/preview.py) Wazuh xabarini saralab, TheHive uchun kerakli maydonlarni tayyorlaydi. Namuna sun’iy yozuv bilan ishlaydi va hech bir serverga ulanmaydi. Python 3.10 yoki undan yangi versiyada loyiha papkasidan quyidagi ikki buyruqni bajaring. Qo‘shimcha kutubxona kerak emas.

```sh
python integrations/preview.py examples/ssh.json
python -m unittest discover -s tests -v
```

Natijani [expected.json](examples/expected.json) bilan solishtiring. Kirish faylining **alohida nusxasida** agent raqamini `999` ga almashtirsangiz, filtr xabarni o‘tkazmaydi. Namuna manba manzilini, erkin matnni va asl jurnalni chiqarmaydi. U tarmoq qoidalarini ham o‘zgartirmaydi.

## Batafsil materiallar

- [3-sonli ish tahlili](incident-reports/ssh.uz.md) voqealar vaqtini, umumiy tashqi manzil muammosini va yakuniy qarorni tushuntiradi.
- [Laboratoriyani qurish va tekshirish](docs/lab.uz.md) serverlar, jurnalni o‘qish, zararsiz sinov qoidasi va tahlilchining ishini yoritadi.
- [Barqarorlik va zaxiralar](docs/operations.uz.md) ikki kunlik xotira kuzatuvi, konteynerlarni ishga tushirishdagi xato va uchta arxiv tekshiruvini ko‘rsatadi. To‘liq tiklash hali sinalmagan.

Bitiruv loyihasida bitta Linux serveri kuzatildi. Rasmlarda manzillar yashirilgan. Paketga hisob kalitlari, asl jurnal fayllari va server zaxiralari kiritilmagan.
