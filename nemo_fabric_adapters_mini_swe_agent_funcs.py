"""مولّد تلقائياً — مكتبة nemo_fabric_adapters_mini_swe_agent لـ APL.

مكتبة nemo_fabric_adapters للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nemo_fabric_adapters، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NEMO_FABRIC_ADAPTERS_MINI_SWE_AGENT_FUNCS = {
    "نيمو_فابريك_ادابتيرس_كومون_بروفينانك_ريفريش_باسيف": "nemo_fabric_adapters.common.provenance.refresh_passive",
    "نيمو_فابريك_ادابتيرس_كومون_بروفينانك_ريكورد_فيرسيون": "nemo_fabric_adapters.common.provenance.record_version",
    "نيمو_فابريك_ادابتيرس_كومون_بروفينانك_كوليكت_رونتيم": "nemo_fabric_adapters.common.provenance.collect_runtime",
    "نيمو_فابريك_ادابتيرس_كومون_بروفينانك_كوليكتيون_ينابليد": "nemo_fabric_adapters.common.provenance.collection_enabled",
    "نيمو_فابريك_ادابتيرس_كومون_بروفينانك_ينابل_كابتور": "nemo_fabric_adapters.common.provenance.enable_capture",
    "نيمو_فابريك_ادابتيرس_كومون_بلوجينس_تشيك_ريكويستيد": "nemo_fabric_adapters.common.plugins.check_requested",
    "نيمو_فابريك_ادابتيرس_كومون_بلوجينس_ريسولف_بلوجين_مسار": "nemo_fabric_adapters.common.plugins.resolve_plugin_path",
    "نيمو_فابريك_ادابتيرس_كومون_بلوجينس_نوت_فاوند_كود": "nemo_fabric_adapters.common.plugins.not_found_code",
    "نيمو_فابريك_ادابتيرس_كومون_بلوجينس_ونافيلابل_كود": "nemo_fabric_adapters.common.plugins.unavailable_code",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_ارتيفاكتس_انتظار_فور_فيناليزيد_اتيف": "nemo_fabric_adapters.common.relay_artifacts.wait_for_finalized_atif",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_ارتيفاكتس_سنابشوت_اتيف_فيليس": "nemo_fabric_adapters.common.relay_artifacts.snapshot_atif_files",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_ارتيفاكتس_يكسبيكتس_لوكال_اتيف": "nemo_fabric_adapters.common.relay_artifacts.expects_local_atif",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_تول_تشيك_مين": "nemo_fabric_adapters.common.relay_tool_check.main",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_جاتيوي_إيقاف_ريلي_جاتيوي": "nemo_fabric_adapters.common.relay_gateway.stop_relay_gateway",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_جاتيوي_انتظار_فور_ريلي_جاتيوي": "nemo_fabric_adapters.common.relay_gateway.wait_for_relay_gateway",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_جاتيوي_بدء_ريلي_جاتيوي": "nemo_fabric_adapters.common.relay_gateway.start_relay_gateway",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_جاتيوي_جد_افيلابل_تكب_بورت": "nemo_fabric_adapters.common.relay_gateway.find_available_tcp_port",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_جاتيوي_ريسولف_ريلي_كوماند": "nemo_fabric_adapters.common.relay_gateway.resolve_relay_command",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_جاتيوي_ريلي_جاتيوي_خطأ": "nemo_fabric_adapters.common.relay_gateway.RelayGatewayError",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_جاتيوي_ريلي_جاتيوي_لاونتش": "nemo_fabric_adapters.common.relay_gateway.RelayGatewayLaunch",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_جاتيوي_ريلي_كلي_كونتراكت": "nemo_fabric_adapters.common.relay_gateway.RelayCliContract",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_جاتيوي_ريلي_كلي_كونتراكت_2": "nemo_fabric_adapters.common.relay_gateway.relay_cli_contract",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_فيرسيون_هل_سوبورتيد_ريلي_فيرسيون": "nemo_fabric_adapters.common.relay_version.is_supported_relay_version",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_فيرسيون_هل_سوبورتيد_ريلي_كلي_فيرسيون": "nemo_fabric_adapters.common.relay_version.is_supported_relay_cli_version",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_هتب_ريلي_هتب_موديل_إعداد": "nemo_fabric_adapters.common.relay_http.relay_http_model_config",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_هتب_ريلي_هتب_موديل_خطأ": "nemo_fabric_adapters.common.relay_http.RelayHttpModelError",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_هوكس_ريندير_ريلي_هوكس": "nemo_fabric_adapters.common.relay_hooks.render_relay_hooks",
    "نيمو_فابريك_ادابتيرس_كومون_لوكال_ينتيرفاسيس_اكتب_بريفات_ملف": "nemo_fabric_adapters.common.local_interfaces.write_private_file",
    "نيمو_فابريك_ادابتيرس_كومون_لوكال_ينتيرفاسيس_بورت_افيلابل": "nemo_fabric_adapters.common.local_interfaces.port_available",
    "نيمو_فابريك_ادابتيرس_كومون_ليفيسيكل_ادابتير_رونتيم": "nemo_fabric_adapters.common.lifecycle.AdapterRuntime",
    "نيمو_فابريك_ادابتيرس_كومون_ليفيسيكل_ادابتير_رونتيم_إيقاف": "nemo_fabric_adapters.common.lifecycle.AdapterRuntime.stop",
    "نيمو_فابريك_ادابتيرس_كومون_ليفيسيكل_ادابتير_رونتيم_بدء": "nemo_fabric_adapters.common.lifecycle.AdapterRuntime.start",
    "نيمو_فابريك_ادابتيرس_كومون_ليفيسيكل_ادابتير_رونتيم_ينفوك": "nemo_fabric_adapters.common.lifecycle.AdapterRuntime.invoke",
    "نيمو_فابريك_ادابتيرس_كومون_ليفيسيكل_سيرف": "nemo_fabric_adapters.common.lifecycle.serve",
    "نيمو_فابريك_ادابتيرس_كومون_ليفيسيكل_ليفيسيكل_خطأ": "nemo_fabric_adapters.common.lifecycle.LifecycleError",
    "نيمو_فابريك_ادابتيرس_كومون_ليفيسيكل_ينفوكاتيون_موعد_نهائي": "nemo_fabric_adapters.common.lifecycle.invocation_deadline",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_افيلابيليتي_استثناء_نوع": "nemo_fabric_adapters.common.mcp_availability.exception_type",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_افيلابيليتي_انتظار_باونديد": "nemo_fabric_adapters.common.mcp_availability.wait_bounded",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_افيلابيليتي_اوتبوت_بلوك": "nemo_fabric_adapters.common.mcp_availability.output_block",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_افيلابيليتي_وارن": "nemo_fabric_adapters.common.mcp_availability.warn",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_افيلابيليتي_ونافيلابل_سيرفير": "nemo_fabric_adapters.common.mcp_availability.unavailable_server",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_سيرفيك_اكاونت_ريسولف_كلينت_سيكريت": "nemo_fabric_adapters.common.mcp_service_account.resolve_client_secret",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_سيرفيك_اكاونت_سيرفيك_اكاونت_اوث": "nemo_fabric_adapters.common.mcp_service_account.service_account_auth",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_سيرفيك_اكاونت_سيرفيك_اكاونت_توكين_خطأ": "nemo_fabric_adapters.common.mcp_service_account.ServiceAccountTokenError",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_سيرفيك_اكاونت_سيرفيك_اكاونت_توكين_كلينت": "nemo_fabric_adapters.common.mcp_service_account.ServiceAccountTokenClient",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_سيرفيك_اكاونت_سيرفيك_اكاونت_توكين_كلينت_جلب_اكسيس_توكين": "nemo_fabric_adapters.common.mcp_service_account.ServiceAccountTokenClient.get_access_token",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_سيرفيك_اكاونت_سيكريت_ينف_ناميس": "nemo_fabric_adapters.common.mcp_service_account.secret_env_names",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_سيرفيك_اكاونت_فاليدات_توكين_ورل": "nemo_fabric_adapters.common.mcp_service_account.validate_token_url",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_سيرفيك_اكاونت_فاليدات_سيكور_ورل": "nemo_fabric_adapters.common.mcp_service_account.validate_secure_url",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_سيرفيك_اكاونت_هل_سيكور_ورل": "nemo_fabric_adapters.common.mcp_service_account.is_secure_url",
    "نيمو_فابريك_ادابتيرس_كومون_هيلث_سيرف_هيلث": "nemo_fabric_adapters.common.health.serve_health",
    "نيمو_فابريك_ادابتيرس_كومون_هيلث_ونوبسيرفيد_هيلث": "nemo_fabric_adapters.common.health.unobserved_health",
    "نيمو_فابريك_ادابتيرس_كومون_وبيني_تشات_اسينك_تدفق_ريسبونس": "nemo_fabric_adapters.common.openai_chat.AsyncStreamResponse",
    "نيمو_فابريك_ادابتيرس_كومون_وبيني_تشات_اسينك_تدفق_ريسبونس_ريس_فور_ستاتوس": "nemo_fabric_adapters.common.openai_chat.AsyncStreamResponse.raise_for_status",
    "نيمو_فابريك_ادابتيرس_كومون_وبيني_تشات_اسينك_تدفق_ريسبونس_يتير_أسطر": "nemo_fabric_adapters.common.openai_chat.AsyncStreamResponse.aiter_lines",
    "نيمو_فابريك_ادابتيرس_كومون_وبيني_تشات_اسينك_تدفق_كونتيكست": "nemo_fabric_adapters.common.openai_chat.AsyncStreamContext",
    "نيمو_فابريك_ادابتيرس_كومون_وبيني_تشات_اسينك_تشات_كلينت": "nemo_fabric_adapters.common.openai_chat.AsyncChatClient",
    "نيمو_فابريك_ادابتيرس_كومون_وبيني_تشات_اسينك_تشات_كلينت_تدفق": "nemo_fabric_adapters.common.openai_chat.AsyncChatClient.stream",
    "نيمو_فابريك_ادابتيرس_كومون_وبيني_تشات_يندبوينت": "nemo_fabric_adapters.common.openai_chat.endpoint",
    "نيمو_فابريك_ادابتيرس_كومون_وبيني_تشات_ينفوك": "nemo_fabric_adapters.common.openai_chat.invoke",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_أساس_دير": "nemo_fabric_adapters.common.utils.base_dir",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_أقصى_تورنس": "nemo_fabric_adapters.common.utils.max_turns",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_اجينت_اسم": "nemo_fabric_adapters.common.utils.agent_name",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_اكتب_ريلي_كونفيجس": "nemo_fabric_adapters.common.utils.write_relay_configs",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_امبينت_ريلي_بلوجين_إعداد_باثس": "nemo_fabric_adapters.common.utils.ambient_relay_plugin_config_paths",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_بلوكيد_تولس": "nemo_fabric_adapters.common.utils.blocked_tools",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_تولس_إعداد": "nemo_fabric_adapters.common.utils.tools_config",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_تيليميتري_بروفيديرس": "nemo_fabric_adapters.common.utils.telemetry_providers",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_تيليميتري_بلان": "nemo_fabric_adapters.common.utils.telemetry_plan",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_تيليميتري_بيلود": "nemo_fabric_adapters.common.utils.telemetry_payload",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_جلب_أساس_ورل": "nemo_fabric_adapters.common.utils.get_base_url",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_حمّل_بيلود": "nemo_fabric_adapters.common.utils.load_payload",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_حمّل_ريلي_بلوجين_إعداد": "nemo_fabric_adapters.common.utils.load_relay_plugin_config",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_رونتيم_كونتيكست": "nemo_fabric_adapters.common.utils.runtime_context",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_رونتيم_يد": "nemo_fabric_adapters.common.utils.runtime_id",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_ريجيكت_امبينت_ريلي_بلوجين_إعداد": "nemo_fabric_adapters.common.utils.reject_ambient_relay_plugin_config",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_ريجيكت_ينهيريتيد_ريلي_بلوجين_إعداد": "nemo_fabric_adapters.common.utils.reject_inherited_relay_plugin_config",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_ريلي_ريكويست_كونتيكست": "nemo_fabric_adapters.common.utils.relay_request_context",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_ريلي_كوريلاتيون_ميتاداتا": "nemo_fabric_adapters.common.utils.relay_correlation_metadata",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_ريلي_موديل_اسم": "nemo_fabric_adapters.common.utils.relay_model_name",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_ريلي_ينابليد": "nemo_fabric_adapters.common.utils.relay_enabled",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_سيتينجس_بيلود": "nemo_fabric_adapters.common.utils.settings_payload",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_سيجنال_بروسيس_جمّع": "nemo_fabric_adapters.common.utils.signal_process_group",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_سيستيم_ينستروكتيون": "nemo_fabric_adapters.common.utils.system_instruction",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_سيليكتيد_موديل_إعداد": "nemo_fabric_adapters.common.utils.selected_model_config",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_فابريك_إعداد": "nemo_fabric_adapters.common.utils.fabric_config",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_فاليدات_ريلي_وبسيرفابيليتي": "nemo_fabric_adapters.common.utils.validate_relay_observability",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_فاليدات_هتب_هيدير": "nemo_fabric_adapters.common.utils.validate_http_header",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_فاليدات_هتب_هيديرس": "nemo_fabric_adapters.common.utils.validate_http_headers",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_فرّغ_يامل": "nemo_fabric_adapters.common.utils.dump_yaml",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_فيرتوالينف_سوبروسيس_ينف": "nemo_fabric_adapters.common.utils.virtualenv_subprocess_env",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_كابابيليتي_بلان": "nemo_fabric_adapters.common.utils.capability_plan",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_كورينت_فيرتوالينف": "nemo_fabric_adapters.common.utils.current_virtualenv",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_كوليكت_ريلي_ارتيفاكتس": "nemo_fabric_adapters.common.utils.collect_relay_artifacts",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_مهلة_ثوانٍ": "nemo_fabric_adapters.common.utils.timeout_seconds",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_موديلس_بيلود": "nemo_fabric_adapters.common.utils.models_payload",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_ميرج_فريد": "nemo_fabric_adapters.common.utils.merge_unique",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_ناتيف_تيليميتري_إعداد": "nemo_fabric_adapters.common.utils.native_telemetry_config",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_نورماليز_ريلي_اوتبوت_ديرس": "nemo_fabric_adapters.common.utils.normalize_relay_output_dirs",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_نورماليز_قائمة": "nemo_fabric_adapters.common.utils.normalize_list",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_نورماليز_وسير_ينبوت": "nemo_fabric_adapters.common.utils.normalize_user_input",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_ويثاوت_لاشيء": "nemo_fabric_adapters.common.utils.without_none",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_يكسباند_هتب_هيديرس": "nemo_fabric_adapters.common.utils.expand_http_headers",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_ينابليد_تولس": "nemo_fabric_adapters.common.utils.enabled_tools",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_ينفيرونمينت_بيلود": "nemo_fabric_adapters.common.utils.environment_payload",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_ينفيرونمينت_ينف": "nemo_fabric_adapters.common.utils.environment_env",
    "نيمو_فابريك_ادابتيرس_كومون_ينستروكتيونس_سيستيم_ينستروكتيون": "nemo_fabric_adapters.common.instructions.system_instruction",
    "نيمو_فابريك_ادابتيرس_ميني_سو_اجينت_ادابتير_مين": "nemo_fabric_adapters.mini_swe_agent.adapter.main",
    "نيمو_فابريك_ادابتيرس_ميني_سو_اجينت_ادابتير_ميني_سو_اجينت_رونتيم": "nemo_fabric_adapters.mini_swe_agent.adapter.MiniSweAgentRuntime",
    "نيمو_فابريك_ادابتيرس_ميني_سو_اجينت_ادابتير_ميني_سو_اجينت_رونتيم_إيقاف": "nemo_fabric_adapters.mini_swe_agent.adapter.MiniSweAgentRuntime.stop",
    "نيمو_فابريك_ادابتيرس_ميني_سو_اجينت_ادابتير_ميني_سو_اجينت_رونتيم_بدء": "nemo_fabric_adapters.mini_swe_agent.adapter.MiniSweAgentRuntime.start",
    "نيمو_فابريك_ادابتيرس_ميني_سو_اجينت_ادابتير_ميني_سو_اجينت_رونتيم_ينفوك": "nemo_fabric_adapters.mini_swe_agent.adapter.MiniSweAgentRuntime.invoke",
}

NEMO_FABRIC_ADAPTERS_MINI_SWE_AGENT_CONSTS = {
    "نيمو_فابريك_ادابتيرس_كومون_بلوجينس_MAX_ريسون": "nemo_fabric_adapters.common.plugins.MAX_REASON",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_ارتيفاكتس_ATIF_POLL_ينتيرفال_ثوانٍ": "nemo_fabric_adapters.common.relay_artifacts.ATIF_POLL_INTERVAL_SECONDS",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_ارتيفاكتس_ATIF_فيناليزاتيون_مهلة_ثوانٍ": "nemo_fabric_adapters.common.relay_artifacts.ATIF_FINALIZATION_TIMEOUT_SECONDS",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_تول_تشيك_RELAY_TOOL_CHECK_مهلة_ثوانٍ": "nemo_fabric_adapters.common.relay_tool_check.RELAY_TOOL_CHECK_TIMEOUT_SECONDS",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_جاتيوي_RELAY_STOP_مهلة_ثوانٍ": "nemo_fabric_adapters.common.relay_gateway.RELAY_STOP_TIMEOUT_SECONDS",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_جاتيوي_RELAY_ستارتوب_مهلة_ثوانٍ": "nemo_fabric_adapters.common.relay_gateway.RELAY_STARTUP_TIMEOUT_SECONDS",
    "نيمو_فابريك_ادابتيرس_كومون_ريلي_جاتيوي_RELAY_فيرسيون_مهلة_ثوانٍ": "nemo_fabric_adapters.common.relay_gateway.RELAY_VERSION_TIMEOUT_SECONDS",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_افيلابيليتي_TIMED_OUT": "nemo_fabric_adapters.common.mcp_availability.TIMED_OUT",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_افيلابيليتي_اوثينتيكاتيون_ريكويريد": "nemo_fabric_adapters.common.mcp_availability.AUTHENTICATION_REQUIRED",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_افيلابيليتي_فيليد": "nemo_fabric_adapters.common.mcp_availability.FAILED",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_سيرفيك_اكاونت_TOKEN_ريكويست_مهلة_ثوانٍ": "nemo_fabric_adapters.common.mcp_service_account.TOKEN_REQUEST_TIMEOUT_SECONDS",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_سيرفيك_اكاونت_افتراضي_TOKEN_CACHE_بوفير_ثوانٍ": "nemo_fabric_adapters.common.mcp_service_account.DEFAULT_TOKEN_CACHE_BUFFER_SECONDS",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_سيرفيك_اكاونت_افتراضي_TOKEN_ليفيتيم_ثوانٍ": "nemo_fabric_adapters.common.mcp_service_account.DEFAULT_TOKEN_LIFETIME_SECONDS",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_سيرفيك_اكاونت_كلينت_سيكريت_BASIC": "nemo_fabric_adapters.common.mcp_service_account.CLIENT_SECRET_BASIC",
    "نيمو_فابريك_ادابتيرس_كومون_مكب_سيرفيك_اكاونت_كلينت_سيكريت_POST": "nemo_fabric_adapters.common.mcp_service_account.CLIENT_SECRET_POST",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_RELAY_رونتيم_ID_ميتاداتا_KEY": "nemo_fabric_adapters.common.utils.RELAY_RUNTIME_ID_METADATA_KEY",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_RELAY_ريكويست_ID_ميتاداتا_KEY": "nemo_fabric_adapters.common.utils.RELAY_REQUEST_ID_METADATA_KEY",
    "نيمو_فابريك_ادابتيرس_كومون_وتيلس_RELAY_ينفوكاتيون_ID_ميتاداتا_KEY": "nemo_fabric_adapters.common.utils.RELAY_INVOCATION_ID_METADATA_KEY",
    "نيمو_فابريك_ادابتيرس_ميني_سو_اجينت_ادابتير_سيستيم_تيمبلات": "nemo_fabric_adapters.mini_swe_agent.adapter.SYSTEM_TEMPLATE",
    "نيمو_فابريك_ادابتيرس_ميني_سو_اجينت_ادابتير_ينستانك_تيمبلات": "nemo_fabric_adapters.mini_swe_agent.adapter.INSTANCE_TEMPLATE",
}

IMPORT_MODULES = ['nemo_fabric_adapters', 'nemo_fabric_adapters.common.health', 'nemo_fabric_adapters.common.instructions', 'nemo_fabric_adapters.common.lifecycle', 'nemo_fabric_adapters.common.local_interfaces', 'nemo_fabric_adapters.common.mcp_availability', 'nemo_fabric_adapters.common.mcp_service_account', 'nemo_fabric_adapters.common.openai_chat', 'nemo_fabric_adapters.common.plugins', 'nemo_fabric_adapters.common.provenance', 'nemo_fabric_adapters.common.relay_artifacts', 'nemo_fabric_adapters.common.relay_gateway', 'nemo_fabric_adapters.common.relay_hooks', 'nemo_fabric_adapters.common.relay_http', 'nemo_fabric_adapters.common.relay_tool_check', 'nemo_fabric_adapters.common.relay_version', 'nemo_fabric_adapters.common.utils', 'nemo_fabric_adapters.mini_swe_agent.adapter']
IMPORT_CHECK = r"(?<![\w.])(?:nemo_fabric_adapters)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NEMO_FABRIC_ADAPTERS_MINI_SWE_AGENT_HELP = [
    "# nemo_fabric_adapters_mini_swe_agent - مكتبة nemo_fabric_adapters للغة APL",
]

_NEMO_FABRIC_ADAPTERS_MINI_SWE_AGENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nemo_fabric_adapters_mini_swe_agent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NEMO_FABRIC_ADAPTERS_MINI_SWE_AGENT_CONSTS:
        return NEMO_FABRIC_ADAPTERS_MINI_SWE_AGENT_CONSTS[word]
    if word in NEMO_FABRIC_ADAPTERS_MINI_SWE_AGENT_FUNCS:
        return NEMO_FABRIC_ADAPTERS_MINI_SWE_AGENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NEMO_FABRIC_ADAPTERS_MINI_SWE_AGENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NEMO_FABRIC_ADAPTERS_MINI_SWE_AGENT_TOKEN.sub(_nemo_fabric_adapters_mini_swe_agent_replace, text)
