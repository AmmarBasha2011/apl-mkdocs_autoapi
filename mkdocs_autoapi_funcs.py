"""مولّد تلقائياً — مكتبة mkdocs_autoapi لـ APL.

مكتبة mkdocs_autoapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_autoapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_AUTOAPI_FUNCS = {
    "مكدوكس_اوتوبي_اوتوبي_أضف_اوتوبي_ناف_ينتري": "mkdocs_autoapi.autoapi.add_autoapi_nav_entry",
    "مكدوكس_اوتوبي_اوتوبي_إنشاء_دوكس": "mkdocs_autoapi.autoapi.create_docs",
    "مكدوكس_اوتوبي_اوتوبي_يدينتيفي_فيليس_إلى_دوكومينت": "mkdocs_autoapi.autoapi.identify_files_to_document",
    "مكدوكس_اوتوبي_بلوجين_اوتو_ابي_بلوجين": "mkdocs_autoapi.plugin.AutoApiPlugin",
    "مكدوكس_اوتوبي_بلوجين_اوتو_ابي_بلوجين_إعداد": "mkdocs_autoapi.plugin.AutoApiPluginConfig",
    "مكدوكس_اوتوبي_بلوجين_اوتو_ابي_بلوجين_عند_إعداد": "mkdocs_autoapi.plugin.AutoApiPlugin.on_config",
    "مكدوكس_اوتوبي_بلوجين_اوتو_ابي_بلوجين_عند_باج_كونتيكست": "mkdocs_autoapi.plugin.AutoApiPlugin.on_page_context",
    "مكدوكس_اوتوبي_بلوجين_اوتو_ابي_بلوجين_عند_باج_كونتينت": "mkdocs_autoapi.plugin.AutoApiPlugin.on_page_content",
    "مكدوكس_اوتوبي_بلوجين_اوتو_ابي_بلوجين_عند_فيليس": "mkdocs_autoapi.plugin.AutoApiPlugin.on_files",
    "مكدوكس_اوتوبي_بلوجين_اوتو_ابي_بلوجين_عند_ناف": "mkdocs_autoapi.plugin.AutoApiPlugin.on_nav",
    "مكدوكس_اوتوبي_بلوجين_اوتو_ابي_بلوجين_عند_ينف": "mkdocs_autoapi.plugin.AutoApiPlugin.on_env",
    "مكدوكس_اوتوبي_تسجيل_اوتو_ابي_لوجير": "mkdocs_autoapi.logging.AutoApiLogger",
    "مكدوكس_اوتوبي_تسجيل_اوتو_ابي_لوجير_بروسيس": "mkdocs_autoapi.logging.AutoApiLogger.process",
    "مكدوكس_اوتوبي_تسجيل_جلب_لوجير": "mkdocs_autoapi.logging.get_logger",
    "مكدوكس_اوتوبي_جينيرات_فيليس_ناف_ناف": "mkdocs_autoapi.generate_files.nav.Nav",
    "مكدوكس_اوتوبي_جينيرات_فيليس_ناف_ناف_بويلد_ليتيرات_ناف": "mkdocs_autoapi.generate_files.nav.Nav.build_literate_nav",
    "مكدوكس_اوتوبي_جينيرات_فيليس_ناف_ناف_عناصر": "mkdocs_autoapi.generate_files.nav.Nav.items",
    "مكدوكس_اوتوبي_جينيرات_فيليس_يديتور_فيليس_يديتور": "mkdocs_autoapi.generate_files.editor.FilesEditor",
    "مكدوكس_اوتوبي_جينيرات_فيليس_يديتور_فيليس_يديتور_افتح": "mkdocs_autoapi.generate_files.editor.FilesEditor.open",
    "مكدوكس_اوتوبي_جينيرات_فيليس_يديتور_فيليس_يديتور_ضبط_يديت_مسار": "mkdocs_autoapi.generate_files.editor.FilesEditor.set_edit_path",
    "مكدوكس_اوتوبي_جينيرات_فيليس_يديتور_فيليس_يديتور_كورينت": "mkdocs_autoapi.generate_files.editor.FilesEditor.current",
    "مكدوكس_اوتوبي_جينيرات_فيليس_يديتور_ملف_رتّب_مفتاح": "mkdocs_autoapi.generate_files.editor.file_sort_key",
    "مكدوكس_اوتوبي_سيكتيون_فهرس_ريوريت_تيمبلات_ريوريتينج_لودير": "mkdocs_autoapi.section_index.rewrite.TemplateRewritingLoader",
    "مكدوكس_اوتوبي_سيكتيون_فهرس_ريوريت_تيمبلات_ريوريتينج_لودير_جلب_ساورك": "mkdocs_autoapi.section_index.rewrite.TemplateRewritingLoader.get_source",
    "مكدوكس_اوتوبي_سيكتيون_فهرس_سيكتيون_باج_سيكتيون_باج": "mkdocs_autoapi.section_index.section_page.SectionPage",
    "مكدوكس_اوتوبي_ليتيرات_ناف_بارسير_ديريكتوري_ويلدكارد": "mkdocs_autoapi.literate_nav.parser.DirectoryWildcard",
    "مكدوكس_اوتوبي_ليتيرات_ناف_بارسير_ليتيرات_ناف_بارس_خطأ": "mkdocs_autoapi.literate_nav.parser.LiterateNavParseError",
    "مكدوكس_اوتوبي_ليتيرات_ناف_بارسير_ناف_بارسير": "mkdocs_autoapi.literate_nav.parser.NavParser",
    "مكدوكس_اوتوبي_ليتيرات_ناف_بارسير_ناف_بارسير_ريسولف_يامل_ناف": "mkdocs_autoapi.literate_nav.parser.NavParser.resolve_yaml_nav",
    "مكدوكس_اوتوبي_ليتيرات_ناف_بارسير_ناف_بارسير_ماركدون_إلى_ناف": "mkdocs_autoapi.literate_nav.parser.NavParser.markdown_to_nav",
    "مكدوكس_اوتوبي_ليتيرات_ناف_بارسير_ويلدكارد": "mkdocs_autoapi.literate_nav.parser.Wildcard",
    "مكدوكس_اوتوبي_ليتيرات_ناف_جلوبير_مك_دوكس_جلوبير": "mkdocs_autoapi.literate_nav.globber.MkDocsGlobber",
    "مكدوكس_اوتوبي_ليتيرات_ناف_جلوبير_مك_دوكس_جلوبير_جد_فهرس": "mkdocs_autoapi.literate_nav.globber.MkDocsGlobber.find_index",
    "مكدوكس_اوتوبي_ليتيرات_ناف_جلوبير_مك_دوكس_جلوبير_جلوب": "mkdocs_autoapi.literate_nav.globber.MkDocsGlobber.glob",
    "مكدوكس_اوتوبي_ليتيرات_ناف_جلوبير_مك_دوكس_جلوبير_يسدير": "mkdocs_autoapi.literate_nav.globber.MkDocsGlobber.isdir",
    "مكدوكس_اوتوبي_ليتيرات_ناف_ريسولف_ريسولف_ديريكتوريس_ين_ناف": "mkdocs_autoapi.literate_nav.resolve.resolve_directories_in_nav",
    "مكدوكس_اوتوبي_ليتيرات_ناف_يكسيبتيونس_ليتيرات_ناف_خطأ": "mkdocs_autoapi.literate_nav.exceptions.LiterateNavError",
}

MKDOCS_AUTOAPI_CONSTS = {
}

IMPORT_MODULES = ['mkdocs_autoapi', 'mkdocs_autoapi.autoapi', 'mkdocs_autoapi.generate_files.editor', 'mkdocs_autoapi.generate_files.nav', 'mkdocs_autoapi.literate_nav.exceptions', 'mkdocs_autoapi.literate_nav.globber', 'mkdocs_autoapi.literate_nav.parser', 'mkdocs_autoapi.literate_nav.resolve', 'mkdocs_autoapi.logging', 'mkdocs_autoapi.plugin', 'mkdocs_autoapi.section_index.rewrite', 'mkdocs_autoapi.section_index.section_page']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_autoapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_AUTOAPI_HELP = [
    "# mkdocs_autoapi - مكتبة mkdocs_autoapi للغة APL",
]

_MKDOCS_AUTOAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_autoapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_AUTOAPI_CONSTS:
        return MKDOCS_AUTOAPI_CONSTS[word]
    if word in MKDOCS_AUTOAPI_FUNCS:
        return MKDOCS_AUTOAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_AUTOAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_AUTOAPI_TOKEN.sub(_mkdocs_autoapi_replace, text)
