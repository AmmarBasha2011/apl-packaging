# مكتبة packaging للغة APL

إدارة إصدارات الحزم وبياناتها الوصفية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `packaging`.

## التثبيت

```
عمار مكتبة تحميل packaging
```

أو من داخل مشروعك:

```apl
استورد packaging
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `packaging`، فلازم تكون متسطبة:

```
pip install packaging
```

## الكلمات اللي بتضيفها

**71 عنصراً عربياً** (الدوال: 69، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باكيجنج_بيلوك_باكاج` | `packaging.pylock.Package` | دالة |
| `باكيجنج_بيلوك_باكاج_ارتشيف` | `packaging.pylock.PackageArchive` | دالة |
| `باكيجنج_بيلوك_باكاج_ديريكتوري` | `packaging.pylock.PackageDirectory` | دالة |
| `باكيجنج_بيلوك_باكاج_سديست` | `packaging.pylock.PackageSdist` | دالة |
| `باكيجنج_بيلوك_باكاج_فكس` | `packaging.pylock.PackageVcs` | دالة |
| `باكيجنج_بيلوك_باكاج_وهيل` | `packaging.pylock.PackageWheel` | دالة |
| `باكيجنج_بيلوك_بيلوك` | `packaging.pylock.Pylock` | دالة |
| `باكيجنج_بيلوك_بيلوك_إلى_قاموس` | `packaging.pylock.Pylock.to_dict` | دالة |
| `باكيجنج_بيلوك_بيلوك_فاليدات` | `packaging.pylock.Pylock.validate` | دالة |
| `باكيجنج_بيلوك_بيلوك_فاليداتيون_خطأ` | `packaging.pylock.PylockValidationError` | دالة |
| `باكيجنج_بيلوك_بيلوك_فروم_قاموس` | `packaging.pylock.Pylock.from_dict` | دالة |
| `باكيجنج_بيلوك_بيلوك_ونسوبورتيد_فيرسيون_خطأ` | `packaging.pylock.PylockUnsupportedVersionError` | دالة |
| `باكيجنج_بيلوك_هل_فاليد_بيلوك_مسار` | `packaging.pylock.is_valid_pylock_path` | دالة |
| `باكيجنج_تاجس_اندرويد_بلاتفورمس` | `packaging.tags.android_platforms` | دالة |
| `باكيجنج_تاجس_بارس_تاج` | `packaging.tags.parse_tag` | دالة |
| `باكيجنج_تاجس_بلاتفورم_تاجس` | `packaging.tags.platform_tags` | دالة |
| `باكيجنج_تاجس_تاج` | `packaging.tags.Tag` | دالة |
| `باكيجنج_تاجس_جينيريك_تاجس` | `packaging.tags.generic_tags` | دالة |
| `باكيجنج_تاجس_سيس_تاجس` | `packaging.tags.sys_tags` | دالة |
| `باكيجنج_تاجس_كبيثون_تاجس` | `packaging.tags.cpython_tags` | دالة |
| `باكيجنج_تاجس_كومباتيبل_تاجس` | `packaging.tags.compatible_tags` | دالة |
| `باكيجنج_تاجس_ماك_بلاتفورمس` | `packaging.tags.mac_platforms` | دالة |
| `باكيجنج_تاجس_ينتيربريتير_اسم` | `packaging.tags.interpreter_name` | دالة |
| `باكيجنج_تاجس_ينتيربريتير_فيرسيون` | `packaging.tags.interpreter_version` | دالة |
| `باكيجنج_تاجس_يوس_بلاتفورمس` | `packaging.tags.ios_platforms` | دالة |
| `باكيجنج_ريكويريمينتس_ريكويريمينت` | `packaging.requirements.Requirement` | دالة |
| `باكيجنج_ريكويريمينتس_ينفاليد_ريكويريمينت` | `packaging.requirements.InvalidRequirement` | دالة |
| `باكيجنج_سبيسيفيرس_أساس_سبيسيفير` | `packaging.specifiers.BaseSpecifier` | دالة |
| `باكيجنج_سبيسيفيرس_أساس_سبيسيفير_صفّي` | `packaging.specifiers.BaseSpecifier.filter` | دالة |
| `باكيجنج_سبيسيفيرس_أساس_سبيسيفير_يحتوي` | `packaging.specifiers.BaseSpecifier.contains` | دالة |
| `باكيجنج_سبيسيفيرس_سبيسيفير` | `packaging.specifiers.Specifier` | دالة |
| `باكيجنج_سبيسيفيرس_سبيسيفير_صفّي` | `packaging.specifiers.Specifier.filter` | دالة |
| `باكيجنج_سبيسيفيرس_سبيسيفير_ضبط` | `packaging.specifiers.SpecifierSet` | دالة |
| `باكيجنج_سبيسيفيرس_سبيسيفير_ضبط_صفّي` | `packaging.specifiers.SpecifierSet.filter` | دالة |
| `باكيجنج_سبيسيفيرس_سبيسيفير_ضبط_يحتوي` | `packaging.specifiers.SpecifierSet.contains` | دالة |
| `باكيجنج_سبيسيفيرس_سبيسيفير_يحتوي` | `packaging.specifiers.Specifier.contains` | دالة |
| `باكيجنج_سبيسيفيرس_ينفاليد_سبيسيفير` | `packaging.specifiers.InvalidSpecifier` | دالة |
| `باكيجنج_فيرسيون_بارس` | `packaging.version.parse` | دالة |
| `باكيجنج_فيرسيون_فيرسيون` | `packaging.version.Version` | دالة |
| `باكيجنج_فيرسيون_ينفاليد_فيرسيون` | `packaging.version.InvalidVersion` | دالة |
| `باكيجنج_ليسينسيس_كانونيكاليز_ليسينس_يكسبريسيون` | `packaging.licenses.canonicalize_license_expression` | دالة |
| `باكيجنج_ليسينسيس_ينفاليد_ليسينس_يكسبريسيون` | `packaging.licenses.InvalidLicenseExpression` | دالة |
| `باكيجنج_ماركيرس_افتراضي_ينفيرونمينت` | `packaging.markers.default_environment` | دالة |
| `باكيجنج_ماركيرس_فورمات_فول_فيرسيون` | `packaging.markers.format_full_version` | دالة |
| `باكيجنج_ماركيرس_ماركير` | `packaging.markers.Marker` | دالة |
| `باكيجنج_ماركيرس_ماركير_يفالوات` | `packaging.markers.Marker.evaluate` | دالة |
| `باكيجنج_ماركيرس_ونديفينيد_كومباريسون` | `packaging.markers.UndefinedComparison` | دالة |
| `باكيجنج_ماركيرس_ونديفينيد_ينفيرونمينت_اسم` | `packaging.markers.UndefinedEnvironmentName` | دالة |
| `باكيجنج_ماركيرس_ينفاليد_ماركير` | `packaging.markers.InvalidMarker` | دالة |
| `باكيجنج_ماركيرس_ينفيرونمينت` | `packaging.markers.Environment` | دالة |
| `باكيجنج_ميتاداتا_RFC_822_بوليسي` | `packaging.metadata.RFC822Policy` | دالة |
| `باكيجنج_ميتاداتا_RFC_822_بوليسي_هيدير_ستور_بارس` | `packaging.metadata.RFC822Policy.header_store_parse` | دالة |
| `باكيجنج_ميتاداتا_RFC_822_ميساج` | `packaging.metadata.RFC822Message` | دالة |
| `باكيجنج_ميتاداتا_RFC_822_ميساج_اس_بايتات` | `packaging.metadata.RFC822Message.as_bytes` | دالة |
| `باكيجنج_ميتاداتا_بارس_يميل` | `packaging.metadata.parse_email` | دالة |
| `باكيجنج_ميتاداتا_راو_ميتاداتا` | `packaging.metadata.RawMetadata` | دالة |
| `باكيجنج_ميتاداتا_ميتاداتا` | `packaging.metadata.Metadata` | دالة |
| `باكيجنج_ميتاداتا_ميتاداتا_اس_رفك_822` | `packaging.metadata.Metadata.as_rfc822` | دالة |
| `باكيجنج_ميتاداتا_ميتاداتا_فروم_راو` | `packaging.metadata.Metadata.from_raw` | دالة |
| `باكيجنج_ميتاداتا_ميتاداتا_فروم_يميل` | `packaging.metadata.Metadata.from_email` | دالة |
| `باكيجنج_ميتاداتا_ينفاليد_ميتاداتا` | `packaging.metadata.InvalidMetadata` | دالة |
| `باكيجنج_وتيلس_بارس_سديست_فيلينام` | `packaging.utils.parse_sdist_filename` | دالة |
| `باكيجنج_وتيلس_بارس_وهيل_فيلينام` | `packaging.utils.parse_wheel_filename` | دالة |
| `باكيجنج_وتيلس_كانونيكاليز_اسم` | `packaging.utils.canonicalize_name` | دالة |
| `باكيجنج_وتيلس_كانونيكاليز_فيرسيون` | `packaging.utils.canonicalize_version` | دالة |
| `باكيجنج_وتيلس_هل_نورماليزيد_اسم` | `packaging.utils.is_normalized_name` | دالة |
| `باكيجنج_وتيلس_ينفاليد_اسم` | `packaging.utils.InvalidName` | دالة |
| `باكيجنج_وتيلس_ينفاليد_سديست_فيلينام` | `packaging.utils.InvalidSdistFilename` | دالة |
| `باكيجنج_وتيلس_ينفاليد_وهيل_فيلينام` | `packaging.utils.InvalidWheelFilename` | دالة |
| `باكيجنج_بيلوك_TYPE_تشيكينج` | `packaging.pylock.TYPE_CHECKING` | ثابت |
| `باكيجنج_فيرسيون_فيرسيون_باتيرن` | `packaging.version.VERSION_PATTERN` | ثابت |
