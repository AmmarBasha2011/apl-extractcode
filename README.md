# مكتبة extractcode للغة APL

مكتبة extractcode للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `extractcode`.

## التثبيت

```
عمار مكتبة تحميل extractcode
```

أو من داخل مشروعك:

```apl
استورد extractcode
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `extractcode`، فلازم تكون متسطبة:

```
pip install extractcode
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 51، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكستراكتكود_ابي_يكستراكت_ارتشيف` | `extractcode.api.extract_archive` | دالة |
| `يكستراكتكود_ابي_يكستراكت_ارتشيفيس` | `extractcode.api.extract_archives` | دالة |
| `يكستراكتكود_احذف_ارتشيف_سوفيكس` | `extractcode.remove_archive_suffix` | دالة |
| `يكستراكتكود_احذف_باكسلاشيس_اند_دوتدوتس` | `extractcode.remove_backslashes_and_dotdots` | دالة |
| `يكستراكتكود_جديد_اسم` | `extractcode.new_name` | دالة |
| `يكستراكتكود_جلب_يكستراكتيون_مسار` | `extractcode.get_extraction_path` | دالة |
| `يكستراكتكود_سيفينزيب_بارس_7_ز_ليستينج` | `extractcode.sevenzip.parse_7z_listing` | دالة |
| `يكستراكتكود_سيفينزيب_بويلد_7_ز_يكستراكت_كوماند` | `extractcode.sevenzip.build_7z_extract_command` | دالة |
| `يكستراكتكود_سيفينزيب_جلب_7_ز_وارنينجس` | `extractcode.sevenzip.get_7z_warnings` | دالة |
| `يكستراكتكود_سيفينزيب_جلب_7_ز_يرورس` | `extractcode.sevenzip.get_7z_errors` | دالة |
| `يكستراكتكود_سيفينزيب_جلب_كوماند_لوكاتيون` | `extractcode.sevenzip.get_command_location` | دالة |
| `يكستراكتكود_سيفينزيب_قائمة_يكستراكتيد_7_ز_فيليس` | `extractcode.sevenzip.list_extracted_7z_files` | دالة |
| `يكستراكتكود_سيفينزيب_قائمة_ينتريس` | `extractcode.sevenzip.list_entries` | دالة |
| `يكستراكتكود_سيفينزيب_كونفيرت_وارنينجس_إلى_قائمة` | `extractcode.sevenzip.convert_warnings_to_list` | دالة |
| `يكستراكتكود_سيفينزيب_هل_رار` | `extractcode.sevenzip.is_rar` | دالة |
| `يكستراكتكود_سيفينزيب_يكستراكت` | `extractcode.sevenzip.extract` | دالة |
| `يكستراكتكود_سيفينزيب_يكستراكت_كل_فيليس_عند_ونك` | `extractcode.sevenzip.extract_all_files_at_once` | دالة |
| `يكستراكتكود_سيفينزيب_يكستراكت_ملف_حسب_ملف` | `extractcode.sevenzip.extract_file_by_file` | دالة |
| `يكستراكتكود_سيفينزيب_ينتري` | `extractcode.sevenzip.Entry` | دالة |
| `يكستراكتكود_سيفينزيب_ينتري_إلى_قاموس` | `extractcode.sevenzip.Entry.to_dict` | دالة |
| `يكستراكتكود_سيفينزيب_ينتري_فروم_قاموس` | `extractcode.sevenzip.Entry.from_dict` | دالة |
| `يكستراكتكود_سيفينزيب_ينتري_هل_ريلاتيف_مسار` | `extractcode.sevenzip.Entry.is_relative_path` | دالة |
| `يكستراكتكود_سيفينزيب_ينتري_هل_يمبتي` | `extractcode.sevenzip.Entry.is_empty` | دالة |
| `يكستراكتكود_سيفينزيب_ينتري_يملك_يليجال_مسار` | `extractcode.sevenzip.Entry.has_illegal_path` | دالة |
| `يكستراكتكود_فميماج_تشيك_لينوكس_كيرنيل_هل_ريدابل` | `extractcode.vmimage.check_linux_kernel_is_readable` | دالة |
| `يكستراكتكود_فميماج_جلب_كوماند` | `extractcode.vmimage.get_command` | دالة |
| `يكستراكتكود_فميماج_فم_يماج` | `extractcode.vmimage.VmImage` | دالة |
| `يكستراكتكود_فميماج_فم_يماج_شغّل_جويستفيش` | `extractcode.vmimage.VmImage.run_guestfish` | دالة |
| `يكستراكتكود_فميماج_فم_يماج_فروم_ملف` | `extractcode.vmimage.VmImage.from_file` | دالة |
| `يكستراكتكود_فميماج_فم_يماج_ليستفس` | `extractcode.vmimage.VmImage.listfs` | دالة |
| `يكستراكتكود_فميماج_فم_يماج_يكستراكت_قسّم` | `extractcode.vmimage.VmImage.extract_partition` | دالة |
| `يكستراكتكود_فميماج_فم_يماج_يكستراكت_يماج` | `extractcode.vmimage.VmImage.extract_image` | دالة |
| `يكستراكتكود_فميماج_يكستراكت` | `extractcode.vmimage.extract` | دالة |
| `يكستراكتكود_فميماج_يكستراكت_يماج_تاربال` | `extractcode.vmimage.extract_image_tarball` | دالة |
| `يكستراكتكود_كلي_برينت_اباوت` | `extractcode.cli.print_about` | دالة |
| `يكستراكتكود_كلي_برينت_ارتشيف_فورماتس` | `extractcode.cli.print_archive_formats` | دالة |
| `يكستراكتكود_كلي_برينت_فيرسيون` | `extractcode.cli.print_version` | دالة |
| `يكستراكتكود_كلي_جلب_ريلاتيف_مسار` | `extractcode.cli.get_relative_path` | دالة |
| `يكستراكتكود_كلي_يكستراكت_كوماند` | `extractcode.cli.ExtractCommand` | دالة |
| `يكستراكتكود_هل_يكستراكتيد` | `extractcode.is_extracted` | دالة |
| `يكستراكتكود_هل_يكستراكتيون_مسار` | `extractcode.is_extraction_path` | دالة |
| `يكستراكتكود_ونكومبريس_جلب_كومبريسيد_ملف_كونتينت` | `extractcode.uncompress.get_compressed_file_content` | دالة |
| `يكستراكتكود_ونكومبريس_ونكومبريس` | `extractcode.uncompress.uncompress` | دالة |
| `يكستراكتكود_ونكومبريس_ونكومبريس_بزيب_2` | `extractcode.uncompress.uncompress_bzip2` | دالة |
| `يكستراكتكود_ونكومبريس_ونكومبريس_جزيب` | `extractcode.uncompress.uncompress_gzip` | دالة |
| `يكستراكتكود_ونكومبريس_ونكومبريس_ملف` | `extractcode.uncompress.uncompress_file` | دالة |
| `يكستراكتكود_يكستراكت_خطأ` | `extractcode.ExtractError` | دالة |
| `يكستراكتكود_يكستراكت_خطأ_باسورد_بروتيكتيد` | `extractcode.ExtractErrorPasswordProtected` | دالة |
| `يكستراكتكود_يكستراكت_خطأ_فيليد_إلى_يكستراكت` | `extractcode.ExtractErrorFailedToExtract` | دالة |
| `يكستراكتكود_يكستراكت_وارنينج_تريلينج_جارباج` | `extractcode.ExtractWarningTrailingGarbage` | دالة |
| `يكستراكتكود_يكستراكت_وارنينج_ينكوريكت_ينتري` | `extractcode.ExtractWarningIncorrectEntry` | دالة |
| `يكستراكتكود_TRACE` | `extractcode.TRACE` | ثابت |
| `يكستراكتكود_سيفينزيب_TRACE` | `extractcode.sevenzip.TRACE` | ثابت |
| `يكستراكتكود_سيفينزيب_TRACE_DEEP` | `extractcode.sevenzip.TRACE_DEEP` | ثابت |
| `يكستراكتكود_سيفينزيب_TRACE_ينتريس` | `extractcode.sevenzip.TRACE_ENTRIES` | ثابت |
| `يكستراكتكود_سيفينزيب_ونكنون_ERROR` | `extractcode.sevenzip.UNKNOWN_ERROR` | ثابت |
| `يكستراكتكود_سيفينزيب_يكستراكتكود_7ZIP_EXE` | `extractcode.sevenzip.EXTRACTCODE_7ZIP_EXE` | ثابت |
| `يكستراكتكود_سيفينزيب_يكستراكتكود_7ZIP_PATH_ينفار` | `extractcode.sevenzip.EXTRACTCODE_7ZIP_PATH_ENVVAR` | ثابت |
| `يكستراكتكود_فميماج_TRACE` | `extractcode.vmimage.TRACE` | ثابت |
| `يكستراكتكود_فميماج_جويستفيش_NOT_FOUND` | `extractcode.vmimage.GUESTFISH_NOT_FOUND` | ثابت |
| `يكستراكتكود_فميماج_جويستفيش_كيرنيل_NOT_ريدابل` | `extractcode.vmimage.GUESTFISH_KERNEL_NOT_READABLE` | ثابت |
| `يكستراكتكود_فميماج_يكستراكتكود_جويستفيش_PATH_ينفار` | `extractcode.vmimage.EXTRACTCODE_GUESTFISH_PATH_ENVVAR` | ثابت |
| `يكستراكتكود_ونكومبريس_DEBUG` | `extractcode.uncompress.DEBUG` | ثابت |
| `يكستراكتكود_ونكومبريس_يكستراكت_سوفيكس` | `extractcode.uncompress.EXTRACT_SUFFIX` | ثابت |
| `يكستراكتكود_يكستراكت_سوفيكس` | `extractcode.EXTRACT_SUFFIX` | ثابت |
