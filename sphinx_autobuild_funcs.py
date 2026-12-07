"""مولّد تلقائياً — مكتبة sphinx_autobuild لـ APL.

مكتبة sphinx_autobuild للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinx_autobuild، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_AUTOBUILD_FUNCS = {
    "سفينكس_اوتوبويلد_بويلد_بويلدير": "sphinx_autobuild.build.Builder",
    "سفينكس_اوتوبويلد_سيرفير_ريبويلد_سيرفير": "sphinx_autobuild.server.RebuildServer",
    "سفينكس_اوتوبويلد_سيرفير_ريبويلد_سيرفير_انتظار_كلينت_ديسكونيكت": "sphinx_autobuild.server.RebuildServer.wait_client_disconnect",
    "سفينكس_اوتوبويلد_سيرفير_ريبويلد_سيرفير_ليفيسبان": "sphinx_autobuild.server.RebuildServer.lifespan",
    "سفينكس_اوتوبويلد_سيرفير_ريبويلد_سيرفير_مين": "sphinx_autobuild.server.RebuildServer.main",
    "سفينكس_اوتوبويلد_سيرفير_ريبويلد_سيرفير_واتش": "sphinx_autobuild.server.RebuildServer.watch",
    "سفينكس_اوتوبويلد_سيرفير_ريبويلد_سيرفير_واتش_ريلودس": "sphinx_autobuild.server.RebuildServer.watch_reloads",
    "سفينكس_اوتوبويلد_صفّي_يجنور_صفّي": "sphinx_autobuild.filter.IgnoreFilter",
    "سفينكس_اوتوبويلد_ميدليوار_جافاسكريبت_ينجيكتور_ميدليوار": "sphinx_autobuild.middleware.JavascriptInjectorMiddleware",
    "سفينكس_اوتوبويلد_ميدليوار_ويب_سوكيت_سكريبت": "sphinx_autobuild.middleware.web_socket_script",
    "سفينكس_اوتوبويلد_وتيلس_افتح_بروسير": "sphinx_autobuild.utils.open_browser",
    "سفينكس_اوتوبويلد_وتيلس_جد_فري_بورت": "sphinx_autobuild.utils.find_free_port",
    "سفينكس_اوتوبويلد_وتيلس_شو_كوماند": "sphinx_autobuild.utils.show_command",
    "سفينكس_اوتوبويلد_وتيلس_شو_ميساج": "sphinx_autobuild.utils.show_message",
}

SPHINX_AUTOBUILD_CONSTS = {
    "سفينكس_اوتوبويلد_سيرفير_TYPE_تشيكينج": "sphinx_autobuild.server.TYPE_CHECKING",
    "سفينكس_اوتوبويلد_ميدليوار_TYPE_تشيكينج": "sphinx_autobuild.middleware.TYPE_CHECKING",
}

IMPORT_MODULES = ['sphinx_autobuild', 'sphinx_autobuild.build', 'sphinx_autobuild.filter', 'sphinx_autobuild.middleware', 'sphinx_autobuild.server', 'sphinx_autobuild.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sphinx_autobuild)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_AUTOBUILD_HELP = [
    "# sphinx_autobuild - مكتبة sphinx_autobuild للغة APL",
]

_SPHINX_AUTOBUILD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_autobuild_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_AUTOBUILD_CONSTS:
        return SPHINX_AUTOBUILD_CONSTS[word]
    if word in SPHINX_AUTOBUILD_FUNCS:
        return SPHINX_AUTOBUILD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_AUTOBUILD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_AUTOBUILD_TOKEN.sub(_sphinx_autobuild_replace, text)
