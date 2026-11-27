"""مكتبة validators للغة APL — كلمات عربية كاملة حول حزمة Python: validators.

التحقق من البريد والروابط والآيبيهات والبطاقات والأرقام القومية.

كل كلمة عربية هنا بتتقابل مع مسار Python كامل، والمكتبة مابتلمسش نواة اللغة.
"""

import re

VALIDATORS_FUNCS = {
    "بريد_صحيح": "validators.email",
    "رابط_صحيح": "validators.url",
    "نطاق_صحيح": "validators.domain",
    "اسم_مضيف_صحيح": "validators.hostname",
    "آيبي4_صحيح": "validators.ipv4",
    "آيبي6_صحيح": "validators.ipv6",
    "ماك_صحيح": "validators.mac_address",
    "عملة_صحيحة": "validators.currency",
    "كود_دولة_صحيح": "validators.country_code",
    "كود_نداء_صحيح": "validators.calling_code",
    "بيتكوين_صحيح": "validators.btc_address",
    "ايثيريوم_صحيح": "validators.eth_address",
    "ترون_صحيح": "validators.trx_address",
    "بطاقة_صحيحة": "validators.card_number",
    "آيبان_صحيح": "validators.iban",
    "كود_سيو_صحيح": "validators.cusip",
    "كود_سين_صحيح": "validators.isin",
    "كود_سيدول_صحيح": "validators.sedol",
    "حجم_صحيح": "validators.length",
    "بين_قيمتين": "validators.between",
    "كرون_صحيح": "validators.cron",
    "سلَغ_صحيح": "validators.slug",
    "هاش_ام_دي5_صحيح": "validators.md5",
    "هاش_شا1_صحيح": "validators.sha1",
    "هاش_شا256_صحيح": "validators.sha256",
    "هاش_شا512_صحيح": "validators.sha512",
    "يو_يو_آي_دي_صحيح": "validators.uuid",
    "رقم_ضريبي_فنلندي": "validators.fi_business_id",
    "ضمان_فنلندي": "validators.fi_ssn",
    "ضمان_فرنسي": "validators.fr_ssn",
    "قسم_فرنسي": "validators.fr_department",
    "سي_آي_اف_اسباني": "validators.es_cif",
    "إن_آي_اف_اسباني": "validators.es_nif",
    "إن_آي_إي_اسباني": "validators.es_nie",
    "إن_إن_روسي": "validators.ru_inn",
    "آدهار_هندي": "validators.ind_aadhar",
    "بان_هندي": "validators.ind_pan",
    "بطاقة_أمريكان_اكسبريس": "validators.amex",
    "بطاقة_فيزا": "validators.visa",
    "بطاقة_ماستركارد": "validators.mastercard",
    "بطاقة_دينرز": "validators.diners",
    "بطاقة_ديسكفر": "validators.discover",
    "بطاقة_جي_سي_بي": "validators.jcb",
    "بطاقة_يونيون_باي": "validators.unionpay",
}

VALIDATORS_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(sorted(map(re.escape, VALIDATORS_FUNCS.keys()), key=len, reverse=True)) + r")\s*\("

IMPORT_MODULES = ['validators']
IMPORT_CHECK = r"(?<![\w.])(?:validators)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VALIDATORS_HELP = [
    "لو بريد_صحيح(\"a@b.com\"):",
    "لو رابط_صحيح(\"https://example.com\"):",
]
