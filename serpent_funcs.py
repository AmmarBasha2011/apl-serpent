"""مولّد تلقائياً — مكتبة serpent لـ APL.

مكتبة serpent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية serpent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SERPENT_FUNCS = {
    "سيربينت_توبيتيس": "serpent.tobytes",
    "سيربينت_حمّل": "serpent.load",
    "سيربينت_دومبس": "serpent.dumps",
    "سيربينت_ريجيستير_كلاس": "serpent.register_class",
    "سيربينت_سيرياليزير": "serpent.Serializer",
    "سيربينت_سيرياليزير_جلب_كلاس_اسم": "serpent.Serializer.get_class_name",
    "سيربينت_سيرياليزير_سير_اري_اري": "serpent.Serializer.ser_array_array",
    "سيربينت_سيرياليزير_سير_استثناء_كلاس": "serpent.Serializer.ser_exception_class",
    "سيربينت_سيرياليزير_سير_افتراضي_كلاس": "serpent.Serializer.ser_default_class",
    "سيربينت_سيرياليزير_سير_بويلتينس_صف": "serpent.Serializer.ser_builtins_tuple",
    "سيربينت_سيرياليزير_سير_بويلتينس_ضبط": "serpent.Serializer.ser_builtins_set",
    "سيربينت_سيرياليزير_سير_بويلتينس_عشري": "serpent.Serializer.ser_builtins_float",
    "سيربينت_سيرياليزير_سير_بويلتينس_فروزينسيت": "serpent.Serializer.ser_builtins_frozenset",
    "سيربينت_سيرياليزير_سير_بويلتينس_قائمة": "serpent.Serializer.ser_builtins_list",
    "سيربينت_سيرياليزير_سير_بويلتينس_قاموس": "serpent.Serializer.ser_builtins_dict",
    "سيربينت_سيرياليزير_سير_بويلتينس_كومبليكس": "serpent.Serializer.ser_builtins_complex",
    "سيربينت_سيرياليزير_سير_تاريخ_ووقت_تاريخ": "serpent.Serializer.ser_datetime_date",
    "سيربينت_سيرياليزير_سير_تاريخ_ووقت_تاريخ_ووقت": "serpent.Serializer.ser_datetime_datetime",
    "سيربينت_سيرياليزير_سير_تاريخ_ووقت_فرق_زمني": "serpent.Serializer.ser_datetime_timedelta",
    "سيربينت_سيرياليزير_سير_تاريخ_ووقت_وقت": "serpent.Serializer.ser_datetime_time",
    "سيربينت_سيرياليزير_سير_ديسيمال_ديسيمال": "serpent.Serializer.ser_decimal_Decimal",
    "سيربينت_سيرياليزير_سير_ويد_UUID": "serpent.Serializer.ser_uuid_UUID",
    "سيربينت_سيرياليزير_سيرياليز": "serpent.Serializer.serialize",
    "سيربينت_فرّغ": "serpent.dump",
    "سيربينت_لودس": "serpent.loads",
    "سيربينت_ونريجيستير_كلاس": "serpent.unregister_class",
}

SERPENT_CONSTS = {
}

IMPORT_MODULES = ['serpent']
IMPORT_CHECK = r"(?<![\w.])(?:serpent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SERPENT_HELP = [
    "# serpent - مكتبة serpent للغة APL",
]

_SERPENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _serpent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SERPENT_CONSTS:
        return SERPENT_CONSTS[word]
    if word in SERPENT_FUNCS:
        return SERPENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SERPENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SERPENT_TOKEN.sub(_serpent_replace, text)
