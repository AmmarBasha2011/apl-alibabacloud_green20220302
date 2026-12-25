"""مولّد تلقائياً — مكتبة alibabacloud_green20220302 لـ APL.

مكتبة alibabacloud_green20220302 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية alibabacloud_green20220302، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALIBABACLOUD_GREEN20220302_FUNCS = {
    "مكتبة_كلينت_كلينت": "alibabacloud_green20220302.client.Client",
    "مكتبة_كلينت_كلينت_جلب_يندبوينت": "alibabacloud_green20220302.client.Client.get_endpoint",
    "مكتبة_كلينت_كلينت_ديسكريب_ملف_موديراتيون_نتيجة": "alibabacloud_green20220302.client.Client.describe_file_moderation_result",
    "مكتبة_كلينت_كلينت_ديسكريب_ملف_موديراتيون_نتيجة_اسينك": "alibabacloud_green20220302.client.Client.describe_file_moderation_result_async",
    "مكتبة_كلينت_كلينت_ديسكريب_ملف_موديراتيون_نتيجة_ويث_خيارات": "alibabacloud_green20220302.client.Client.describe_file_moderation_result_with_options",
    "مكتبة_كلينت_كلينت_ديسكريب_ملف_موديراتيون_نتيجة_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.describe_file_moderation_result_with_options_async",
    "مكتبة_كلينت_كلينت_ديسكريب_مولتيمودال_موديراتيون_نتيجة": "alibabacloud_green20220302.client.Client.describe_multimodal_moderation_result",
    "مكتبة_كلينت_كلينت_ديسكريب_مولتيمودال_موديراتيون_نتيجة_اسينك": "alibabacloud_green20220302.client.Client.describe_multimodal_moderation_result_async",
    "مكتبة_كلينت_كلينت_ديسكريب_مولتيمودال_موديراتيون_نتيجة_ويث_خيارات": "alibabacloud_green20220302.client.Client.describe_multimodal_moderation_result_with_options",
    "مكتبة_كلينت_كلينت_ديسكريب_مولتيمودال_موديراتيون_نتيجة_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.describe_multimodal_moderation_result_with_options_async",
    "مكتبة_كلينت_كلينت_ديسكريب_وبلود_توكين": "alibabacloud_green20220302.client.Client.describe_upload_token",
    "مكتبة_كلينت_كلينت_ديسكريب_وبلود_توكين_اسينك": "alibabacloud_green20220302.client.Client.describe_upload_token_async",
    "مكتبة_كلينت_كلينت_ديسكريب_وبلود_توكين_ويث_خيارات": "alibabacloud_green20220302.client.Client.describe_upload_token_with_options",
    "مكتبة_كلينت_كلينت_ديسكريب_وبلود_توكين_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.describe_upload_token_with_options_async",
    "مكتبة_كلينت_كلينت_ديسكريب_ورل_موديراتيون_نتيجة": "alibabacloud_green20220302.client.Client.describe_url_moderation_result",
    "مكتبة_كلينت_كلينت_ديسكريب_ورل_موديراتيون_نتيجة_اسينك": "alibabacloud_green20220302.client.Client.describe_url_moderation_result_async",
    "مكتبة_كلينت_كلينت_ديسكريب_ورل_موديراتيون_نتيجة_ويث_خيارات": "alibabacloud_green20220302.client.Client.describe_url_moderation_result_with_options",
    "مكتبة_كلينت_كلينت_ديسكريب_ورل_موديراتيون_نتيجة_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.describe_url_moderation_result_with_options_async",
    "مكتبة_كلينت_كلينت_ديسكريب_يماج_موديراتيون_نتيجة": "alibabacloud_green20220302.client.Client.describe_image_moderation_result",
    "مكتبة_كلينت_كلينت_ديسكريب_يماج_موديراتيون_نتيجة_اسينك": "alibabacloud_green20220302.client.Client.describe_image_moderation_result_async",
    "مكتبة_كلينت_كلينت_ديسكريب_يماج_موديراتيون_نتيجة_ويث_خيارات": "alibabacloud_green20220302.client.Client.describe_image_moderation_result_with_options",
    "مكتبة_كلينت_كلينت_ديسكريب_يماج_موديراتيون_نتيجة_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.describe_image_moderation_result_with_options_async",
    "مكتبة_كلينت_كلينت_ديسكريب_يماج_نتيجة_يكست": "alibabacloud_green20220302.client.Client.describe_image_result_ext",
    "مكتبة_كلينت_كلينت_ديسكريب_يماج_نتيجة_يكست_اسينك": "alibabacloud_green20220302.client.Client.describe_image_result_ext_async",
    "مكتبة_كلينت_كلينت_ديسكريب_يماج_نتيجة_يكست_ويث_خيارات": "alibabacloud_green20220302.client.Client.describe_image_result_ext_with_options",
    "مكتبة_كلينت_كلينت_ديسكريب_يماج_نتيجة_يكست_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.describe_image_result_ext_with_options_async",
    "مكتبة_كلينت_كلينت_فويك_موديراتيون": "alibabacloud_green20220302.client.Client.voice_moderation",
    "مكتبة_كلينت_كلينت_فويك_موديراتيون_اسينك": "alibabacloud_green20220302.client.Client.voice_moderation_async",
    "مكتبة_كلينت_كلينت_فويك_موديراتيون_كانسيل": "alibabacloud_green20220302.client.Client.voice_moderation_cancel",
    "مكتبة_كلينت_كلينت_فويك_موديراتيون_كانسيل_اسينك": "alibabacloud_green20220302.client.Client.voice_moderation_cancel_async",
    "مكتبة_كلينت_كلينت_فويك_موديراتيون_كانسيل_ويث_خيارات": "alibabacloud_green20220302.client.Client.voice_moderation_cancel_with_options",
    "مكتبة_كلينت_كلينت_فويك_موديراتيون_كانسيل_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.voice_moderation_cancel_with_options_async",
    "مكتبة_كلينت_كلينت_فويك_موديراتيون_نتيجة": "alibabacloud_green20220302.client.Client.voice_moderation_result",
    "مكتبة_كلينت_كلينت_فويك_موديراتيون_نتيجة_اسينك": "alibabacloud_green20220302.client.Client.voice_moderation_result_async",
    "مكتبة_كلينت_كلينت_فويك_موديراتيون_نتيجة_ويث_خيارات": "alibabacloud_green20220302.client.Client.voice_moderation_result_with_options",
    "مكتبة_كلينت_كلينت_فويك_موديراتيون_نتيجة_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.voice_moderation_result_with_options_async",
    "مكتبة_كلينت_كلينت_فويك_موديراتيون_ويث_خيارات": "alibabacloud_green20220302.client.Client.voice_moderation_with_options",
    "مكتبة_كلينت_كلينت_فويك_موديراتيون_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.voice_moderation_with_options_async",
    "مكتبة_كلينت_كلينت_فيديو_موديراتيون": "alibabacloud_green20220302.client.Client.video_moderation",
    "مكتبة_كلينت_كلينت_فيديو_موديراتيون_اسينك": "alibabacloud_green20220302.client.Client.video_moderation_async",
    "مكتبة_كلينت_كلينت_فيديو_موديراتيون_كانسيل": "alibabacloud_green20220302.client.Client.video_moderation_cancel",
    "مكتبة_كلينت_كلينت_فيديو_موديراتيون_كانسيل_اسينك": "alibabacloud_green20220302.client.Client.video_moderation_cancel_async",
    "مكتبة_كلينت_كلينت_فيديو_موديراتيون_كانسيل_ويث_خيارات": "alibabacloud_green20220302.client.Client.video_moderation_cancel_with_options",
    "مكتبة_كلينت_كلينت_فيديو_موديراتيون_كانسيل_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.video_moderation_cancel_with_options_async",
    "مكتبة_كلينت_كلينت_فيديو_موديراتيون_نتيجة": "alibabacloud_green20220302.client.Client.video_moderation_result",
    "مكتبة_كلينت_كلينت_فيديو_موديراتيون_نتيجة_اسينك": "alibabacloud_green20220302.client.Client.video_moderation_result_async",
    "مكتبة_كلينت_كلينت_فيديو_موديراتيون_نتيجة_ويث_خيارات": "alibabacloud_green20220302.client.Client.video_moderation_result_with_options",
    "مكتبة_كلينت_كلينت_فيديو_موديراتيون_نتيجة_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.video_moderation_result_with_options_async",
    "مكتبة_كلينت_كلينت_فيديو_موديراتيون_ويث_خيارات": "alibabacloud_green20220302.client.Client.video_moderation_with_options",
    "مكتبة_كلينت_كلينت_فيديو_موديراتيون_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.video_moderation_with_options_async",
    "مكتبة_كلينت_كلينت_مانوال_رد_نداء": "alibabacloud_green20220302.client.Client.manual_callback",
    "مكتبة_كلينت_كلينت_مانوال_رد_نداء_اسينك": "alibabacloud_green20220302.client.Client.manual_callback_async",
    "مكتبة_كلينت_كلينت_مانوال_رد_نداء_ويث_خيارات": "alibabacloud_green20220302.client.Client.manual_callback_with_options",
    "مكتبة_كلينت_كلينت_مانوال_رد_نداء_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.manual_callback_with_options_async",
    "مكتبة_كلينت_كلينت_مانوال_موديراتيون": "alibabacloud_green20220302.client.Client.manual_moderation",
    "مكتبة_كلينت_كلينت_مانوال_موديراتيون_اسينك": "alibabacloud_green20220302.client.Client.manual_moderation_async",
    "مكتبة_كلينت_كلينت_مانوال_موديراتيون_نتيجة": "alibabacloud_green20220302.client.Client.manual_moderation_result",
    "مكتبة_كلينت_كلينت_مانوال_موديراتيون_نتيجة_اسينك": "alibabacloud_green20220302.client.Client.manual_moderation_result_async",
    "مكتبة_كلينت_كلينت_مانوال_موديراتيون_نتيجة_ويث_خيارات": "alibabacloud_green20220302.client.Client.manual_moderation_result_with_options",
    "مكتبة_كلينت_كلينت_مانوال_موديراتيون_نتيجة_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.manual_moderation_result_with_options_async",
    "مكتبة_كلينت_كلينت_مانوال_موديراتيون_ويث_خيارات": "alibabacloud_green20220302.client.Client.manual_moderation_with_options",
    "مكتبة_كلينت_كلينت_مانوال_موديراتيون_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.manual_moderation_with_options_async",
    "مكتبة_كلينت_كلينت_ملف_موديراتيون": "alibabacloud_green20220302.client.Client.file_moderation",
    "مكتبة_كلينت_كلينت_ملف_موديراتيون_اسينك": "alibabacloud_green20220302.client.Client.file_moderation_async",
    "مكتبة_كلينت_كلينت_ملف_موديراتيون_ويث_خيارات": "alibabacloud_green20220302.client.Client.file_moderation_with_options",
    "مكتبة_كلينت_كلينت_ملف_موديراتيون_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.file_moderation_with_options_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_اجينت": "alibabacloud_green20220302.client.Client.multi_modal_agent",
    "مكتبة_كلينت_كلينت_مولتي_مودال_اجينت_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_agent_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_اجينت_س": "alibabacloud_green20220302.client.Client.multi_modal_agent_sse",
    "مكتبة_كلينت_كلينت_مولتي_مودال_اجينت_س_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_agent_sse_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_اجينت_سيويث_خيارات": "alibabacloud_green20220302.client.Client.multi_modal_agent_ssewith_options",
    "مكتبة_كلينت_كلينت_مولتي_مودال_اجينت_سيويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_agent_ssewith_options_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_اجينت_سيويث_س": "alibabacloud_green20220302.client.Client.multi_modal_agent_ssewith_sse",
    "مكتبة_كلينت_كلينت_مولتي_مودال_اجينت_سيويث_س_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_agent_ssewith_sse_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_اجينت_ويث_خيارات": "alibabacloud_green20220302.client.Client.multi_modal_agent_with_options",
    "مكتبة_كلينت_كلينت_مولتي_مودال_اجينت_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_agent_with_options_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_اسينك_كانسيل": "alibabacloud_green20220302.client.Client.multi_modal_async_cancel",
    "مكتبة_كلينت_كلينت_مولتي_مودال_اسينك_كانسيل_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_async_cancel_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_اسينك_كانسيل_ويث_خيارات": "alibabacloud_green20220302.client.Client.multi_modal_async_cancel_with_options",
    "مكتبة_كلينت_كلينت_مولتي_مودال_اسينك_كانسيل_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_async_cancel_with_options_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد": "alibabacloud_green20220302.client.Client.multi_modal_guard",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_guard_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_اسينك_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_guard_async_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_اسينك_نتيجة": "alibabacloud_green20220302.client.Client.multi_modal_guard_async_result",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_اسينك_نتيجة_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_guard_async_result_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_اسينك_نتيجة_ويث_خيارات": "alibabacloud_green20220302.client.Client.multi_modal_guard_async_result_with_options",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_اسينك_نتيجة_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_guard_async_result_with_options_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_اسينك_ويث_خيارات": "alibabacloud_green20220302.client.Client.multi_modal_guard_async_with_options",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_اسينك_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_guard_async_with_options_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_فور_أساس_64": "alibabacloud_green20220302.client.Client.multi_modal_guard_for_base_64",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_فور_أساس_64_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_guard_for_base_64_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_فور_أساس_64_ويث_خيارات": "alibabacloud_green20220302.client.Client.multi_modal_guard_for_base_64with_options",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_فور_أساس_64_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_guard_for_base_64with_options_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_وس": "alibabacloud_green20220302.client.Client.multi_modal_guard_ws",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_وس_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_guard_ws_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_وس_ويث_خيارات": "alibabacloud_green20220302.client.Client.multi_modal_guard_ws_with_options",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_وس_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_guard_ws_with_options_async",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_ويث_خيارات": "alibabacloud_green20220302.client.Client.multi_modal_guard_with_options",
    "مكتبة_كلينت_كلينت_مولتي_مودال_جوارد_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.multi_modal_guard_with_options_async",
    "مكتبة_كلينت_كلينت_مولتيمودال_اسينك_موديراتيون": "alibabacloud_green20220302.client.Client.multimodal_async_moderation",
    "مكتبة_كلينت_كلينت_مولتيمودال_اسينك_موديراتيون_اسينك": "alibabacloud_green20220302.client.Client.multimodal_async_moderation_async",
    "مكتبة_كلينت_كلينت_مولتيمودال_اسينك_موديراتيون_ويث_خيارات": "alibabacloud_green20220302.client.Client.multimodal_async_moderation_with_options",
    "مكتبة_كلينت_كلينت_مولتيمودال_اسينك_موديراتيون_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.multimodal_async_moderation_with_options_async",
    "مكتبة_كلينت_كلينت_نص_موديراتيون": "alibabacloud_green20220302.client.Client.text_moderation",
    "مكتبة_كلينت_كلينت_نص_موديراتيون_اسينك": "alibabacloud_green20220302.client.Client.text_moderation_async",
    "مكتبة_كلينت_كلينت_نص_موديراتيون_زائد": "alibabacloud_green20220302.client.Client.text_moderation_plus",
    "مكتبة_كلينت_كلينت_نص_موديراتيون_زائد_اسينك": "alibabacloud_green20220302.client.Client.text_moderation_plus_async",
    "مكتبة_كلينت_كلينت_نص_موديراتيون_زائد_ويث_خيارات": "alibabacloud_green20220302.client.Client.text_moderation_plus_with_options",
    "مكتبة_كلينت_كلينت_نص_موديراتيون_زائد_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.text_moderation_plus_with_options_async",
    "مكتبة_كلينت_كلينت_نص_موديراتيون_ويث_خيارات": "alibabacloud_green20220302.client.Client.text_moderation_with_options",
    "مكتبة_كلينت_كلينت_نص_موديراتيون_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.text_moderation_with_options_async",
    "مكتبة_كلينت_كلينت_ورل_اسينك_موديراتيون": "alibabacloud_green20220302.client.Client.url_async_moderation",
    "مكتبة_كلينت_كلينت_ورل_اسينك_موديراتيون_اسينك": "alibabacloud_green20220302.client.Client.url_async_moderation_async",
    "مكتبة_كلينت_كلينت_ورل_اسينك_موديراتيون_ويث_خيارات": "alibabacloud_green20220302.client.Client.url_async_moderation_with_options",
    "مكتبة_كلينت_كلينت_ورل_اسينك_موديراتيون_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.url_async_moderation_with_options_async",
    "مكتبة_كلينت_كلينت_يماج_اسينك_موديراتيون": "alibabacloud_green20220302.client.Client.image_async_moderation",
    "مكتبة_كلينت_كلينت_يماج_اسينك_موديراتيون_اسينك": "alibabacloud_green20220302.client.Client.image_async_moderation_async",
    "مكتبة_كلينت_كلينت_يماج_اسينك_موديراتيون_ويث_خيارات": "alibabacloud_green20220302.client.Client.image_async_moderation_with_options",
    "مكتبة_كلينت_كلينت_يماج_اسينك_موديراتيون_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.image_async_moderation_with_options_async",
    "مكتبة_كلينت_كلينت_يماج_باتش_موديراتيون": "alibabacloud_green20220302.client.Client.image_batch_moderation",
    "مكتبة_كلينت_كلينت_يماج_باتش_موديراتيون_اسينك": "alibabacloud_green20220302.client.Client.image_batch_moderation_async",
    "مكتبة_كلينت_كلينت_يماج_باتش_موديراتيون_ويث_خيارات": "alibabacloud_green20220302.client.Client.image_batch_moderation_with_options",
    "مكتبة_كلينت_كلينت_يماج_باتش_موديراتيون_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.image_batch_moderation_with_options_async",
    "مكتبة_كلينت_كلينت_يماج_كويوي_موديراتيون": "alibabacloud_green20220302.client.Client.image_queue_moderation",
    "مكتبة_كلينت_كلينت_يماج_كويوي_موديراتيون_اسينك": "alibabacloud_green20220302.client.Client.image_queue_moderation_async",
    "مكتبة_كلينت_كلينت_يماج_كويوي_موديراتيون_ويث_خيارات": "alibabacloud_green20220302.client.Client.image_queue_moderation_with_options",
    "مكتبة_كلينت_كلينت_يماج_كويوي_موديراتيون_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.image_queue_moderation_with_options_async",
    "مكتبة_كلينت_كلينت_يماج_موديراتيون": "alibabacloud_green20220302.client.Client.image_moderation",
    "مكتبة_كلينت_كلينت_يماج_موديراتيون_اسينك": "alibabacloud_green20220302.client.Client.image_moderation_async",
    "مكتبة_كلينت_كلينت_يماج_موديراتيون_ويث_خيارات": "alibabacloud_green20220302.client.Client.image_moderation_with_options",
    "مكتبة_كلينت_كلينت_يماج_موديراتيون_ويث_خيارات_اسينك": "alibabacloud_green20220302.client.Client.image_moderation_with_options_async",
    "مكتبة_مولتي_مودال_جوارد_وس_ويبسوكيت": "alibabacloud_green20220302.multi_modal_guard_ws.websocket",
}

ALIBABACLOUD_GREEN20220302_CONSTS = {
}

IMPORT_MODULES = ['alibabacloud_green20220302', 'alibabacloud_green20220302.client', 'alibabacloud_green20220302.multi_modal_guard_ws']
IMPORT_CHECK = r"(?<![\w.])(?:alibabacloud_green20220302)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALIBABACLOUD_GREEN20220302_HELP = [
    "# alibabacloud_green20220302 - مكتبة alibabacloud_green20220302 للغة APL",
]

_ALIBABACLOUD_GREEN20220302_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alibabacloud_green20220302_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALIBABACLOUD_GREEN20220302_CONSTS:
        return ALIBABACLOUD_GREEN20220302_CONSTS[word]
    if word in ALIBABACLOUD_GREEN20220302_FUNCS:
        return ALIBABACLOUD_GREEN20220302_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALIBABACLOUD_GREEN20220302_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALIBABACLOUD_GREEN20220302_TOKEN.sub(_alibabacloud_green20220302_replace, text)
