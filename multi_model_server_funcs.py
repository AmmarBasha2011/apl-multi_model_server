"""مولّد تلقائياً — مكتبة multi_model_server لـ APL.

مكتبة mms للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mms، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MULTI_MODEL_SERVER_FUNCS = {
    "مس_ارج_بارسير_ارج_بارسير": "mms.arg_parser.ArgParser",
    "مس_ارج_بارسير_ارج_بارسير_مس_بارسير": "mms.arg_parser.ArgParser.mms_parser",
    "مس_ارج_بارسير_ارج_بارسير_موديل_سيرفيك_وركير_ارجس": "mms.arg_parser.ArgParser.model_service_worker_args",
    "مس_ارج_بارسير_ارج_بارسير_نص_2_منطقي": "mms.arg_parser.ArgParser.str2bool",
    "مس_ارج_بارسير_ارج_بارسير_يكستراكت_ارجس": "mms.arg_parser.ArgParser.extract_args",
    "مس_بروتوكول_وتف_ميساج_هاندلير_إنشاء_بريديكت_ريسبونس": "mms.protocol.otf_message_handler.create_predict_response",
    "مس_بروتوكول_وتف_ميساج_هاندلير_إنشاء_حمّل_موديل_ريسبونس": "mms.protocol.otf_message_handler.create_load_model_response",
    "مس_بروتوكول_وتف_ميساج_هاندلير_ريتريف_مسج": "mms.protocol.otf_message_handler.retrieve_msg",
    "مس_بروتوكول_وتف_ميساج_هاندلير_ينكود_ريسبونس_هيديرس": "mms.protocol.otf_message_handler.encode_response_headers",
    "مس_سيرفيك_بريديكتيون_استثناء": "mms.service.PredictionException",
    "مس_سيرفيك_سيرفيك": "mms.service.Service",
    "مس_سيرفيك_سيرفيك_بريديكت": "mms.service.Service.predict",
    "مس_سيرفيك_سيرفيك_ريتريف_بيانات_فور_ينفيرينك": "mms.service.Service.retrieve_data_for_inference",
    "مس_سيرفيك_يميت_ميتريكس": "mms.service.emit_metrics",
    "مس_كونتيكست_ريكويست_بروسيسور": "mms.context.RequestProcessor",
    "مس_كونتيكست_ريكويست_بروسيسور_أضف_ريسبونس_بروبيرتي": "mms.context.RequestProcessor.add_response_property",
    "مس_كونتيكست_ريكويست_بروسيسور_جلب_ريسبونس_ستاتوس_فراس": "mms.context.RequestProcessor.get_response_status_phrase",
    "مس_كونتيكست_ريكويست_بروسيسور_جلب_ريسبونس_ستاتوس_كود": "mms.context.RequestProcessor.get_response_status_code",
    "مس_كونتيكست_ريكويست_بروسيسور_جلب_ريسبونس_هيدير": "mms.context.RequestProcessor.get_response_header",
    "مس_كونتيكست_ريكويست_بروسيسور_جلب_ريسبونس_هيديرس": "mms.context.RequestProcessor.get_response_headers",
    "مس_كونتيكست_ريكويست_بروسيسور_جلب_ريكويست_بروبيرتي": "mms.context.RequestProcessor.get_request_property",
    "مس_كونتيكست_ريكويست_بروسيسور_جلب_ريكويست_بروبيرتيس": "mms.context.RequestProcessor.get_request_properties",
    "مس_كونتيكست_ريكويست_بروسيسور_ريبورت_ستاتوس": "mms.context.RequestProcessor.report_status",
    "مس_كونتيكست_كونتيكست": "mms.context.Context",
    "مس_كونتيكست_كونتيكست_جلب_ريسبونس_ستاتوس": "mms.context.Context.get_response_status",
    "مس_كونتيكست_كونتيكست_جلب_ريسبونس_كونتينت_نوع": "mms.context.Context.get_response_content_type",
    "مس_كونتيكست_كونتيكست_جلب_ريسبونس_هيديرس": "mms.context.Context.get_response_headers",
    "مس_كونتيكست_كونتيكست_جلب_ريكويست_هيدير": "mms.context.Context.get_request_header",
    "مس_كونتيكست_كونتيكست_جلب_ريكويست_يد": "mms.context.Context.get_request_id",
    "مس_كونتيكست_كونتيكست_جلب_كل_ريكويست_هيدير": "mms.context.Context.get_all_request_header",
    "مس_كونتيكست_كونتيكست_ضبط_ريسبونس_ستاتوس": "mms.context.Context.set_response_status",
    "مس_كونتيكست_كونتيكست_ضبط_ريسبونس_كونتينت_نوع": "mms.context.Context.set_response_content_type",
    "مس_كونتيكست_كونتيكست_ضبط_ريسبونس_هيدير": "mms.context.Context.set_response_header",
    "مس_كونتيكست_كونتيكست_ضبط_كل_ريسبونس_ستاتوس": "mms.context.Context.set_all_response_status",
    "مس_موديل_سيرفير_بدء": "mms.model_server.start",
    "مس_موديل_سيرفير_حمّل_بروبيرتيس": "mms.model_server.load_properties",
    "مس_موديل_سيرفير_ولد_بدء": "mms.model_server.old_start",
    "مس_موديل_سيرفيك_وركير_MX_نيت_موديل_سيرفيك_وركير": "mms.model_service_worker.MXNetModelServiceWorker",
    "مس_موديل_سيرفيك_وركير_MX_نيت_موديل_سيرفيك_وركير_بدء_وركير": "mms.model_service_worker.MXNetModelServiceWorker.start_worker",
    "مس_موديل_سيرفيك_وركير_MX_نيت_موديل_سيرفيك_وركير_حمّل_موديل": "mms.model_service_worker.MXNetModelServiceWorker.load_model",
    "مس_موديل_سيرفيك_وركير_MX_نيت_موديل_سيرفيك_وركير_سيجتيرم_هاندلير": "mms.model_service_worker.MXNetModelServiceWorker.sigterm_handler",
    "مس_موديل_سيرفيك_وركير_MX_نيت_موديل_سيرفيك_وركير_شغّل_سيرفير": "mms.model_service_worker.MXNetModelServiceWorker.run_server",
    "مس_موديل_سيرفيك_وركير_MX_نيت_موديل_سيرفيك_وركير_هاندل_كونيكتيون": "mms.model_service_worker.MXNetModelServiceWorker.handle_connection",
    "مس_موديل_لودير_ليجاسي_موديل_لودير": "mms.model_loader.LegacyModelLoader",
    "مس_موديل_لودير_ليجاسي_موديل_لودير_حمّل": "mms.model_loader.LegacyModelLoader.load",
    "مس_موديل_لودير_مس_موديل_لودير": "mms.model_loader.MmsModelLoader",
    "مس_موديل_لودير_مس_موديل_لودير_حمّل": "mms.model_loader.MmsModelLoader.load",
    "مس_موديل_لودير_مس_موديل_لودير_ونلود": "mms.model_loader.MmsModelLoader.unload",
    "مس_موديل_لودير_موديل_لودير": "mms.model_loader.ModelLoader",
    "مس_موديل_لودير_موديل_لودير_حمّل": "mms.model_loader.ModelLoader.load",
    "مس_موديل_لودير_موديل_لودير_فاكتوري": "mms.model_loader.ModelLoaderFactory",
    "مس_موديل_لودير_موديل_لودير_فاكتوري_جلب_موديل_لودير": "mms.model_loader.ModelLoaderFactory.get_model_loader",
    "مس_موديل_لودير_موديل_لودير_قائمة_موديل_سيرفيسيس": "mms.model_loader.ModelLoader.list_model_services",
    "مس_ميتريكس_بروسيس_ميموري_متري_تشيك_بروسيس_ميم_وساج": "mms.metrics.process_memory_metric.check_process_mem_usage",
    "مس_ميتريكس_بروسيس_ميموري_متري_جلب_كبو_وساج": "mms.metrics.process_memory_metric.get_cpu_usage",
    "مس_ميتريكس_ديمينسيون_ديمينسيون": "mms.metrics.dimension.Dimension",
    "مس_ميتريكس_ديمينسيون_ديمينسيون_إلى_قاموس": "mms.metrics.dimension.Dimension.to_dict",
    "مس_ميتريكس_سيستيم_ميتريكس_ديسك_افيلابل": "mms.metrics.system_metrics.disk_available",
    "مس_ميتريكس_سيستيم_ميتريكس_ديسك_وتيليزاتيون": "mms.metrics.system_metrics.disk_utilization",
    "مس_ميتريكس_سيستيم_ميتريكس_ديسك_وسيد": "mms.metrics.system_metrics.disk_used",
    "مس_ميتريكس_سيستيم_ميتريكس_كبو_وتيليزاتيون": "mms.metrics.system_metrics.cpu_utilization",
    "مس_ميتريكس_سيستيم_ميتريكس_كوليكت_كل": "mms.metrics.system_metrics.collect_all",
    "مس_ميتريكس_سيستيم_ميتريكس_ميموري_افيلابل": "mms.metrics.system_metrics.memory_available",
    "مس_ميتريكس_سيستيم_ميتريكس_ميموري_وتيليزاتيون": "mms.metrics.system_metrics.memory_utilization",
    "مس_ميتريكس_سيستيم_ميتريكس_ميموري_وسيد": "mms.metrics.system_metrics.memory_used",
    "مس_ميتريكس_متري_متري": "mms.metrics.metric.Metric",
    "مس_ميتريكس_متري_متري_إلى_قاموس": "mms.metrics.metric.Metric.to_dict",
    "مس_ميتريكس_متري_متري_حدّث": "mms.metrics.metric.Metric.update",
    "مس_ميتريكس_متري_ينكودير_متري_ينكودير": "mms.metrics.metric_encoder.MetricEncoder",
    "مس_ميتريكس_متري_ينكودير_متري_ينكودير_افتراضي": "mms.metrics.metric_encoder.MetricEncoder.default",
    "مس_ميتريكس_ميتريكس_ستور_ميتريكس_ستور": "mms.metrics.metrics_store.MetricsStore",
    "مس_ميتريكس_ميتريكس_ستور_ميتريكس_ستور_أضف_بيرسينت": "mms.metrics.metrics_store.MetricsStore.add_percent",
    "مس_ميتريكس_ميتريكس_ستور_ميتريكس_ستور_أضف_حجم": "mms.metrics.metrics_store.MetricsStore.add_size",
    "مس_ميتريكس_ميتريكس_ستور_ميتريكس_ستور_أضف_خطأ": "mms.metrics.metrics_store.MetricsStore.add_error",
    "مس_ميتريكس_ميتريكس_ستور_ميتريكس_ستور_أضف_كاونتير": "mms.metrics.metrics_store.MetricsStore.add_counter",
    "مس_ميتريكس_ميتريكس_ستور_ميتريكس_ستور_أضف_متري": "mms.metrics.metrics_store.MetricsStore.add_metric",
    "مس_ميتريكس_ميتريكس_ستور_ميتريكس_ستور_أضف_وقت": "mms.metrics.metrics_store.MetricsStore.add_time",
    "مس_ميتريكس_ونيت_ونيتس": "mms.metrics.unit.Units",
    "مس_وتيلس_تيميت_مزخرف_تيميت": "mms.utils.timeit_decorator.timeit",
    "مس_يكسبورت_موديل_مين": "mms.export_model.main",
}

MULTI_MODEL_SERVER_CONSTS = {
    "مس_بروتوكول_وتف_ميساج_هاندلير_END_OF_LIST": "mms.protocol.otf_message_handler.END_OF_LIST",
    "مس_بروتوكول_وتف_ميساج_هاندلير_LOAD_MSG": "mms.protocol.otf_message_handler.LOAD_MSG",
    "مس_بروتوكول_وتف_ميساج_هاندلير_بريديكت_MSG": "mms.protocol.otf_message_handler.PREDICT_MSG",
    "مس_بروتوكول_وتف_ميساج_هاندلير_ريسبونس": "mms.protocol.otf_message_handler.RESPONSE",
    "مس_سيرفيك_بريديكتيون_متري": "mms.service.PREDICTION_METRIC",
    "مس_موديل_سيرفيك_وركير_DEBUG": "mms.model_service_worker.DEBUG",
    "مس_موديل_سيرفيك_وركير_MAX_فيلور_ثريشولد": "mms.model_service_worker.MAX_FAILURE_THRESHOLD",
    "مس_موديل_سيرفيك_وركير_سوكيت_اكسيبت_مهلة": "mms.model_service_worker.SOCKET_ACCEPT_TIMEOUT",
}

IMPORT_MODULES = ['mms', 'mms.arg_parser', 'mms.context', 'mms.export_model', 'mms.metrics.dimension', 'mms.metrics.metric', 'mms.metrics.metric_encoder', 'mms.metrics.metrics_store', 'mms.metrics.process_memory_metric', 'mms.metrics.system_metrics', 'mms.metrics.unit', 'mms.model_loader', 'mms.model_server', 'mms.model_service_worker', 'mms.protocol.otf_message_handler', 'mms.service', 'mms.utils.timeit_decorator']
IMPORT_CHECK = r"(?<![\w.])(?:mms)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MULTI_MODEL_SERVER_HELP = [
    "# multi_model_server - مكتبة mms للغة APL",
]

_MULTI_MODEL_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _multi_model_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MULTI_MODEL_SERVER_CONSTS:
        return MULTI_MODEL_SERVER_CONSTS[word]
    if word in MULTI_MODEL_SERVER_FUNCS:
        return MULTI_MODEL_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MULTI_MODEL_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MULTI_MODEL_SERVER_TOKEN.sub(_multi_model_server_replace, text)
