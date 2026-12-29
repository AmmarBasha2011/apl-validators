Last updated: 2026-11-27

# مكتبة validators — التحقق من البيانات للغة APL

التحقق من البريد والروابط والآيبيهات والبطاقات والأرقام القومية.

## التثبيت

```
عمار مكتبة تحميل validators
```

الحزمة الحقيقية اللي المكتبة بتلفها: `validators`، واسمها في الإعدادات `package`، فبتنزّل بالاسمين: اسم المكتبة واسم الحزمة.

المكتبة محتاجة حزمة Python دي متسطبة:

```
pip install validators
```

مكتبات APL تانية محتاجة: مفيش.

## الاستخدام

```apl
لو بريد_صحيح("a@b.com"):
لو رابط_صحيح("https://example.com"):
```

## الكلمات اللي بتضيفها

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بريد_صحيح` | `validators.email` | دالة |
| `رابط_صحيح` | `validators.url` | دالة |
| `نطاق_صحيح` | `validators.domain` | دالة |
| `اسم_مضيف_صحيح` | `validators.hostname` | دالة |
| `آيبي4_صحيح` | `validators.ipv4` | دالة |
| `آيبي6_صحيح` | `validators.ipv6` | دالة |
| `ماك_صحيح` | `validators.mac_address` | دالة |
| `عملة_صحيحة` | `validators.currency` | دالة |
| `كود_دولة_صحيح` | `validators.country_code` | دالة |
| `كود_نداء_صحيح` | `validators.calling_code` | دالة |
| `بيتكوين_صحيح` | `validators.btc_address` | دالة |
| `ايثيريوم_صحيح` | `validators.eth_address` | دالة |
| `ترون_صحيح` | `validators.trx_address` | دالة |
| `بطاقة_صحيحة` | `validators.card_number` | دالة |
| `آيبان_صحيح` | `validators.iban` | دالة |
| `كود_سيو_صحيح` | `validators.cusip` | دالة |
| `كود_سين_صحيح` | `validators.isin` | دالة |
| `كود_سيدول_صحيح` | `validators.sedol` | دالة |
| `حجم_صحيح` | `validators.length` | دالة |
| `بين_قيمتين` | `validators.between` | دالة |
| `كرون_صحيح` | `validators.cron` | دالة |
| `سلَغ_صحيح` | `validators.slug` | دالة |
| `هاش_ام_دي5_صحيح` | `validators.md5` | دالة |
| `هاش_شا1_صحيح` | `validators.sha1` | دالة |
| `هاش_شا256_صحيح` | `validators.sha256` | دالة |
| `هاش_شا512_صحيح` | `validators.sha512` | دالة |
| `يو_يو_آي_دي_صحيح` | `validators.uuid` | دالة |
| `رقم_ضريبي_فنلندي` | `validators.fi_business_id` | دالة |
| `ضمان_فنلندي` | `validators.fi_ssn` | دالة |
| `ضمان_فرنسي` | `validators.fr_ssn` | دالة |
| `قسم_فرنسي` | `validators.fr_department` | دالة |
| `سي_آي_اف_اسباني` | `validators.es_cif` | دالة |
| `إن_آي_اف_اسباني` | `validators.es_nif` | دالة |
| `إن_آي_إي_اسباني` | `validators.es_nie` | دالة |
| `إن_إن_روسي` | `validators.ru_inn` | دالة |
| `آدهار_هندي` | `validators.ind_aadhar` | دالة |
| `بان_هندي` | `validators.ind_pan` | دالة |
| `بطاقة_أمريكان_اكسبريس` | `validators.amex` | دالة |
| `بطاقة_فيزا` | `validators.visa` | دالة |
| `بطاقة_ماستركارد` | `validators.mastercard` | دالة |
| `بطاقة_دينرز` | `validators.diners` | دالة |
| `بطاقة_ديسكفر` | `validators.discover` | دالة |
| `بطاقة_جي_سي_بي` | `validators.jcb` | دالة |
| `بطاقة_يونيون_باي` | `validators.unionpay` | دالة |

## الملفات

- `apl-library.json` — إعدادات المكتبة: الاسم، الحزمة الحقيقية، الاعتمادات، وملف الدخول.
- `validators_funcs.py` — الكلمات العربية وجداولها.
- `LICENSE` — رخصة PSF-2.0 زي APL وبايثون.

## الرخصة

كود الربط والكلمات العربية هنا ملك APL ومترخّص PSF-2.0، زي APL وبايثون.

المكتبة بتستدعي `validators`، والحقوق هناك لأصحابها وبرخصتهم الأصلية. الملف ده واجهة عربية حواليها، مش بديل عنها.
