Last updated: 2026-12-11

# مكتبة cocommit للغة APL

مكتبة cocommit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cocommit`.

## التثبيت

```
عمار مكتبة تحميل cocommit
```

أو من داخل مشروعك:

```apl
استورد cocommit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cocommit`، فلازم تكون متسطبة:

```
pip install cocommit
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 37، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوكوميت_بارسير_ريسبونس_وتيلس_جلب_سوماري` | `cocommit.parser.response_utils.get_summary` | دالة |
| `كوكوميت_بارسير_ريسبونس_وتيلس_جلب_قائمة` | `cocommit.parser.response_utils.get_list` | دالة |
| `كوكوميت_بارسير_ريسبونس_وتيلس_جلب_قائمة_من_ريكومينداتيونس` | `cocommit.parser.response_utils.get_list_of_recommendations` | دالة |
| `كوكوميت_بارسير_ريسبونس_وتيلس_جلب_قائمة_من_سترينجثس` | `cocommit.parser.response_utils.get_list_of_strengths` | دالة |
| `كوكوميت_بارسير_ريسبونس_وتيلس_جلب_قائمة_من_يمبروفيمينتس` | `cocommit.parser.response_utils.get_list_of_improvements` | دالة |
| `كوكوميت_بارسير_ريسبونس_وتيلس_جلب_نص` | `cocommit.parser.response_utils.get_text` | دالة |
| `كوكوميت_بارسير_ريسبونس_وتيلس_جلب_وبداتيد_كوميت_ميساج` | `cocommit.parser.response_utils.get_updated_commit_message` | دالة |
| `كوكوميت_بارسير_لم_ريبلي_LLM_ريبلي` | `cocommit.parser.llm_reply.LLMReply` | دالة |
| `كوكوميت_بارسير_لم_ريبلي_LLM_ريبلي_بويلدير` | `cocommit.parser.llm_reply.LLMReplyBuilder` | دالة |
| `كوكوميت_بارسير_لم_ريبلي_LLM_ريبلي_بويلدير_بويلد` | `cocommit.parser.llm_reply.LLMReplyBuilder.build` | دالة |
| `كوكوميت_بارسير_لم_ريبلي_LLM_ريبلي_بويلدير_ويث_لم_ريبلي_اس_نص` | `cocommit.parser.llm_reply.LLMReplyBuilder.with_llm_reply_as_text` | دالة |
| `كوكوميت_بارسير_لم_ريبلي_LLM_ريبلي_جلب` | `cocommit.parser.llm_reply.LLMReply.get` | دالة |
| `كوكوميت_برومبت_وتيلس_جلب_لم_برومبت` | `cocommit.prompt_utils.get_llm_prompt` | دالة |
| `كوكوميت_برومبت_وتيلس_حمّل_تيمبلات` | `cocommit.prompt_utils.load_template` | دالة |
| `كوكوميت_جيت_وتيلس_جلب_آخر_كوميت_ميساج` | `cocommit.git_utils.get_last_commit_message` | دالة |
| `كوكوميت_جيت_وتيلس_جلب_اميند_آخر_كوميت_ميساج` | `cocommit.git_utils.get_amend_last_commit_message` | دالة |
| `كوكوميت_جيت_وتيلس_هل_جيت_ريبو` | `cocommit.git_utils.is_git_repo` | دالة |
| `كوكوميت_دوجس_فس_كاتس_جينيرات_اسي_بيت` | `cocommit.dogs_vs_cats.generate_ascii_pet` | دالة |
| `كوكوميت_شورتكوتس_جلب_شورتكوت` | `cocommit.shortcuts.get_shortcut` | دالة |
| `كوكوميت_كلي_وي_اسك_يف_دو_اميند` | `cocommit.cli_ui.ask_if_do_amend` | دالة |
| `كوكوميت_كلي_وي_باد_لم_ريسبونس` | `cocommit.cli_ui.bad_llm_response` | دالة |
| `كوكوميت_كلي_وي_برينت_لم_برومبت` | `cocommit.cli_ui.print_llm_prompt` | دالة |
| `كوكوميت_كلي_وي_برينت_لم_ريبلي` | `cocommit.cli_ui.print_llm_reply` | دالة |
| `كوكوميت_كلي_وي_برينت_نتيجة` | `cocommit.cli_ui.print_result` | دالة |
| `كوكوميت_كلي_وي_تيميد_لم_استدعاء` | `cocommit.cli_ui.timed_llm_call` | دالة |
| `كوكوميت_كلي_وي_جلب_ديناميك_خيارات` | `cocommit.cli_ui.get_dynamic_options` | دالة |
| `كوكوميت_كلي_وي_سيليكتيد_شورتكوت` | `cocommit.cli_ui.selected_shortcut` | دالة |
| `كوكوميت_كلي_وي_شو_شورتكوتس` | `cocommit.cli_ui.show_shortcuts` | دالة |
| `كوكوميت_كلي_وي_كونفيرم_اميند` | `cocommit.cli_ui.confirm_amend` | دالة |
| `كوكوميت_كلي_وي_نو_سوتش_شورتكوت` | `cocommit.cli_ui.no_such_shortcut` | دالة |
| `كوكوميت_كلي_وي_نو_موديل_باراميتيرس` | `cocommit.cli_ui.no_model_parameters` | دالة |
| `كوكوميت_كلي_وي_نوت_ا_جيت_ريبو` | `cocommit.cli_ui.not_a_git_repo` | دالة |
| `كوكوميت_كوكوميت_جلب_لم_ريبلي` | `cocommit.cocommit.get_llm_reply` | دالة |
| `كوكوميت_كوكوميت_جلب_لم_كالينج_خيارات` | `cocommit.cocommit.get_llm_calling_options` | دالة |
| `كوكوميت_كوميت_اميند_اسك_اند_اميند` | `cocommit.commit_amend.ask_and_amend` | دالة |
| `كوكوميت_لم_كالير_استدعاء_لم` | `cocommit.llm_caller.call_llm` | دالة |
| `كوكوميت_لم_كالير_لوكس_ليك_جود_لم_ريسبونس` | `cocommit.llm_caller.looks_like_good_llm_response` | دالة |
