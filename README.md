Last updated: 2026-12-27

# مكتبة bank_statement_separator للغة APL

مكتبة bank_statement_separator للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bank_statement_separator`.

## التثبيت

```
عمار مكتبة تحميل bank_statement_separator
```

أو من داخل مشروعك:

```apl
استورد bank_statement_separator
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bank_statement_separator`، فلازم تكون متسطبة:

```
pip install bank-statement-separator
```

## الكلمات اللي بتضيفها

**131 عنصراً عربياً** (الدوال: 123، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_إعداد_إعداد` | `bank_statement_separator.config.Config` | دالة |
| `مكتبة_إعداد_إعداد_فاليدات_ابي_مفتاح` | `bank_statement_separator.config.Config.validate_api_key` | دالة |
| `مكتبة_إعداد_إعداد_فاليدات_سجل_ليفيل` | `bank_statement_separator.config.Config.validate_log_level` | دالة |
| `مكتبة_إعداد_إعداد_فاليدات_لم_بروفيدير` | `bank_statement_separator.config.Config.validate_llm_provider` | دالة |
| `مكتبة_إعداد_إعداد_فاليدات_مقطع_وفيرلاب` | `bank_statement_separator.config.Config.validate_chunk_overlap` | دالة |
| `مكتبة_إعداد_إعداد_فاليدات_وبيني_موديل` | `bank_statement_separator.config.Config.validate_openai_model` | دالة |
| `مكتبة_إعداد_حمّل_إعداد` | `bank_statement_separator.config.load_config` | دالة |
| `مكتبة_إعداد_فاليدات_ملف_اكسيس` | `bank_statement_separator.config.validate_file_access` | دالة |
| `مكتبة_إعداد_فاليدات_ينف_ملف` | `bank_statement_separator.config.validate_env_file` | دالة |
| `مكتبة_إعداد_ينسور_ديريكتوريس` | `bank_statement_separator.config.ensure_directories` | دالة |
| `مكتبة_لم_أساس_LLM_بروفيدير` | `bank_statement_separator.llm.base.LLMProvider` | دالة |
| `مكتبة_لم_أساس_LLM_بروفيدير_اناليز_باونداريس` | `bank_statement_separator.llm.base.LLMProvider.analyze_boundaries` | دالة |
| `مكتبة_لم_أساس_LLM_بروفيدير_جلب_معلومات` | `bank_statement_separator.llm.base.LLMProvider.get_info` | دالة |
| `مكتبة_لم_أساس_LLM_بروفيدير_خطأ` | `bank_statement_separator.llm.base.LLMProviderError` | دالة |
| `مكتبة_لم_أساس_LLM_بروفيدير_هل_افيلابل` | `bank_statement_separator.llm.base.LLMProvider.is_available` | دالة |
| `مكتبة_لم_أساس_LLM_بروفيدير_يكستراكت_ميتاداتا` | `bank_statement_separator.llm.base.LLMProvider.extract_metadata` | دالة |
| `مكتبة_لم_أساس_باونداري_نتيجة` | `bank_statement_separator.llm.base.BoundaryResult` | دالة |
| `مكتبة_لم_أساس_ميتاداتا_نتيجة` | `bank_statement_separator.llm.base.MetadataResult` | دالة |
| `مكتبة_لم_فاكتوري_LLM_بروفيدير_فاكتوري` | `bank_statement_separator.llm.factory.LLMProviderFactory` | دالة |
| `مكتبة_لم_فاكتوري_LLM_بروفيدير_فاكتوري_إنشاء_بروفيدير` | `bank_statement_separator.llm.factory.LLMProviderFactory.create_provider` | دالة |
| `مكتبة_لم_فاكتوري_LLM_بروفيدير_فاكتوري_إنشاء_فروم_إعداد` | `bank_statement_separator.llm.factory.LLMProviderFactory.create_from_config` | دالة |
| `مكتبة_لم_فاكتوري_LLM_بروفيدير_فاكتوري_جلب_افيلابل_بروفيديرس` | `bank_statement_separator.llm.factory.LLMProviderFactory.get_available_providers` | دالة |
| `مكتبة_لم_فاكتوري_LLM_بروفيدير_فاكتوري_ريجيستير_بروفيدير` | `bank_statement_separator.llm.factory.LLMProviderFactory.register_provider` | دالة |
| `مكتبة_لم_وبيني_بروفيدير_افتح_AI_بروفيدير` | `bank_statement_separator.llm.openai_provider.OpenAIProvider` | دالة |
| `مكتبة_لم_وبيني_بروفيدير_افتح_AI_بروفيدير_اناليز_باونداريس` | `bank_statement_separator.llm.openai_provider.OpenAIProvider.analyze_boundaries` | دالة |
| `مكتبة_لم_وبيني_بروفيدير_افتح_AI_بروفيدير_هل_افيلابل` | `bank_statement_separator.llm.openai_provider.OpenAIProvider.is_available` | دالة |
| `مكتبة_لم_وبيني_بروفيدير_افتح_AI_بروفيدير_يكستراكت_ميتاداتا` | `bank_statement_separator.llm.openai_provider.OpenAIProvider.extract_metadata` | دالة |
| `مكتبة_لم_وبيني_بروفيدير_ستاتيمينت_باونداريس` | `bank_statement_separator.llm.openai_provider.StatementBoundaries` | دالة |
| `مكتبة_لم_وبيني_بروفيدير_ستاتيمينت_ميتاداتا` | `bank_statement_separator.llm.openai_provider.StatementMetadata` | دالة |
| `مكتبة_لم_ولاما_بروفيدير_ولاما_بروفيدير` | `bank_statement_separator.llm.ollama_provider.OllamaProvider` | دالة |
| `مكتبة_لم_ولاما_بروفيدير_ولاما_بروفيدير_اناليز_باونداريس` | `bank_statement_separator.llm.ollama_provider.OllamaProvider.analyze_boundaries` | دالة |
| `مكتبة_لم_ولاما_بروفيدير_ولاما_بروفيدير_جلب_معلومات` | `bank_statement_separator.llm.ollama_provider.OllamaProvider.get_info` | دالة |
| `مكتبة_لم_ولاما_بروفيدير_ولاما_بروفيدير_هل_افيلابل` | `bank_statement_separator.llm.ollama_provider.OllamaProvider.is_available` | دالة |
| `مكتبة_لم_ولاما_بروفيدير_ولاما_بروفيدير_يكستراكت_ميتاداتا` | `bank_statement_separator.llm.ollama_provider.OllamaProvider.extract_metadata` | دالة |
| `مكتبة_مين_ديسبلي_إعداد_سوماري` | `bank_statement_separator.main.display_config_summary` | دالة |
| `مكتبة_مين_ديسبلي_بابيرليس_دوكومينتس` | `bank_statement_separator.main.display_paperless_documents` | دالة |
| `مكتبة_مين_ديسبلي_بابيرليس_ريسولتس` | `bank_statement_separator.main.display_paperless_results` | دالة |
| `مكتبة_مين_ديسبلي_بابيرليس_كويري_إعداد` | `bank_statement_separator.main.display_paperless_query_config` | دالة |
| `مكتبة_مين_ديسبلي_بانير` | `bank_statement_separator.main.display_banner` | دالة |
| `مكتبة_مين_ديسبلي_ريسولتس` | `bank_statement_separator.main.display_results` | دالة |
| `مكتبة_مين_شغّل_اناليسيس_فقط` | `bank_statement_separator.main.run_analysis_only` | دالة |
| `مكتبة_مين_شغّل_فول_وركفلو` | `bank_statement_separator.main.run_full_workflow` | دالة |
| `مكتبة_نوديس_لم_اناليزير_LLM_اناليزير` | `bank_statement_separator.nodes.llm_analyzer.LLMAnalyzer` | دالة |
| `مكتبة_نوديس_لم_اناليزير_LLM_اناليزير_ديتيكت_ستاتيمينت_باونداريس` | `bank_statement_separator.nodes.llm_analyzer.LLMAnalyzer.detect_statement_boundaries` | دالة |
| `مكتبة_نوديس_لم_اناليزير_LLM_اناليزير_يكستراكت_ميتاداتا` | `bank_statement_separator.nodes.llm_analyzer.LLMAnalyzer.extract_metadata` | دالة |
| `مكتبة_نوديس_لم_اناليزير_باونداري_ديتيكتيون_نتيجة` | `bank_statement_separator.nodes.llm_analyzer.BoundaryDetectionResult` | دالة |
| `مكتبة_نوديس_لم_اناليزير_ستاتيمينت_باونداري` | `bank_statement_separator.nodes.llm_analyzer.StatementBoundary` | دالة |
| `مكتبة_نوديس_لم_اناليزير_ستاتيمينت_ميتاداتا` | `bank_statement_separator.nodes.llm_analyzer.StatementMetadata` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت` | `bank_statement_separator.utils.paperless_client.PaperlessClient` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_ابلي_تاجس_إلى_دوكومينت` | `bank_statement_separator.utils.paperless_client.PaperlessClient.apply_tags_to_document` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_بول_تاسك_كومبليتيون` | `bank_statement_separator.utils.paperless_client.PaperlessClient.poll_task_completion` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_تيست_كونيكتيون` | `bank_statement_separator.utils.paperless_client.PaperlessClient.test_connection` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_جد_دوكومينت_حسب_تيتل_باتيرن` | `bank_statement_separator.utils.paperless_client.PaperlessClient.find_document_by_title_pattern` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_دونلود_دوكومينت` | `bank_statement_separator.utils.paperless_client.PaperlessClient.download_document` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_دونلود_مولتيبل_دوكومينتس` | `bank_statement_separator.utils.paperless_client.PaperlessClient.download_multiple_documents` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_شاولد_مارك_ينبوت_دوكومينت_بروسيسيد` | `bank_statement_separator.utils.paperless_client.PaperlessClient.should_mark_input_document_processed` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_كويري_دوكومينتس` | `bank_statement_separator.utils.paperless_client.PaperlessClient.query_documents` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_كويري_دوكومينتس_حسب_تاجس` | `bank_statement_separator.utils.paperless_client.PaperlessClient.query_documents_by_tags` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_كويري_دوكومينتس_حسب_دوكومينت_نوع` | `bank_statement_separator.utils.paperless_client.PaperlessClient.query_documents_by_document_type` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_كويري_دوكومينتس_حسب_كوريسبوندينت` | `bank_statement_separator.utils.paperless_client.PaperlessClient.query_documents_by_correspondent` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_مارك_مولتيبل_ينبوت_دوكومينتس_بروسيسيد` | `bank_statement_separator.utils.paperless_client.PaperlessClient.mark_multiple_input_documents_processed` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_مارك_ينبوت_دوكومينت_بروسيسيد` | `bank_statement_separator.utils.paperless_client.PaperlessClient.mark_input_document_processed` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_هل_ينابليد` | `bank_statement_separator.utils.paperless_client.PaperlessClient.is_enabled` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_وبلود_دوكومينت` | `bank_statement_separator.utils.paperless_client.PaperlessClient.upload_document` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_وبلود_مولتيبل_دوكومينتس` | `bank_statement_separator.utils.paperless_client.PaperlessClient.upload_multiple_documents` | دالة |
| `مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_وبلود_خطأ` | `bank_statement_separator.utils.paperless_client.PaperlessUploadError` | دالة |
| `مكتبة_وتيلس_بدف_بروسيسور_PDF_باج` | `bank_statement_separator.utils.pdf_processor.PDFPage` | دالة |
| `مكتبة_وتيلس_بدف_بروسيسور_PDF_بروسيسور` | `bank_statement_separator.utils.pdf_processor.PDFProcessor` | دالة |
| `مكتبة_وتيلس_بدف_بروسيسور_PDF_بروسيسور_جلب_باج_نص` | `bank_statement_separator.utils.pdf_processor.PDFProcessor.get_page_text` | دالة |
| `مكتبة_وتيلس_بدف_بروسيسور_PDF_بروسيسور_جلب_دوكومينت_معلومات` | `bank_statement_separator.utils.pdf_processor.PDFProcessor.get_document_info` | دالة |
| `مكتبة_وتيلس_بدف_بروسيسور_PDF_بروسيسور_فاليدات_بدف` | `bank_statement_separator.utils.pdf_processor.PDFProcessor.validate_pdf` | دالة |
| `مكتبة_وتيلس_بدف_بروسيسور_PDF_بروسيسور_قسّم_بدف_حسب_باجيس` | `bank_statement_separator.utils.pdf_processor.PDFProcessor.split_pdf_by_pages` | دالة |
| `مكتبة_وتيلس_بدف_بروسيسور_PDF_بروسيسور_يكستراكت_باج_مدى` | `bank_statement_separator.utils.pdf_processor.PDFProcessor.extract_page_range` | دالة |
| `مكتبة_وتيلس_بدف_بروسيسور_PDF_بروسيسور_يكستراكت_نص_فروم_بدف` | `bank_statement_separator.utils.pdf_processor.PDFProcessor.extract_text_from_pdf` | دالة |
| `مكتبة_وتيلس_بدف_بروسيسور_PDF_دوكومينت` | `bank_statement_separator.utils.pdf_processor.PDFDocument` | دالة |
| `مكتبة_وتيلس_تسجيل_سيتوب_اوديت_لوجير` | `bank_statement_separator.utils.logging_setup.AuditLogger` | دالة |
| `مكتبة_وتيلس_تسجيل_سيتوب_اوديت_لوجير_سجل_بروسيسينج_بدء` | `bank_statement_separator.utils.logging_setup.AuditLogger.log_processing_start` | دالة |
| `مكتبة_وتيلس_تسجيل_سيتوب_اوديت_لوجير_سجل_بروسيسينج_خطأ` | `bank_statement_separator.utils.logging_setup.AuditLogger.log_processing_error` | دالة |
| `مكتبة_وتيلس_تسجيل_سيتوب_اوديت_لوجير_سجل_بروسيسينج_كومبليت` | `bank_statement_separator.utils.logging_setup.AuditLogger.log_processing_complete` | دالة |
| `مكتبة_وتيلس_تسجيل_سيتوب_اوديت_لوجير_سجل_سيكوريتي_يفينت` | `bank_statement_separator.utils.logging_setup.AuditLogger.log_security_event` | دالة |
| `مكتبة_وتيلس_تسجيل_سيتوب_اوديت_لوجير_سجل_لم_ابي_استدعاء` | `bank_statement_separator.utils.logging_setup.AuditLogger.log_llm_api_call` | دالة |
| `مكتبة_وتيلس_تسجيل_سيتوب_اوديت_لوجير_سجل_ملف_اكسيس` | `bank_statement_separator.utils.logging_setup.AuditLogger.log_file_access` | دالة |
| `مكتبة_وتيلس_تسجيل_سيتوب_سيتوب_تسجيل` | `bank_statement_separator.utils.logging_setup.setup_logging` | دالة |
| `مكتبة_وتيلس_خطأ_تاجير_خطأ_تاجير` | `bank_statement_separator.utils.error_tagger.ErrorTagger` | دالة |
| `مكتبة_وتيلس_خطأ_تاجير_خطأ_تاجير_إنشاء_خطأ_سوماري` | `bank_statement_separator.utils.error_tagger.ErrorTagger.create_error_summary` | دالة |
| `مكتبة_وتيلس_خطأ_تاجير_خطأ_تاجير_ابلي_خطأ_تاجس` | `bank_statement_separator.utils.error_tagger.ErrorTagger.apply_error_tags` | دالة |
| `مكتبة_وتيلس_خطأ_ديتيكتور_بروسيسينج_خطأ` | `bank_statement_separator.utils.error_detector.ProcessingError` | دالة |
| `مكتبة_وتيلس_خطأ_ديتيكتور_خطأ_ديتيكتور` | `bank_statement_separator.utils.error_detector.ErrorDetector` | دالة |
| `مكتبة_وتيلس_خطأ_ديتيكتور_خطأ_ديتيكتور_ديتيكت_يرورس` | `bank_statement_separator.utils.error_detector.ErrorDetector.detect_errors` | دالة |
| `مكتبة_وتيلس_خطأ_ديتيكتور_خطأ_ديتيكتور_شاولد_تاج_يرورس` | `bank_statement_separator.utils.error_detector.ErrorDetector.should_tag_errors` | دالة |
| `مكتبة_وتيلس_خطأ_هاندلير_بروسيسينج_خطأ` | `bank_statement_separator.utils.error_handler.ProcessingError` | دالة |
| `مكتبة_وتيلس_خطأ_هاندلير_ترانسينت_بروسيسينج_خطأ` | `bank_statement_separator.utils.error_handler.TransientProcessingError` | دالة |
| `مكتبة_وتيلس_خطأ_هاندلير_خطأ_سيفيريتي` | `bank_statement_separator.utils.error_handler.ErrorSeverity` | دالة |
| `مكتبة_وتيلس_خطأ_هاندلير_خطأ_هاندلير` | `bank_statement_separator.utils.error_handler.ErrorHandler` | دالة |
| `مكتبة_وتيلس_خطأ_هاندلير_خطأ_هاندلير_جلب_كوارانتين_سوماري` | `bank_statement_separator.utils.error_handler.ErrorHandler.get_quarantine_summary` | دالة |
| `مكتبة_وتيلس_خطأ_هاندلير_خطأ_هاندلير_فاليدات_دوكومينت_فورمات` | `bank_statement_separator.utils.error_handler.ErrorHandler.validate_document_format` | دالة |
| `مكتبة_وتيلس_خطأ_هاندلير_خطأ_هاندلير_كلينوب_بارتيال_اوتبوتس` | `bank_statement_separator.utils.error_handler.ErrorHandler.cleanup_partial_outputs` | دالة |
| `مكتبة_وتيلس_خطأ_هاندلير_خطأ_هاندلير_موف_إلى_كوارانتين` | `bank_statement_separator.utils.error_handler.ErrorHandler.move_to_quarantine` | دالة |
| `مكتبة_وتيلس_خطأ_هاندلير_خطأ_هاندلير_هاندل_بروسيسينج_ويث_إعادة_محاولة` | `bank_statement_separator.utils.error_handler.ErrorHandler.handle_processing_with_retry` | دالة |
| `مكتبة_وتيلس_خطأ_هاندلير_خطأ_هاندلير_هاندل_فاليداتيون_فيلور` | `bank_statement_separator.utils.error_handler.ErrorHandler.handle_validation_failure` | دالة |
| `مكتبة_وتيلس_خطأ_هاندلير_فاليداتيون_خطأ` | `bank_statement_separator.utils.error_handler.ValidationError` | دالة |
| `مكتبة_وتيلس_خطأ_هاندلير_كريتيكال_بروسيسينج_خطأ` | `bank_statement_separator.utils.error_handler.CriticalProcessingError` | دالة |
| `مكتبة_وتيلس_معدل_ليميتير_باكوف_ستراتيجي` | `bank_statement_separator.utils.rate_limiter.BackoffStrategy` | دالة |
| `مكتبة_وتيلس_معدل_ليميتير_باكوف_ستراتيجي_كالكولات_باكوف_تأخير` | `bank_statement_separator.utils.rate_limiter.BackoffStrategy.calculate_backoff_delay` | دالة |
| `مكتبة_وتيلس_معدل_ليميتير_باكوف_ستراتيجي_يكسيكوت_ويث_باكوف` | `bank_statement_separator.utils.rate_limiter.BackoffStrategy.execute_with_backoff` | دالة |
| `مكتبة_وتيلس_معدل_ليميتير_حمّل_معدل_حد_إعداد_فروم_ينف` | `bank_statement_separator.utils.rate_limiter.load_rate_limit_config_from_env` | دالة |
| `مكتبة_وتيلس_معدل_ليميتير_معدل_حد_إعداد` | `bank_statement_separator.utils.rate_limiter.RateLimitConfig` | دالة |
| `مكتبة_وتيلس_معدل_ليميتير_معدل_ليميتير` | `bank_statement_separator.utils.rate_limiter.RateLimiter` | دالة |
| `مكتبة_وتيلس_معدل_ليميتير_معدل_ليميتير_اكوير` | `bank_statement_separator.utils.rate_limiter.RateLimiter.acquire` | دالة |
| `مكتبة_وتيلس_معدل_ليميتير_معدل_ليميتير_جلب_إحصاءات` | `bank_statement_separator.utils.rate_limiter.RateLimiter.get_stats` | دالة |
| `مكتبة_وتيلس_نص_ترونكات_نص` | `bank_statement_separator.utils.text.truncate_text` | دالة |
| `مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_اليرت` | `bank_statement_separator.utils.hallucination_detector.HallucinationAlert` | دالة |
| `مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_ديتيكتور` | `bank_statement_separator.utils.hallucination_detector.HallucinationDetector` | دالة |
| `مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_ديتيكتور_جلب_هالوسيناتيون_سوماري` | `bank_statement_separator.utils.hallucination_detector.HallucinationDetector.get_hallucination_summary` | دالة |
| `مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_ديتيكتور_سجل_هالوسيناتيون_اليرتس` | `bank_statement_separator.utils.hallucination_detector.HallucinationDetector.log_hallucination_alerts` | دالة |
| `مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_ديتيكتور_شاولد_ريجيكت_ريسبونس` | `bank_statement_separator.utils.hallucination_detector.HallucinationDetector.should_reject_response` | دالة |
| `مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_ديتيكتور_فاليدات_باونداري_ريسبونس` | `bank_statement_separator.utils.hallucination_detector.HallucinationDetector.validate_boundary_response` | دالة |
| `مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_ديتيكتور_فاليدات_ميتاداتا_ريسبونس` | `bank_statement_separator.utils.hallucination_detector.HallucinationDetector.validate_metadata_response` | دالة |
| `مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_نوع` | `bank_statement_separator.utils.hallucination_detector.HallucinationType` | دالة |
| `مكتبة_وركفلو_بانك_ستاتيمينت_وركفلو` | `bank_statement_separator.workflow.BankStatementWorkflow` | دالة |
| `مكتبة_وركفلو_بانك_ستاتيمينت_وركفلو_شغّل` | `bank_statement_separator.workflow.BankStatementWorkflow.run` | دالة |
| `مكتبة_وركفلو_ستاتيمينت_باونداري` | `bank_statement_separator.workflow.StatementBoundary` | دالة |
| `مكتبة_وركفلو_وركفلو_حالة` | `bank_statement_separator.workflow.WorkflowState` | دالة |
| `مكتبة_مين_ENV_HELP_افتراضي_MAX_طول` | `bank_statement_separator.main.ENV_HELP_DEFAULT_MAX_LENGTH` | ثابت |
| `مكتبة_مين_ENV_HELP_ديسكريبتيون_MAX_طول` | `bank_statement_separator.main.ENV_HELP_DESCRIPTION_MAX_LENGTH` | ثابت |
| `مكتبة_وتيلس_خطأ_ديتيكتور_MAX_PAGES_PER_ستاتيمينت` | `bank_statement_separator.utils.error_detector.MAX_PAGES_PER_STATEMENT` | ثابت |
| `مكتبة_وتيلس_خطأ_ديتيكتور_MIN_PAGES_PER_ستاتيمينت` | `bank_statement_separator.utils.error_detector.MIN_PAGES_PER_STATEMENT` | ثابت |
| `مكتبة_وتيلس_خطأ_ديتيكتور_فالباك_اكاونت_بريفيكس` | `bank_statement_separator.utils.error_detector.FALLBACK_ACCOUNT_PREFIX` | ثابت |
| `مكتبة_وركفلو_END` | `bank_statement_separator.workflow.END` | ثابت |
| `مكتبة_ينف_هيلب_ينف_هيلب_إعداد_ENV_HELP_افتراضي_MAX_طول` | `bank_statement_separator.env_help.env_help_config.ENV_HELP_DEFAULT_MAX_LENGTH` | ثابت |
| `مكتبة_ينف_هيلب_ينف_هيلب_إعداد_ENV_HELP_ديسكريبتيون_MAX_طول` | `bank_statement_separator.env_help.env_help_config.ENV_HELP_DESCRIPTION_MAX_LENGTH` | ثابت |
