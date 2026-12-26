# Laboratoriyani qanday uladim?

[Bosh sahifa](../README_UZ.md) · [English](lab.md) · [3-sonli ish](../incident-reports/ssh.uz.md)

Quyida tizimni qaysi tartibda tekshirganimni ko‘rsataman. Ochiq paketda sinov qoidasi va xabarni tayyorlash uchun oflayn namuna bor. Haqiqiy ulanish kalitlari, serverga xabar yuborish va tarmoq qoidalarini avtomatik o‘zgartirish qismlarini paketga kiritmadim.

## 1. Serverlarning vazifalarini ajratish

| Joylashuv | Sinovdagi resurs | Vazifasi |
| --- | --- | --- |
| Oracle Cloud, kuzatiladigan Linux serveri | 1 GB tezkor xotira | SSH, journald, Wazuh agenti va firewalld |
| Oracle Cloud, kuzatuv serveri | 1 OCPU, 6 GB tezkor xotira | Wazuh Manager hodisalarni tekshiradi. Filebeat xabarlarni Wazuh Indexer’ga uzatadi. Natija panelda ko‘rinadi. |
| Google Cloud, tahlil serveri | 4 vCPU, 16 GB tezkor xotira | TheHive’da ish yuritiladi. Cortex tahlilni bajaradi. Cassandra va Elasticsearch ilovalar ma’lumotlari va indekslarini saqlaydi. |

Bu resurslarni sinovda ishlatdim. Kichik serverda [xotira tanqisligini](operations.uz.md) ham kuzatdim. Wazuh Indexer va Google’dagi Elasticsearch turli ilovalarga xizmat qildi.

## 2. Asl yozuvni tekshirish

![Manzili yashirilgan bitta faol Wazuh agenti](../screenshots/wazuh-agent.png)

Agent himoya qilinayotgan serverning **ichida** ishladi. Uni ulab bo‘lgach, serverdagi SSH yozuvini markazdagi ajratilgan maydonlar bilan solishtirdim. Ayrim xatolik yozuvlari `rhost` maydoni bilan tugagan. Dastlab dekoder manzilni shu joydan o‘qimay qolgan. Mahalliy dekoderni moslab, `data.srcip` qiymatini asl jurnal bilan tekshirdim.

Ochiq namunada haqiqiy manzil yo‘q. Laboratoriyada manbasi tasdiqlanmagan yozuv asosida manzilni bloklash to‘g‘ri bo‘lmaydi.

## 3. Aniqlash va yetkazishni alohida sinash

Wazuh 4.x muhitida [mahalliy qoida](https://documentation.wazuh.com/4.14/user-manual/ruleset/rules/custom.html) va [integratsiya filtri](https://documentation.wazuh.com/4.14/user-manual/reference/ossec-conf/integration.html) alohida ishlaydi. [XML namunasi](../configurations/bmi-demo.xml) jurnaldagi zararsiz sinov yozuvini taniydi.

O‘zingiz boshqaradigan, jurnal yig‘ish sozlangan alohida laboratoriyada avval `100998` raqami bo‘shligini tekshiring. Mahalliy qoida yuklangach, kuzatiladigan serverda bitta sinov yozuvi kifoya.

```sh
logger -t bmilab BMI_SOC_OK
```

1. Belgini avval server jurnalidan, keyin Manager’da `100998` raqamli ogohlantirishdan qidiring.
2. Xabar faqat Wazuh’da ko‘rinsa, integratsiya filtri, tunnel va xizmat hisobi huquqlarini alohida tekshiring. SSH tunneli orqali ulanishning o‘zi API’ga yozish huquqini bermaydi.
3. Asl laboratoriyada dastur saralangan JSON xabarlarini TheHive’ga yuborgan. HTTP javobini ko‘rib, so‘ng xabarni TheHive ichidan topdim. Takroran jo‘natishdan oldin `sourceRef` bo‘yicha avvalgi xabarni qidirdim.

[Oflayn namuna](../integrations/preview.py) sinov agenti uchun `100998`, `100999`, `2502` va `5712` qoidalarini qabul qiladi. Unda tayyor sarlavhalar va sun’iy hodisa raqami ishlatiladi. Ichki dastur IP manzilini alohida obyekt qilib biriktirgan. Ochiq namuna manzilni chiqarmaydi va API’ga murojaat qilmaydi. [Qo‘shimcha filtrlar](operations.uz.md) kengaytirilgan laboratoriyada ishlatilgan.

## 4. Avtomatik javob va tahlilchining vazifasi

[Wazuh Active Response](https://documentation.wazuh.com/4.14/user-manual/capabilities/active-response/how-to-configure.html) himoyalanayotgan serverda ishladi. Ishga tushish chegarasi 10-daraja, cheklov muddati 300 soniya edi. Sinovni takrorlaganda avval mustaqil boshqaruv yo‘lini tekshirib, javobni faqat sinalgan qoidaga bog‘lagan bo‘lardim.

TheHive xabarni avtomatik oldi. Men manba obyektini tanlab, [tahlilni qo‘lda boshladim](https://docs.strangebee.com/thehive/user-guides/analyst-corner/cases/observables/run-analyzers-on-an-observable/).

![Cortex’dagi muvaffaqiyatli MaxMind va DNS nazorat topshiriqlari](../screenshots/cortex-jobs.png)

Rasmda nazorat topshiriqlari ko‘rinadi. Natijani ishga qo‘shishdan oldin topshiriq holati va hisobotni tekshirdim.

![Boshqa manba uchun GeoIP tahlili Unknown IP address javobini qaytardi](../screenshots/geoip-miss.png)

Boshqa manba uchun ikki marta `Unknown IP address` javobi keldi. Bu manbaning joylashuvi aniqlanmaganini qayd etdim. Ushbu natija [SSH sinovi](../incident-reports/ssh.uz.md) bo‘yicha qarorga ta’sir qilmadi.
