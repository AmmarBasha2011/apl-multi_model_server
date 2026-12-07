# مكتبة multi_model_server للغة APL

مكتبة mms للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mms`.

## التثبيت

```
عمار مكتبة تحميل multi_model_server
```

أو من داخل مشروعك:

```apl
استورد mms
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mms`، فلازم تكون متسطبة:

```
pip install multi-model-server
```

## الكلمات اللي بتضيفها

**88 عنصراً عربياً** (الدوال: 80، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مس_ارج_بارسير_ارج_بارسير` | `mms.arg_parser.ArgParser` | دالة |
| `مس_ارج_بارسير_ارج_بارسير_مس_بارسير` | `mms.arg_parser.ArgParser.mms_parser` | دالة |
| `مس_ارج_بارسير_ارج_بارسير_موديل_سيرفيك_وركير_ارجس` | `mms.arg_parser.ArgParser.model_service_worker_args` | دالة |
| `مس_ارج_بارسير_ارج_بارسير_نص_2_منطقي` | `mms.arg_parser.ArgParser.str2bool` | دالة |
| `مس_ارج_بارسير_ارج_بارسير_يكستراكت_ارجس` | `mms.arg_parser.ArgParser.extract_args` | دالة |
| `مس_بروتوكول_وتف_ميساج_هاندلير_إنشاء_بريديكت_ريسبونس` | `mms.protocol.otf_message_handler.create_predict_response` | دالة |
| `مس_بروتوكول_وتف_ميساج_هاندلير_إنشاء_حمّل_موديل_ريسبونس` | `mms.protocol.otf_message_handler.create_load_model_response` | دالة |
| `مس_بروتوكول_وتف_ميساج_هاندلير_ريتريف_مسج` | `mms.protocol.otf_message_handler.retrieve_msg` | دالة |
| `مس_بروتوكول_وتف_ميساج_هاندلير_ينكود_ريسبونس_هيديرس` | `mms.protocol.otf_message_handler.encode_response_headers` | دالة |
| `مس_سيرفيك_بريديكتيون_استثناء` | `mms.service.PredictionException` | دالة |
| `مس_سيرفيك_سيرفيك` | `mms.service.Service` | دالة |
| `مس_سيرفيك_سيرفيك_بريديكت` | `mms.service.Service.predict` | دالة |
| `مس_سيرفيك_سيرفيك_ريتريف_بيانات_فور_ينفيرينك` | `mms.service.Service.retrieve_data_for_inference` | دالة |
| `مس_سيرفيك_يميت_ميتريكس` | `mms.service.emit_metrics` | دالة |
| `مس_كونتيكست_ريكويست_بروسيسور` | `mms.context.RequestProcessor` | دالة |
| `مس_كونتيكست_ريكويست_بروسيسور_أضف_ريسبونس_بروبيرتي` | `mms.context.RequestProcessor.add_response_property` | دالة |
| `مس_كونتيكست_ريكويست_بروسيسور_جلب_ريسبونس_ستاتوس_فراس` | `mms.context.RequestProcessor.get_response_status_phrase` | دالة |
| `مس_كونتيكست_ريكويست_بروسيسور_جلب_ريسبونس_ستاتوس_كود` | `mms.context.RequestProcessor.get_response_status_code` | دالة |
| `مس_كونتيكست_ريكويست_بروسيسور_جلب_ريسبونس_هيدير` | `mms.context.RequestProcessor.get_response_header` | دالة |
| `مس_كونتيكست_ريكويست_بروسيسور_جلب_ريسبونس_هيديرس` | `mms.context.RequestProcessor.get_response_headers` | دالة |
| `مس_كونتيكست_ريكويست_بروسيسور_جلب_ريكويست_بروبيرتي` | `mms.context.RequestProcessor.get_request_property` | دالة |
| `مس_كونتيكست_ريكويست_بروسيسور_جلب_ريكويست_بروبيرتيس` | `mms.context.RequestProcessor.get_request_properties` | دالة |
| `مس_كونتيكست_ريكويست_بروسيسور_ريبورت_ستاتوس` | `mms.context.RequestProcessor.report_status` | دالة |
| `مس_كونتيكست_كونتيكست` | `mms.context.Context` | دالة |
| `مس_كونتيكست_كونتيكست_جلب_ريسبونس_ستاتوس` | `mms.context.Context.get_response_status` | دالة |
| `مس_كونتيكست_كونتيكست_جلب_ريسبونس_كونتينت_نوع` | `mms.context.Context.get_response_content_type` | دالة |
| `مس_كونتيكست_كونتيكست_جلب_ريسبونس_هيديرس` | `mms.context.Context.get_response_headers` | دالة |
| `مس_كونتيكست_كونتيكست_جلب_ريكويست_هيدير` | `mms.context.Context.get_request_header` | دالة |
| `مس_كونتيكست_كونتيكست_جلب_ريكويست_يد` | `mms.context.Context.get_request_id` | دالة |
| `مس_كونتيكست_كونتيكست_جلب_كل_ريكويست_هيدير` | `mms.context.Context.get_all_request_header` | دالة |
| `مس_كونتيكست_كونتيكست_ضبط_ريسبونس_ستاتوس` | `mms.context.Context.set_response_status` | دالة |
| `مس_كونتيكست_كونتيكست_ضبط_ريسبونس_كونتينت_نوع` | `mms.context.Context.set_response_content_type` | دالة |
| `مس_كونتيكست_كونتيكست_ضبط_ريسبونس_هيدير` | `mms.context.Context.set_response_header` | دالة |
| `مس_كونتيكست_كونتيكست_ضبط_كل_ريسبونس_ستاتوس` | `mms.context.Context.set_all_response_status` | دالة |
| `مس_موديل_سيرفير_بدء` | `mms.model_server.start` | دالة |
| `مس_موديل_سيرفير_حمّل_بروبيرتيس` | `mms.model_server.load_properties` | دالة |
| `مس_موديل_سيرفير_ولد_بدء` | `mms.model_server.old_start` | دالة |
| `مس_موديل_سيرفيك_وركير_MX_نيت_موديل_سيرفيك_وركير` | `mms.model_service_worker.MXNetModelServiceWorker` | دالة |
| `مس_موديل_سيرفيك_وركير_MX_نيت_موديل_سيرفيك_وركير_بدء_وركير` | `mms.model_service_worker.MXNetModelServiceWorker.start_worker` | دالة |
| `مس_موديل_سيرفيك_وركير_MX_نيت_موديل_سيرفيك_وركير_حمّل_موديل` | `mms.model_service_worker.MXNetModelServiceWorker.load_model` | دالة |
| `مس_موديل_سيرفيك_وركير_MX_نيت_موديل_سيرفيك_وركير_سيجتيرم_هاندلير` | `mms.model_service_worker.MXNetModelServiceWorker.sigterm_handler` | دالة |
| `مس_موديل_سيرفيك_وركير_MX_نيت_موديل_سيرفيك_وركير_شغّل_سيرفير` | `mms.model_service_worker.MXNetModelServiceWorker.run_server` | دالة |
| `مس_موديل_سيرفيك_وركير_MX_نيت_موديل_سيرفيك_وركير_هاندل_كونيكتيون` | `mms.model_service_worker.MXNetModelServiceWorker.handle_connection` | دالة |
| `مس_موديل_لودير_ليجاسي_موديل_لودير` | `mms.model_loader.LegacyModelLoader` | دالة |
| `مس_موديل_لودير_ليجاسي_موديل_لودير_حمّل` | `mms.model_loader.LegacyModelLoader.load` | دالة |
| `مس_موديل_لودير_مس_موديل_لودير` | `mms.model_loader.MmsModelLoader` | دالة |
| `مس_موديل_لودير_مس_موديل_لودير_حمّل` | `mms.model_loader.MmsModelLoader.load` | دالة |
| `مس_موديل_لودير_مس_موديل_لودير_ونلود` | `mms.model_loader.MmsModelLoader.unload` | دالة |
| `مس_موديل_لودير_موديل_لودير` | `mms.model_loader.ModelLoader` | دالة |
| `مس_موديل_لودير_موديل_لودير_حمّل` | `mms.model_loader.ModelLoader.load` | دالة |
| `مس_موديل_لودير_موديل_لودير_فاكتوري` | `mms.model_loader.ModelLoaderFactory` | دالة |
| `مس_موديل_لودير_موديل_لودير_فاكتوري_جلب_موديل_لودير` | `mms.model_loader.ModelLoaderFactory.get_model_loader` | دالة |
| `مس_موديل_لودير_موديل_لودير_قائمة_موديل_سيرفيسيس` | `mms.model_loader.ModelLoader.list_model_services` | دالة |
| `مس_ميتريكس_بروسيس_ميموري_متري_تشيك_بروسيس_ميم_وساج` | `mms.metrics.process_memory_metric.check_process_mem_usage` | دالة |
| `مس_ميتريكس_بروسيس_ميموري_متري_جلب_كبو_وساج` | `mms.metrics.process_memory_metric.get_cpu_usage` | دالة |
| `مس_ميتريكس_ديمينسيون_ديمينسيون` | `mms.metrics.dimension.Dimension` | دالة |
| `مس_ميتريكس_ديمينسيون_ديمينسيون_إلى_قاموس` | `mms.metrics.dimension.Dimension.to_dict` | دالة |
| `مس_ميتريكس_سيستيم_ميتريكس_ديسك_افيلابل` | `mms.metrics.system_metrics.disk_available` | دالة |
| `مس_ميتريكس_سيستيم_ميتريكس_ديسك_وتيليزاتيون` | `mms.metrics.system_metrics.disk_utilization` | دالة |
| `مس_ميتريكس_سيستيم_ميتريكس_ديسك_وسيد` | `mms.metrics.system_metrics.disk_used` | دالة |
| `مس_ميتريكس_سيستيم_ميتريكس_كبو_وتيليزاتيون` | `mms.metrics.system_metrics.cpu_utilization` | دالة |
| `مس_ميتريكس_سيستيم_ميتريكس_كوليكت_كل` | `mms.metrics.system_metrics.collect_all` | دالة |
| `مس_ميتريكس_سيستيم_ميتريكس_ميموري_افيلابل` | `mms.metrics.system_metrics.memory_available` | دالة |
| `مس_ميتريكس_سيستيم_ميتريكس_ميموري_وتيليزاتيون` | `mms.metrics.system_metrics.memory_utilization` | دالة |
| `مس_ميتريكس_سيستيم_ميتريكس_ميموري_وسيد` | `mms.metrics.system_metrics.memory_used` | دالة |
| `مس_ميتريكس_متري_متري` | `mms.metrics.metric.Metric` | دالة |
| `مس_ميتريكس_متري_متري_إلى_قاموس` | `mms.metrics.metric.Metric.to_dict` | دالة |
| `مس_ميتريكس_متري_متري_حدّث` | `mms.metrics.metric.Metric.update` | دالة |
| `مس_ميتريكس_متري_ينكودير_متري_ينكودير` | `mms.metrics.metric_encoder.MetricEncoder` | دالة |
| `مس_ميتريكس_متري_ينكودير_متري_ينكودير_افتراضي` | `mms.metrics.metric_encoder.MetricEncoder.default` | دالة |
| `مس_ميتريكس_ميتريكس_ستور_ميتريكس_ستور` | `mms.metrics.metrics_store.MetricsStore` | دالة |
| `مس_ميتريكس_ميتريكس_ستور_ميتريكس_ستور_أضف_بيرسينت` | `mms.metrics.metrics_store.MetricsStore.add_percent` | دالة |
| `مس_ميتريكس_ميتريكس_ستور_ميتريكس_ستور_أضف_حجم` | `mms.metrics.metrics_store.MetricsStore.add_size` | دالة |
| `مس_ميتريكس_ميتريكس_ستور_ميتريكس_ستور_أضف_خطأ` | `mms.metrics.metrics_store.MetricsStore.add_error` | دالة |
| `مس_ميتريكس_ميتريكس_ستور_ميتريكس_ستور_أضف_كاونتير` | `mms.metrics.metrics_store.MetricsStore.add_counter` | دالة |
| `مس_ميتريكس_ميتريكس_ستور_ميتريكس_ستور_أضف_متري` | `mms.metrics.metrics_store.MetricsStore.add_metric` | دالة |
| `مس_ميتريكس_ميتريكس_ستور_ميتريكس_ستور_أضف_وقت` | `mms.metrics.metrics_store.MetricsStore.add_time` | دالة |
| `مس_ميتريكس_ونيت_ونيتس` | `mms.metrics.unit.Units` | دالة |
| `مس_وتيلس_تيميت_مزخرف_تيميت` | `mms.utils.timeit_decorator.timeit` | دالة |
| `مس_يكسبورت_موديل_مين` | `mms.export_model.main` | دالة |
| `مس_بروتوكول_وتف_ميساج_هاندلير_END_OF_LIST` | `mms.protocol.otf_message_handler.END_OF_LIST` | ثابت |
| `مس_بروتوكول_وتف_ميساج_هاندلير_LOAD_MSG` | `mms.protocol.otf_message_handler.LOAD_MSG` | ثابت |
| `مس_بروتوكول_وتف_ميساج_هاندلير_بريديكت_MSG` | `mms.protocol.otf_message_handler.PREDICT_MSG` | ثابت |
| `مس_بروتوكول_وتف_ميساج_هاندلير_ريسبونس` | `mms.protocol.otf_message_handler.RESPONSE` | ثابت |
| `مس_سيرفيك_بريديكتيون_متري` | `mms.service.PREDICTION_METRIC` | ثابت |
| `مس_موديل_سيرفيك_وركير_DEBUG` | `mms.model_service_worker.DEBUG` | ثابت |
| `مس_موديل_سيرفيك_وركير_MAX_فيلور_ثريشولد` | `mms.model_service_worker.MAX_FAILURE_THRESHOLD` | ثابت |
| `مس_موديل_سيرفيك_وركير_سوكيت_اكسيبت_مهلة` | `mms.model_service_worker.SOCKET_ACCEPT_TIMEOUT` | ثابت |
