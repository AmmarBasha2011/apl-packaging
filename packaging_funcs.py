"""مولّد تلقائياً — مكتبة packaging لـ APL.

إدارة إصدارات الحزم وبياناتها الوصفية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية packaging، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PACKAGING_FUNCS = {
    "باكيجنج_بيلوك_باكاج": "packaging.pylock.Package",
    "باكيجنج_بيلوك_باكاج_ارتشيف": "packaging.pylock.PackageArchive",
    "باكيجنج_بيلوك_باكاج_ديريكتوري": "packaging.pylock.PackageDirectory",
    "باكيجنج_بيلوك_باكاج_سديست": "packaging.pylock.PackageSdist",
    "باكيجنج_بيلوك_باكاج_فكس": "packaging.pylock.PackageVcs",
    "باكيجنج_بيلوك_باكاج_وهيل": "packaging.pylock.PackageWheel",
    "باكيجنج_بيلوك_بيلوك": "packaging.pylock.Pylock",
    "باكيجنج_بيلوك_بيلوك_إلى_قاموس": "packaging.pylock.Pylock.to_dict",
    "باكيجنج_بيلوك_بيلوك_فاليدات": "packaging.pylock.Pylock.validate",
    "باكيجنج_بيلوك_بيلوك_فاليداتيون_خطأ": "packaging.pylock.PylockValidationError",
    "باكيجنج_بيلوك_بيلوك_فروم_قاموس": "packaging.pylock.Pylock.from_dict",
    "باكيجنج_بيلوك_بيلوك_ونسوبورتيد_فيرسيون_خطأ": "packaging.pylock.PylockUnsupportedVersionError",
    "باكيجنج_بيلوك_هل_فاليد_بيلوك_مسار": "packaging.pylock.is_valid_pylock_path",
    "باكيجنج_تاجس_اندرويد_بلاتفورمس": "packaging.tags.android_platforms",
    "باكيجنج_تاجس_بارس_تاج": "packaging.tags.parse_tag",
    "باكيجنج_تاجس_بلاتفورم_تاجس": "packaging.tags.platform_tags",
    "باكيجنج_تاجس_تاج": "packaging.tags.Tag",
    "باكيجنج_تاجس_جينيريك_تاجس": "packaging.tags.generic_tags",
    "باكيجنج_تاجس_سيس_تاجس": "packaging.tags.sys_tags",
    "باكيجنج_تاجس_كبيثون_تاجس": "packaging.tags.cpython_tags",
    "باكيجنج_تاجس_كومباتيبل_تاجس": "packaging.tags.compatible_tags",
    "باكيجنج_تاجس_ماك_بلاتفورمس": "packaging.tags.mac_platforms",
    "باكيجنج_تاجس_ينتيربريتير_اسم": "packaging.tags.interpreter_name",
    "باكيجنج_تاجس_ينتيربريتير_فيرسيون": "packaging.tags.interpreter_version",
    "باكيجنج_تاجس_يوس_بلاتفورمس": "packaging.tags.ios_platforms",
    "باكيجنج_ريكويريمينتس_ريكويريمينت": "packaging.requirements.Requirement",
    "باكيجنج_ريكويريمينتس_ينفاليد_ريكويريمينت": "packaging.requirements.InvalidRequirement",
    "باكيجنج_سبيسيفيرس_أساس_سبيسيفير": "packaging.specifiers.BaseSpecifier",
    "باكيجنج_سبيسيفيرس_أساس_سبيسيفير_صفّي": "packaging.specifiers.BaseSpecifier.filter",
    "باكيجنج_سبيسيفيرس_أساس_سبيسيفير_يحتوي": "packaging.specifiers.BaseSpecifier.contains",
    "باكيجنج_سبيسيفيرس_سبيسيفير": "packaging.specifiers.Specifier",
    "باكيجنج_سبيسيفيرس_سبيسيفير_صفّي": "packaging.specifiers.Specifier.filter",
    "باكيجنج_سبيسيفيرس_سبيسيفير_ضبط": "packaging.specifiers.SpecifierSet",
    "باكيجنج_سبيسيفيرس_سبيسيفير_ضبط_صفّي": "packaging.specifiers.SpecifierSet.filter",
    "باكيجنج_سبيسيفيرس_سبيسيفير_ضبط_يحتوي": "packaging.specifiers.SpecifierSet.contains",
    "باكيجنج_سبيسيفيرس_سبيسيفير_يحتوي": "packaging.specifiers.Specifier.contains",
    "باكيجنج_سبيسيفيرس_ينفاليد_سبيسيفير": "packaging.specifiers.InvalidSpecifier",
    "باكيجنج_فيرسيون_بارس": "packaging.version.parse",
    "باكيجنج_فيرسيون_فيرسيون": "packaging.version.Version",
    "باكيجنج_فيرسيون_ينفاليد_فيرسيون": "packaging.version.InvalidVersion",
    "باكيجنج_ليسينسيس_كانونيكاليز_ليسينس_يكسبريسيون": "packaging.licenses.canonicalize_license_expression",
    "باكيجنج_ليسينسيس_ينفاليد_ليسينس_يكسبريسيون": "packaging.licenses.InvalidLicenseExpression",
    "باكيجنج_ماركيرس_افتراضي_ينفيرونمينت": "packaging.markers.default_environment",
    "باكيجنج_ماركيرس_فورمات_فول_فيرسيون": "packaging.markers.format_full_version",
    "باكيجنج_ماركيرس_ماركير": "packaging.markers.Marker",
    "باكيجنج_ماركيرس_ماركير_يفالوات": "packaging.markers.Marker.evaluate",
    "باكيجنج_ماركيرس_ونديفينيد_كومباريسون": "packaging.markers.UndefinedComparison",
    "باكيجنج_ماركيرس_ونديفينيد_ينفيرونمينت_اسم": "packaging.markers.UndefinedEnvironmentName",
    "باكيجنج_ماركيرس_ينفاليد_ماركير": "packaging.markers.InvalidMarker",
    "باكيجنج_ماركيرس_ينفيرونمينت": "packaging.markers.Environment",
    "باكيجنج_ميتاداتا_RFC_822_بوليسي": "packaging.metadata.RFC822Policy",
    "باكيجنج_ميتاداتا_RFC_822_بوليسي_هيدير_ستور_بارس": "packaging.metadata.RFC822Policy.header_store_parse",
    "باكيجنج_ميتاداتا_RFC_822_ميساج": "packaging.metadata.RFC822Message",
    "باكيجنج_ميتاداتا_RFC_822_ميساج_اس_بايتات": "packaging.metadata.RFC822Message.as_bytes",
    "باكيجنج_ميتاداتا_بارس_يميل": "packaging.metadata.parse_email",
    "باكيجنج_ميتاداتا_راو_ميتاداتا": "packaging.metadata.RawMetadata",
    "باكيجنج_ميتاداتا_ميتاداتا": "packaging.metadata.Metadata",
    "باكيجنج_ميتاداتا_ميتاداتا_اس_رفك_822": "packaging.metadata.Metadata.as_rfc822",
    "باكيجنج_ميتاداتا_ميتاداتا_فروم_راو": "packaging.metadata.Metadata.from_raw",
    "باكيجنج_ميتاداتا_ميتاداتا_فروم_يميل": "packaging.metadata.Metadata.from_email",
    "باكيجنج_ميتاداتا_ينفاليد_ميتاداتا": "packaging.metadata.InvalidMetadata",
    "باكيجنج_وتيلس_بارس_سديست_فيلينام": "packaging.utils.parse_sdist_filename",
    "باكيجنج_وتيلس_بارس_وهيل_فيلينام": "packaging.utils.parse_wheel_filename",
    "باكيجنج_وتيلس_كانونيكاليز_اسم": "packaging.utils.canonicalize_name",
    "باكيجنج_وتيلس_كانونيكاليز_فيرسيون": "packaging.utils.canonicalize_version",
    "باكيجنج_وتيلس_هل_نورماليزيد_اسم": "packaging.utils.is_normalized_name",
    "باكيجنج_وتيلس_ينفاليد_اسم": "packaging.utils.InvalidName",
    "باكيجنج_وتيلس_ينفاليد_سديست_فيلينام": "packaging.utils.InvalidSdistFilename",
    "باكيجنج_وتيلس_ينفاليد_وهيل_فيلينام": "packaging.utils.InvalidWheelFilename",
}

PACKAGING_CONSTS = {
    "باكيجنج_بيلوك_TYPE_تشيكينج": "packaging.pylock.TYPE_CHECKING",
    "باكيجنج_فيرسيون_فيرسيون_باتيرن": "packaging.version.VERSION_PATTERN",
}

IMPORT_MODULES = ['packaging', 'packaging.licenses', 'packaging.markers', 'packaging.metadata', 'packaging.pylock', 'packaging.requirements', 'packaging.specifiers', 'packaging.tags', 'packaging.utils', 'packaging.version']
IMPORT_CHECK = r"(?<![\w.])(?:packaging)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PACKAGING_HELP = [
    "# packaging - إدارة إصدارات الحزم وبياناتها الوصفية",
]

_PACKAGING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _packaging_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PACKAGING_CONSTS:
        return PACKAGING_CONSTS[word]
    if word in PACKAGING_FUNCS:
        return PACKAGING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PACKAGING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PACKAGING_TOKEN.sub(_packaging_replace, text)
