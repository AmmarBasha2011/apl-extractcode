"""مولّد تلقائياً — مكتبة extractcode لـ APL.

مكتبة extractcode للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية extractcode، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXTRACTCODE_FUNCS = {
    "يكستراكتكود_ابي_يكستراكت_ارتشيف": "extractcode.api.extract_archive",
    "يكستراكتكود_ابي_يكستراكت_ارتشيفيس": "extractcode.api.extract_archives",
    "يكستراكتكود_احذف_ارتشيف_سوفيكس": "extractcode.remove_archive_suffix",
    "يكستراكتكود_احذف_باكسلاشيس_اند_دوتدوتس": "extractcode.remove_backslashes_and_dotdots",
    "يكستراكتكود_جديد_اسم": "extractcode.new_name",
    "يكستراكتكود_جلب_يكستراكتيون_مسار": "extractcode.get_extraction_path",
    "يكستراكتكود_سيفينزيب_بارس_7_ز_ليستينج": "extractcode.sevenzip.parse_7z_listing",
    "يكستراكتكود_سيفينزيب_بويلد_7_ز_يكستراكت_كوماند": "extractcode.sevenzip.build_7z_extract_command",
    "يكستراكتكود_سيفينزيب_جلب_7_ز_وارنينجس": "extractcode.sevenzip.get_7z_warnings",
    "يكستراكتكود_سيفينزيب_جلب_7_ز_يرورس": "extractcode.sevenzip.get_7z_errors",
    "يكستراكتكود_سيفينزيب_جلب_كوماند_لوكاتيون": "extractcode.sevenzip.get_command_location",
    "يكستراكتكود_سيفينزيب_قائمة_يكستراكتيد_7_ز_فيليس": "extractcode.sevenzip.list_extracted_7z_files",
    "يكستراكتكود_سيفينزيب_قائمة_ينتريس": "extractcode.sevenzip.list_entries",
    "يكستراكتكود_سيفينزيب_كونفيرت_وارنينجس_إلى_قائمة": "extractcode.sevenzip.convert_warnings_to_list",
    "يكستراكتكود_سيفينزيب_هل_رار": "extractcode.sevenzip.is_rar",
    "يكستراكتكود_سيفينزيب_يكستراكت": "extractcode.sevenzip.extract",
    "يكستراكتكود_سيفينزيب_يكستراكت_كل_فيليس_عند_ونك": "extractcode.sevenzip.extract_all_files_at_once",
    "يكستراكتكود_سيفينزيب_يكستراكت_ملف_حسب_ملف": "extractcode.sevenzip.extract_file_by_file",
    "يكستراكتكود_سيفينزيب_ينتري": "extractcode.sevenzip.Entry",
    "يكستراكتكود_سيفينزيب_ينتري_إلى_قاموس": "extractcode.sevenzip.Entry.to_dict",
    "يكستراكتكود_سيفينزيب_ينتري_فروم_قاموس": "extractcode.sevenzip.Entry.from_dict",
    "يكستراكتكود_سيفينزيب_ينتري_هل_ريلاتيف_مسار": "extractcode.sevenzip.Entry.is_relative_path",
    "يكستراكتكود_سيفينزيب_ينتري_هل_يمبتي": "extractcode.sevenzip.Entry.is_empty",
    "يكستراكتكود_سيفينزيب_ينتري_يملك_يليجال_مسار": "extractcode.sevenzip.Entry.has_illegal_path",
    "يكستراكتكود_فميماج_تشيك_لينوكس_كيرنيل_هل_ريدابل": "extractcode.vmimage.check_linux_kernel_is_readable",
    "يكستراكتكود_فميماج_جلب_كوماند": "extractcode.vmimage.get_command",
    "يكستراكتكود_فميماج_فم_يماج": "extractcode.vmimage.VmImage",
    "يكستراكتكود_فميماج_فم_يماج_شغّل_جويستفيش": "extractcode.vmimage.VmImage.run_guestfish",
    "يكستراكتكود_فميماج_فم_يماج_فروم_ملف": "extractcode.vmimage.VmImage.from_file",
    "يكستراكتكود_فميماج_فم_يماج_ليستفس": "extractcode.vmimage.VmImage.listfs",
    "يكستراكتكود_فميماج_فم_يماج_يكستراكت_قسّم": "extractcode.vmimage.VmImage.extract_partition",
    "يكستراكتكود_فميماج_فم_يماج_يكستراكت_يماج": "extractcode.vmimage.VmImage.extract_image",
    "يكستراكتكود_فميماج_يكستراكت": "extractcode.vmimage.extract",
    "يكستراكتكود_فميماج_يكستراكت_يماج_تاربال": "extractcode.vmimage.extract_image_tarball",
    "يكستراكتكود_كلي_برينت_اباوت": "extractcode.cli.print_about",
    "يكستراكتكود_كلي_برينت_ارتشيف_فورماتس": "extractcode.cli.print_archive_formats",
    "يكستراكتكود_كلي_برينت_فيرسيون": "extractcode.cli.print_version",
    "يكستراكتكود_كلي_جلب_ريلاتيف_مسار": "extractcode.cli.get_relative_path",
    "يكستراكتكود_كلي_يكستراكت_كوماند": "extractcode.cli.ExtractCommand",
    "يكستراكتكود_هل_يكستراكتيد": "extractcode.is_extracted",
    "يكستراكتكود_هل_يكستراكتيون_مسار": "extractcode.is_extraction_path",
    "يكستراكتكود_ونكومبريس_جلب_كومبريسيد_ملف_كونتينت": "extractcode.uncompress.get_compressed_file_content",
    "يكستراكتكود_ونكومبريس_ونكومبريس": "extractcode.uncompress.uncompress",
    "يكستراكتكود_ونكومبريس_ونكومبريس_بزيب_2": "extractcode.uncompress.uncompress_bzip2",
    "يكستراكتكود_ونكومبريس_ونكومبريس_جزيب": "extractcode.uncompress.uncompress_gzip",
    "يكستراكتكود_ونكومبريس_ونكومبريس_ملف": "extractcode.uncompress.uncompress_file",
    "يكستراكتكود_يكستراكت_خطأ": "extractcode.ExtractError",
    "يكستراكتكود_يكستراكت_خطأ_باسورد_بروتيكتيد": "extractcode.ExtractErrorPasswordProtected",
    "يكستراكتكود_يكستراكت_خطأ_فيليد_إلى_يكستراكت": "extractcode.ExtractErrorFailedToExtract",
    "يكستراكتكود_يكستراكت_وارنينج_تريلينج_جارباج": "extractcode.ExtractWarningTrailingGarbage",
    "يكستراكتكود_يكستراكت_وارنينج_ينكوريكت_ينتري": "extractcode.ExtractWarningIncorrectEntry",
}

EXTRACTCODE_CONSTS = {
    "يكستراكتكود_TRACE": "extractcode.TRACE",
    "يكستراكتكود_سيفينزيب_TRACE": "extractcode.sevenzip.TRACE",
    "يكستراكتكود_سيفينزيب_TRACE_DEEP": "extractcode.sevenzip.TRACE_DEEP",
    "يكستراكتكود_سيفينزيب_TRACE_ينتريس": "extractcode.sevenzip.TRACE_ENTRIES",
    "يكستراكتكود_سيفينزيب_ونكنون_ERROR": "extractcode.sevenzip.UNKNOWN_ERROR",
    "يكستراكتكود_سيفينزيب_يكستراكتكود_7ZIP_EXE": "extractcode.sevenzip.EXTRACTCODE_7ZIP_EXE",
    "يكستراكتكود_سيفينزيب_يكستراكتكود_7ZIP_PATH_ينفار": "extractcode.sevenzip.EXTRACTCODE_7ZIP_PATH_ENVVAR",
    "يكستراكتكود_فميماج_TRACE": "extractcode.vmimage.TRACE",
    "يكستراكتكود_فميماج_جويستفيش_NOT_FOUND": "extractcode.vmimage.GUESTFISH_NOT_FOUND",
    "يكستراكتكود_فميماج_جويستفيش_كيرنيل_NOT_ريدابل": "extractcode.vmimage.GUESTFISH_KERNEL_NOT_READABLE",
    "يكستراكتكود_فميماج_يكستراكتكود_جويستفيش_PATH_ينفار": "extractcode.vmimage.EXTRACTCODE_GUESTFISH_PATH_ENVVAR",
    "يكستراكتكود_ونكومبريس_DEBUG": "extractcode.uncompress.DEBUG",
    "يكستراكتكود_ونكومبريس_يكستراكت_سوفيكس": "extractcode.uncompress.EXTRACT_SUFFIX",
    "يكستراكتكود_يكستراكت_سوفيكس": "extractcode.EXTRACT_SUFFIX",
}

IMPORT_MODULES = ['extractcode', 'extractcode.api', 'extractcode.cli', 'extractcode.sevenzip', 'extractcode.uncompress', 'extractcode.vmimage']
IMPORT_CHECK = r"(?<![\w.])(?:extractcode)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXTRACTCODE_HELP = [
    "# extractcode - مكتبة extractcode للغة APL",
]

_EXTRACTCODE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _extractcode_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXTRACTCODE_CONSTS:
        return EXTRACTCODE_CONSTS[word]
    if word in EXTRACTCODE_FUNCS:
        return EXTRACTCODE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXTRACTCODE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXTRACTCODE_TOKEN.sub(_extractcode_replace, text)
