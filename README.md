# مكتبة serpent للغة APL

مكتبة serpent للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `serpent`.

## التثبيت

```
عمار مكتبة تحميل serpent
```

أو من داخل مشروعك:

```apl
استورد serpent
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `serpent`، فلازم تكون متسطبة:

```
pip install serpent
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 26، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيربينت_توبيتيس` | `serpent.tobytes` | دالة |
| `سيربينت_حمّل` | `serpent.load` | دالة |
| `سيربينت_دومبس` | `serpent.dumps` | دالة |
| `سيربينت_ريجيستير_كلاس` | `serpent.register_class` | دالة |
| `سيربينت_سيرياليزير` | `serpent.Serializer` | دالة |
| `سيربينت_سيرياليزير_جلب_كلاس_اسم` | `serpent.Serializer.get_class_name` | دالة |
| `سيربينت_سيرياليزير_سير_اري_اري` | `serpent.Serializer.ser_array_array` | دالة |
| `سيربينت_سيرياليزير_سير_استثناء_كلاس` | `serpent.Serializer.ser_exception_class` | دالة |
| `سيربينت_سيرياليزير_سير_افتراضي_كلاس` | `serpent.Serializer.ser_default_class` | دالة |
| `سيربينت_سيرياليزير_سير_بويلتينس_صف` | `serpent.Serializer.ser_builtins_tuple` | دالة |
| `سيربينت_سيرياليزير_سير_بويلتينس_ضبط` | `serpent.Serializer.ser_builtins_set` | دالة |
| `سيربينت_سيرياليزير_سير_بويلتينس_عشري` | `serpent.Serializer.ser_builtins_float` | دالة |
| `سيربينت_سيرياليزير_سير_بويلتينس_فروزينسيت` | `serpent.Serializer.ser_builtins_frozenset` | دالة |
| `سيربينت_سيرياليزير_سير_بويلتينس_قائمة` | `serpent.Serializer.ser_builtins_list` | دالة |
| `سيربينت_سيرياليزير_سير_بويلتينس_قاموس` | `serpent.Serializer.ser_builtins_dict` | دالة |
| `سيربينت_سيرياليزير_سير_بويلتينس_كومبليكس` | `serpent.Serializer.ser_builtins_complex` | دالة |
| `سيربينت_سيرياليزير_سير_تاريخ_ووقت_تاريخ` | `serpent.Serializer.ser_datetime_date` | دالة |
| `سيربينت_سيرياليزير_سير_تاريخ_ووقت_تاريخ_ووقت` | `serpent.Serializer.ser_datetime_datetime` | دالة |
| `سيربينت_سيرياليزير_سير_تاريخ_ووقت_فرق_زمني` | `serpent.Serializer.ser_datetime_timedelta` | دالة |
| `سيربينت_سيرياليزير_سير_تاريخ_ووقت_وقت` | `serpent.Serializer.ser_datetime_time` | دالة |
| `سيربينت_سيرياليزير_سير_ديسيمال_ديسيمال` | `serpent.Serializer.ser_decimal_Decimal` | دالة |
| `سيربينت_سيرياليزير_سير_ويد_UUID` | `serpent.Serializer.ser_uuid_UUID` | دالة |
| `سيربينت_سيرياليزير_سيرياليز` | `serpent.Serializer.serialize` | دالة |
| `سيربينت_فرّغ` | `serpent.dump` | دالة |
| `سيربينت_لودس` | `serpent.loads` | دالة |
| `سيربينت_ونريجيستير_كلاس` | `serpent.unregister_class` | دالة |
