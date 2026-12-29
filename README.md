Last updated: 2026-12-07

# مكتبة pur للغة APL

مكتبة pur للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pur`.

## التثبيت

```
عمار مكتبة تحميل pur
```

أو من داخل مشروعك:

```apl
استورد pur
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pur`، فلازم تكون متسطبة:

```
pip install pur
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 20، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بور_باتشيد_ريكويريمينتس_ملف_بارسير` | `pur.PatchedRequirementsFileParser` | دالة |
| `بور_باكاجيس_بيب_مين` | `pur.packages.pip.main` | دالة |
| `بور_حدّث_ريكويريمينتس` | `pur.update_requirements` | دالة |
| `بور_وتيلس_اربط_أسطر` | `pur.utils.join_lines` | دالة |
| `بور_وتيلس_اسك_إلى_حدّث` | `pur.utils.ask_to_update` | دالة |
| `بور_وتيلس_بويلد_باكاج_فيندير` | `pur.utils.build_package_finder` | دالة |
| `بور_وتيلس_جلب_باكاج_ريليس_داتيس` | `pur.utils.get_package_release_dates` | دالة |
| `بور_وتيلس_حدّث_ريكويريمينت_سطر` | `pur.utils.update_requirement_line` | دالة |
| `بور_وتيلس_ريكويريمينتس_سطر` | `pur.utils.requirements_line` | دالة |
| `بور_وتيلس_شاولد_حدّث` | `pur.utils.should_update` | دالة |
| `بور_وتيلس_فورمات_قائمة_ارج` | `pur.utils.format_list_arg` | دالة |
| `بور_وتيلس_كان_تشيك_فيرسيون` | `pur.utils.can_check_version` | دالة |
| `بور_وتيلس_كورينت_فيرسيون` | `pur.utils.current_version` | دالة |
| `بور_وتيلس_لاتيست_فيرسيون` | `pur.utils.latest_version` | دالة |
| `بور_وتيلس_ليس_ثان` | `pur.utils.less_than` | دالة |
| `بور_وتيلس_ولد_فيرسيون` | `pur.utils.old_version` | دالة |
| `بور_وتيلس_يكسيت_كود_استثناء` | `pur.utils.ExitCodeException` | دالة |
| `بور_وتيلس_يكسيت_كود_استثناء_شو` | `pur.utils.ExitCodeException.show` | دالة |
| `بور_يكسيبتيونس_إيقاف_وبداتينج` | `pur.exceptions.StopUpdating` | دالة |
| `بور_يكسيبتيونس_ينفاليد_باكاج` | `pur.exceptions.InvalidPackage` | دالة |
| `بور_PUR_جلوبال_وبداتيد` | `pur.PUR_GLOBAL_UPDATED` | ثابت |
