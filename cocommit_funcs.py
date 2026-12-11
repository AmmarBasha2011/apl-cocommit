"""مولّد تلقائياً — مكتبة cocommit لـ APL.

مكتبة cocommit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cocommit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COCOMMIT_FUNCS = {
    "كوكوميت_بارسير_ريسبونس_وتيلس_جلب_سوماري": "cocommit.parser.response_utils.get_summary",
    "كوكوميت_بارسير_ريسبونس_وتيلس_جلب_قائمة": "cocommit.parser.response_utils.get_list",
    "كوكوميت_بارسير_ريسبونس_وتيلس_جلب_قائمة_من_ريكومينداتيونس": "cocommit.parser.response_utils.get_list_of_recommendations",
    "كوكوميت_بارسير_ريسبونس_وتيلس_جلب_قائمة_من_سترينجثس": "cocommit.parser.response_utils.get_list_of_strengths",
    "كوكوميت_بارسير_ريسبونس_وتيلس_جلب_قائمة_من_يمبروفيمينتس": "cocommit.parser.response_utils.get_list_of_improvements",
    "كوكوميت_بارسير_ريسبونس_وتيلس_جلب_نص": "cocommit.parser.response_utils.get_text",
    "كوكوميت_بارسير_ريسبونس_وتيلس_جلب_وبداتيد_كوميت_ميساج": "cocommit.parser.response_utils.get_updated_commit_message",
    "كوكوميت_بارسير_لم_ريبلي_LLM_ريبلي": "cocommit.parser.llm_reply.LLMReply",
    "كوكوميت_بارسير_لم_ريبلي_LLM_ريبلي_بويلدير": "cocommit.parser.llm_reply.LLMReplyBuilder",
    "كوكوميت_بارسير_لم_ريبلي_LLM_ريبلي_بويلدير_بويلد": "cocommit.parser.llm_reply.LLMReplyBuilder.build",
    "كوكوميت_بارسير_لم_ريبلي_LLM_ريبلي_بويلدير_ويث_لم_ريبلي_اس_نص": "cocommit.parser.llm_reply.LLMReplyBuilder.with_llm_reply_as_text",
    "كوكوميت_بارسير_لم_ريبلي_LLM_ريبلي_جلب": "cocommit.parser.llm_reply.LLMReply.get",
    "كوكوميت_برومبت_وتيلس_جلب_لم_برومبت": "cocommit.prompt_utils.get_llm_prompt",
    "كوكوميت_برومبت_وتيلس_حمّل_تيمبلات": "cocommit.prompt_utils.load_template",
    "كوكوميت_جيت_وتيلس_جلب_آخر_كوميت_ميساج": "cocommit.git_utils.get_last_commit_message",
    "كوكوميت_جيت_وتيلس_جلب_اميند_آخر_كوميت_ميساج": "cocommit.git_utils.get_amend_last_commit_message",
    "كوكوميت_جيت_وتيلس_هل_جيت_ريبو": "cocommit.git_utils.is_git_repo",
    "كوكوميت_دوجس_فس_كاتس_جينيرات_اسي_بيت": "cocommit.dogs_vs_cats.generate_ascii_pet",
    "كوكوميت_شورتكوتس_جلب_شورتكوت": "cocommit.shortcuts.get_shortcut",
    "كوكوميت_كلي_وي_اسك_يف_دو_اميند": "cocommit.cli_ui.ask_if_do_amend",
    "كوكوميت_كلي_وي_باد_لم_ريسبونس": "cocommit.cli_ui.bad_llm_response",
    "كوكوميت_كلي_وي_برينت_لم_برومبت": "cocommit.cli_ui.print_llm_prompt",
    "كوكوميت_كلي_وي_برينت_لم_ريبلي": "cocommit.cli_ui.print_llm_reply",
    "كوكوميت_كلي_وي_برينت_نتيجة": "cocommit.cli_ui.print_result",
    "كوكوميت_كلي_وي_تيميد_لم_استدعاء": "cocommit.cli_ui.timed_llm_call",
    "كوكوميت_كلي_وي_جلب_ديناميك_خيارات": "cocommit.cli_ui.get_dynamic_options",
    "كوكوميت_كلي_وي_سيليكتيد_شورتكوت": "cocommit.cli_ui.selected_shortcut",
    "كوكوميت_كلي_وي_شو_شورتكوتس": "cocommit.cli_ui.show_shortcuts",
    "كوكوميت_كلي_وي_كونفيرم_اميند": "cocommit.cli_ui.confirm_amend",
    "كوكوميت_كلي_وي_نو_سوتش_شورتكوت": "cocommit.cli_ui.no_such_shortcut",
    "كوكوميت_كلي_وي_نو_موديل_باراميتيرس": "cocommit.cli_ui.no_model_parameters",
    "كوكوميت_كلي_وي_نوت_ا_جيت_ريبو": "cocommit.cli_ui.not_a_git_repo",
    "كوكوميت_كوكوميت_جلب_لم_ريبلي": "cocommit.cocommit.get_llm_reply",
    "كوكوميت_كوكوميت_جلب_لم_كالينج_خيارات": "cocommit.cocommit.get_llm_calling_options",
    "كوكوميت_كوميت_اميند_اسك_اند_اميند": "cocommit.commit_amend.ask_and_amend",
    "كوكوميت_لم_كالير_استدعاء_لم": "cocommit.llm_caller.call_llm",
    "كوكوميت_لم_كالير_لوكس_ليك_جود_لم_ريسبونس": "cocommit.llm_caller.looks_like_good_llm_response",
}

COCOMMIT_CONSTS = {
}

IMPORT_MODULES = ['cocommit', 'cocommit.cli_ui', 'cocommit.cocommit', 'cocommit.commit_amend', 'cocommit.dogs_vs_cats', 'cocommit.git_utils', 'cocommit.llm_caller', 'cocommit.parser.llm_reply', 'cocommit.parser.response_utils', 'cocommit.prompt_utils', 'cocommit.shortcuts']
IMPORT_CHECK = r"(?<![\w.])(?:cocommit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COCOMMIT_HELP = [
    "# cocommit - مكتبة cocommit للغة APL",
]

_COCOMMIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cocommit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COCOMMIT_CONSTS:
        return COCOMMIT_CONSTS[word]
    if word in COCOMMIT_FUNCS:
        return COCOMMIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COCOMMIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COCOMMIT_TOKEN.sub(_cocommit_replace, text)
