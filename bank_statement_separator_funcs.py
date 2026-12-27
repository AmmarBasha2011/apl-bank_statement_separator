"""مولّد تلقائياً — مكتبة bank_statement_separator لـ APL.

مكتبة bank_statement_separator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bank_statement_separator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BANK_STATEMENT_SEPARATOR_FUNCS = {
    "مكتبة_إعداد_إعداد": "bank_statement_separator.config.Config",
    "مكتبة_إعداد_إعداد_فاليدات_ابي_مفتاح": "bank_statement_separator.config.Config.validate_api_key",
    "مكتبة_إعداد_إعداد_فاليدات_سجل_ليفيل": "bank_statement_separator.config.Config.validate_log_level",
    "مكتبة_إعداد_إعداد_فاليدات_لم_بروفيدير": "bank_statement_separator.config.Config.validate_llm_provider",
    "مكتبة_إعداد_إعداد_فاليدات_مقطع_وفيرلاب": "bank_statement_separator.config.Config.validate_chunk_overlap",
    "مكتبة_إعداد_إعداد_فاليدات_وبيني_موديل": "bank_statement_separator.config.Config.validate_openai_model",
    "مكتبة_إعداد_حمّل_إعداد": "bank_statement_separator.config.load_config",
    "مكتبة_إعداد_فاليدات_ملف_اكسيس": "bank_statement_separator.config.validate_file_access",
    "مكتبة_إعداد_فاليدات_ينف_ملف": "bank_statement_separator.config.validate_env_file",
    "مكتبة_إعداد_ينسور_ديريكتوريس": "bank_statement_separator.config.ensure_directories",
    "مكتبة_لم_أساس_LLM_بروفيدير": "bank_statement_separator.llm.base.LLMProvider",
    "مكتبة_لم_أساس_LLM_بروفيدير_اناليز_باونداريس": "bank_statement_separator.llm.base.LLMProvider.analyze_boundaries",
    "مكتبة_لم_أساس_LLM_بروفيدير_جلب_معلومات": "bank_statement_separator.llm.base.LLMProvider.get_info",
    "مكتبة_لم_أساس_LLM_بروفيدير_خطأ": "bank_statement_separator.llm.base.LLMProviderError",
    "مكتبة_لم_أساس_LLM_بروفيدير_هل_افيلابل": "bank_statement_separator.llm.base.LLMProvider.is_available",
    "مكتبة_لم_أساس_LLM_بروفيدير_يكستراكت_ميتاداتا": "bank_statement_separator.llm.base.LLMProvider.extract_metadata",
    "مكتبة_لم_أساس_باونداري_نتيجة": "bank_statement_separator.llm.base.BoundaryResult",
    "مكتبة_لم_أساس_ميتاداتا_نتيجة": "bank_statement_separator.llm.base.MetadataResult",
    "مكتبة_لم_فاكتوري_LLM_بروفيدير_فاكتوري": "bank_statement_separator.llm.factory.LLMProviderFactory",
    "مكتبة_لم_فاكتوري_LLM_بروفيدير_فاكتوري_إنشاء_بروفيدير": "bank_statement_separator.llm.factory.LLMProviderFactory.create_provider",
    "مكتبة_لم_فاكتوري_LLM_بروفيدير_فاكتوري_إنشاء_فروم_إعداد": "bank_statement_separator.llm.factory.LLMProviderFactory.create_from_config",
    "مكتبة_لم_فاكتوري_LLM_بروفيدير_فاكتوري_جلب_افيلابل_بروفيديرس": "bank_statement_separator.llm.factory.LLMProviderFactory.get_available_providers",
    "مكتبة_لم_فاكتوري_LLM_بروفيدير_فاكتوري_ريجيستير_بروفيدير": "bank_statement_separator.llm.factory.LLMProviderFactory.register_provider",
    "مكتبة_لم_وبيني_بروفيدير_افتح_AI_بروفيدير": "bank_statement_separator.llm.openai_provider.OpenAIProvider",
    "مكتبة_لم_وبيني_بروفيدير_افتح_AI_بروفيدير_اناليز_باونداريس": "bank_statement_separator.llm.openai_provider.OpenAIProvider.analyze_boundaries",
    "مكتبة_لم_وبيني_بروفيدير_افتح_AI_بروفيدير_هل_افيلابل": "bank_statement_separator.llm.openai_provider.OpenAIProvider.is_available",
    "مكتبة_لم_وبيني_بروفيدير_افتح_AI_بروفيدير_يكستراكت_ميتاداتا": "bank_statement_separator.llm.openai_provider.OpenAIProvider.extract_metadata",
    "مكتبة_لم_وبيني_بروفيدير_ستاتيمينت_باونداريس": "bank_statement_separator.llm.openai_provider.StatementBoundaries",
    "مكتبة_لم_وبيني_بروفيدير_ستاتيمينت_ميتاداتا": "bank_statement_separator.llm.openai_provider.StatementMetadata",
    "مكتبة_لم_ولاما_بروفيدير_ولاما_بروفيدير": "bank_statement_separator.llm.ollama_provider.OllamaProvider",
    "مكتبة_لم_ولاما_بروفيدير_ولاما_بروفيدير_اناليز_باونداريس": "bank_statement_separator.llm.ollama_provider.OllamaProvider.analyze_boundaries",
    "مكتبة_لم_ولاما_بروفيدير_ولاما_بروفيدير_جلب_معلومات": "bank_statement_separator.llm.ollama_provider.OllamaProvider.get_info",
    "مكتبة_لم_ولاما_بروفيدير_ولاما_بروفيدير_هل_افيلابل": "bank_statement_separator.llm.ollama_provider.OllamaProvider.is_available",
    "مكتبة_لم_ولاما_بروفيدير_ولاما_بروفيدير_يكستراكت_ميتاداتا": "bank_statement_separator.llm.ollama_provider.OllamaProvider.extract_metadata",
    "مكتبة_مين_ديسبلي_إعداد_سوماري": "bank_statement_separator.main.display_config_summary",
    "مكتبة_مين_ديسبلي_بابيرليس_دوكومينتس": "bank_statement_separator.main.display_paperless_documents",
    "مكتبة_مين_ديسبلي_بابيرليس_ريسولتس": "bank_statement_separator.main.display_paperless_results",
    "مكتبة_مين_ديسبلي_بابيرليس_كويري_إعداد": "bank_statement_separator.main.display_paperless_query_config",
    "مكتبة_مين_ديسبلي_بانير": "bank_statement_separator.main.display_banner",
    "مكتبة_مين_ديسبلي_ريسولتس": "bank_statement_separator.main.display_results",
    "مكتبة_مين_شغّل_اناليسيس_فقط": "bank_statement_separator.main.run_analysis_only",
    "مكتبة_مين_شغّل_فول_وركفلو": "bank_statement_separator.main.run_full_workflow",
    "مكتبة_نوديس_لم_اناليزير_LLM_اناليزير": "bank_statement_separator.nodes.llm_analyzer.LLMAnalyzer",
    "مكتبة_نوديس_لم_اناليزير_LLM_اناليزير_ديتيكت_ستاتيمينت_باونداريس": "bank_statement_separator.nodes.llm_analyzer.LLMAnalyzer.detect_statement_boundaries",
    "مكتبة_نوديس_لم_اناليزير_LLM_اناليزير_يكستراكت_ميتاداتا": "bank_statement_separator.nodes.llm_analyzer.LLMAnalyzer.extract_metadata",
    "مكتبة_نوديس_لم_اناليزير_باونداري_ديتيكتيون_نتيجة": "bank_statement_separator.nodes.llm_analyzer.BoundaryDetectionResult",
    "مكتبة_نوديس_لم_اناليزير_ستاتيمينت_باونداري": "bank_statement_separator.nodes.llm_analyzer.StatementBoundary",
    "مكتبة_نوديس_لم_اناليزير_ستاتيمينت_ميتاداتا": "bank_statement_separator.nodes.llm_analyzer.StatementMetadata",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت": "bank_statement_separator.utils.paperless_client.PaperlessClient",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_ابلي_تاجس_إلى_دوكومينت": "bank_statement_separator.utils.paperless_client.PaperlessClient.apply_tags_to_document",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_بول_تاسك_كومبليتيون": "bank_statement_separator.utils.paperless_client.PaperlessClient.poll_task_completion",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_تيست_كونيكتيون": "bank_statement_separator.utils.paperless_client.PaperlessClient.test_connection",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_جد_دوكومينت_حسب_تيتل_باتيرن": "bank_statement_separator.utils.paperless_client.PaperlessClient.find_document_by_title_pattern",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_دونلود_دوكومينت": "bank_statement_separator.utils.paperless_client.PaperlessClient.download_document",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_دونلود_مولتيبل_دوكومينتس": "bank_statement_separator.utils.paperless_client.PaperlessClient.download_multiple_documents",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_شاولد_مارك_ينبوت_دوكومينت_بروسيسيد": "bank_statement_separator.utils.paperless_client.PaperlessClient.should_mark_input_document_processed",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_كويري_دوكومينتس": "bank_statement_separator.utils.paperless_client.PaperlessClient.query_documents",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_كويري_دوكومينتس_حسب_تاجس": "bank_statement_separator.utils.paperless_client.PaperlessClient.query_documents_by_tags",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_كويري_دوكومينتس_حسب_دوكومينت_نوع": "bank_statement_separator.utils.paperless_client.PaperlessClient.query_documents_by_document_type",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_كويري_دوكومينتس_حسب_كوريسبوندينت": "bank_statement_separator.utils.paperless_client.PaperlessClient.query_documents_by_correspondent",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_مارك_مولتيبل_ينبوت_دوكومينتس_بروسيسيد": "bank_statement_separator.utils.paperless_client.PaperlessClient.mark_multiple_input_documents_processed",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_مارك_ينبوت_دوكومينت_بروسيسيد": "bank_statement_separator.utils.paperless_client.PaperlessClient.mark_input_document_processed",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_هل_ينابليد": "bank_statement_separator.utils.paperless_client.PaperlessClient.is_enabled",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_وبلود_دوكومينت": "bank_statement_separator.utils.paperless_client.PaperlessClient.upload_document",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_كلينت_وبلود_مولتيبل_دوكومينتس": "bank_statement_separator.utils.paperless_client.PaperlessClient.upload_multiple_documents",
    "مكتبة_وتيلس_بابيرليس_كلينت_بابيرليس_وبلود_خطأ": "bank_statement_separator.utils.paperless_client.PaperlessUploadError",
    "مكتبة_وتيلس_بدف_بروسيسور_PDF_باج": "bank_statement_separator.utils.pdf_processor.PDFPage",
    "مكتبة_وتيلس_بدف_بروسيسور_PDF_بروسيسور": "bank_statement_separator.utils.pdf_processor.PDFProcessor",
    "مكتبة_وتيلس_بدف_بروسيسور_PDF_بروسيسور_جلب_باج_نص": "bank_statement_separator.utils.pdf_processor.PDFProcessor.get_page_text",
    "مكتبة_وتيلس_بدف_بروسيسور_PDF_بروسيسور_جلب_دوكومينت_معلومات": "bank_statement_separator.utils.pdf_processor.PDFProcessor.get_document_info",
    "مكتبة_وتيلس_بدف_بروسيسور_PDF_بروسيسور_فاليدات_بدف": "bank_statement_separator.utils.pdf_processor.PDFProcessor.validate_pdf",
    "مكتبة_وتيلس_بدف_بروسيسور_PDF_بروسيسور_قسّم_بدف_حسب_باجيس": "bank_statement_separator.utils.pdf_processor.PDFProcessor.split_pdf_by_pages",
    "مكتبة_وتيلس_بدف_بروسيسور_PDF_بروسيسور_يكستراكت_باج_مدى": "bank_statement_separator.utils.pdf_processor.PDFProcessor.extract_page_range",
    "مكتبة_وتيلس_بدف_بروسيسور_PDF_بروسيسور_يكستراكت_نص_فروم_بدف": "bank_statement_separator.utils.pdf_processor.PDFProcessor.extract_text_from_pdf",
    "مكتبة_وتيلس_بدف_بروسيسور_PDF_دوكومينت": "bank_statement_separator.utils.pdf_processor.PDFDocument",
    "مكتبة_وتيلس_تسجيل_سيتوب_اوديت_لوجير": "bank_statement_separator.utils.logging_setup.AuditLogger",
    "مكتبة_وتيلس_تسجيل_سيتوب_اوديت_لوجير_سجل_بروسيسينج_بدء": "bank_statement_separator.utils.logging_setup.AuditLogger.log_processing_start",
    "مكتبة_وتيلس_تسجيل_سيتوب_اوديت_لوجير_سجل_بروسيسينج_خطأ": "bank_statement_separator.utils.logging_setup.AuditLogger.log_processing_error",
    "مكتبة_وتيلس_تسجيل_سيتوب_اوديت_لوجير_سجل_بروسيسينج_كومبليت": "bank_statement_separator.utils.logging_setup.AuditLogger.log_processing_complete",
    "مكتبة_وتيلس_تسجيل_سيتوب_اوديت_لوجير_سجل_سيكوريتي_يفينت": "bank_statement_separator.utils.logging_setup.AuditLogger.log_security_event",
    "مكتبة_وتيلس_تسجيل_سيتوب_اوديت_لوجير_سجل_لم_ابي_استدعاء": "bank_statement_separator.utils.logging_setup.AuditLogger.log_llm_api_call",
    "مكتبة_وتيلس_تسجيل_سيتوب_اوديت_لوجير_سجل_ملف_اكسيس": "bank_statement_separator.utils.logging_setup.AuditLogger.log_file_access",
    "مكتبة_وتيلس_تسجيل_سيتوب_سيتوب_تسجيل": "bank_statement_separator.utils.logging_setup.setup_logging",
    "مكتبة_وتيلس_خطأ_تاجير_خطأ_تاجير": "bank_statement_separator.utils.error_tagger.ErrorTagger",
    "مكتبة_وتيلس_خطأ_تاجير_خطأ_تاجير_إنشاء_خطأ_سوماري": "bank_statement_separator.utils.error_tagger.ErrorTagger.create_error_summary",
    "مكتبة_وتيلس_خطأ_تاجير_خطأ_تاجير_ابلي_خطأ_تاجس": "bank_statement_separator.utils.error_tagger.ErrorTagger.apply_error_tags",
    "مكتبة_وتيلس_خطأ_ديتيكتور_بروسيسينج_خطأ": "bank_statement_separator.utils.error_detector.ProcessingError",
    "مكتبة_وتيلس_خطأ_ديتيكتور_خطأ_ديتيكتور": "bank_statement_separator.utils.error_detector.ErrorDetector",
    "مكتبة_وتيلس_خطأ_ديتيكتور_خطأ_ديتيكتور_ديتيكت_يرورس": "bank_statement_separator.utils.error_detector.ErrorDetector.detect_errors",
    "مكتبة_وتيلس_خطأ_ديتيكتور_خطأ_ديتيكتور_شاولد_تاج_يرورس": "bank_statement_separator.utils.error_detector.ErrorDetector.should_tag_errors",
    "مكتبة_وتيلس_خطأ_هاندلير_بروسيسينج_خطأ": "bank_statement_separator.utils.error_handler.ProcessingError",
    "مكتبة_وتيلس_خطأ_هاندلير_ترانسينت_بروسيسينج_خطأ": "bank_statement_separator.utils.error_handler.TransientProcessingError",
    "مكتبة_وتيلس_خطأ_هاندلير_خطأ_سيفيريتي": "bank_statement_separator.utils.error_handler.ErrorSeverity",
    "مكتبة_وتيلس_خطأ_هاندلير_خطأ_هاندلير": "bank_statement_separator.utils.error_handler.ErrorHandler",
    "مكتبة_وتيلس_خطأ_هاندلير_خطأ_هاندلير_جلب_كوارانتين_سوماري": "bank_statement_separator.utils.error_handler.ErrorHandler.get_quarantine_summary",
    "مكتبة_وتيلس_خطأ_هاندلير_خطأ_هاندلير_فاليدات_دوكومينت_فورمات": "bank_statement_separator.utils.error_handler.ErrorHandler.validate_document_format",
    "مكتبة_وتيلس_خطأ_هاندلير_خطأ_هاندلير_كلينوب_بارتيال_اوتبوتس": "bank_statement_separator.utils.error_handler.ErrorHandler.cleanup_partial_outputs",
    "مكتبة_وتيلس_خطأ_هاندلير_خطأ_هاندلير_موف_إلى_كوارانتين": "bank_statement_separator.utils.error_handler.ErrorHandler.move_to_quarantine",
    "مكتبة_وتيلس_خطأ_هاندلير_خطأ_هاندلير_هاندل_بروسيسينج_ويث_إعادة_محاولة": "bank_statement_separator.utils.error_handler.ErrorHandler.handle_processing_with_retry",
    "مكتبة_وتيلس_خطأ_هاندلير_خطأ_هاندلير_هاندل_فاليداتيون_فيلور": "bank_statement_separator.utils.error_handler.ErrorHandler.handle_validation_failure",
    "مكتبة_وتيلس_خطأ_هاندلير_فاليداتيون_خطأ": "bank_statement_separator.utils.error_handler.ValidationError",
    "مكتبة_وتيلس_خطأ_هاندلير_كريتيكال_بروسيسينج_خطأ": "bank_statement_separator.utils.error_handler.CriticalProcessingError",
    "مكتبة_وتيلس_معدل_ليميتير_باكوف_ستراتيجي": "bank_statement_separator.utils.rate_limiter.BackoffStrategy",
    "مكتبة_وتيلس_معدل_ليميتير_باكوف_ستراتيجي_كالكولات_باكوف_تأخير": "bank_statement_separator.utils.rate_limiter.BackoffStrategy.calculate_backoff_delay",
    "مكتبة_وتيلس_معدل_ليميتير_باكوف_ستراتيجي_يكسيكوت_ويث_باكوف": "bank_statement_separator.utils.rate_limiter.BackoffStrategy.execute_with_backoff",
    "مكتبة_وتيلس_معدل_ليميتير_حمّل_معدل_حد_إعداد_فروم_ينف": "bank_statement_separator.utils.rate_limiter.load_rate_limit_config_from_env",
    "مكتبة_وتيلس_معدل_ليميتير_معدل_حد_إعداد": "bank_statement_separator.utils.rate_limiter.RateLimitConfig",
    "مكتبة_وتيلس_معدل_ليميتير_معدل_ليميتير": "bank_statement_separator.utils.rate_limiter.RateLimiter",
    "مكتبة_وتيلس_معدل_ليميتير_معدل_ليميتير_اكوير": "bank_statement_separator.utils.rate_limiter.RateLimiter.acquire",
    "مكتبة_وتيلس_معدل_ليميتير_معدل_ليميتير_جلب_إحصاءات": "bank_statement_separator.utils.rate_limiter.RateLimiter.get_stats",
    "مكتبة_وتيلس_نص_ترونكات_نص": "bank_statement_separator.utils.text.truncate_text",
    "مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_اليرت": "bank_statement_separator.utils.hallucination_detector.HallucinationAlert",
    "مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_ديتيكتور": "bank_statement_separator.utils.hallucination_detector.HallucinationDetector",
    "مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_ديتيكتور_جلب_هالوسيناتيون_سوماري": "bank_statement_separator.utils.hallucination_detector.HallucinationDetector.get_hallucination_summary",
    "مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_ديتيكتور_سجل_هالوسيناتيون_اليرتس": "bank_statement_separator.utils.hallucination_detector.HallucinationDetector.log_hallucination_alerts",
    "مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_ديتيكتور_شاولد_ريجيكت_ريسبونس": "bank_statement_separator.utils.hallucination_detector.HallucinationDetector.should_reject_response",
    "مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_ديتيكتور_فاليدات_باونداري_ريسبونس": "bank_statement_separator.utils.hallucination_detector.HallucinationDetector.validate_boundary_response",
    "مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_ديتيكتور_فاليدات_ميتاداتا_ريسبونس": "bank_statement_separator.utils.hallucination_detector.HallucinationDetector.validate_metadata_response",
    "مكتبة_وتيلس_هالوسيناتيون_ديتيكتور_هالوسيناتيون_نوع": "bank_statement_separator.utils.hallucination_detector.HallucinationType",
    "مكتبة_وركفلو_بانك_ستاتيمينت_وركفلو": "bank_statement_separator.workflow.BankStatementWorkflow",
    "مكتبة_وركفلو_بانك_ستاتيمينت_وركفلو_شغّل": "bank_statement_separator.workflow.BankStatementWorkflow.run",
    "مكتبة_وركفلو_ستاتيمينت_باونداري": "bank_statement_separator.workflow.StatementBoundary",
    "مكتبة_وركفلو_وركفلو_حالة": "bank_statement_separator.workflow.WorkflowState",
}

BANK_STATEMENT_SEPARATOR_CONSTS = {
    "مكتبة_مين_ENV_HELP_افتراضي_MAX_طول": "bank_statement_separator.main.ENV_HELP_DEFAULT_MAX_LENGTH",
    "مكتبة_مين_ENV_HELP_ديسكريبتيون_MAX_طول": "bank_statement_separator.main.ENV_HELP_DESCRIPTION_MAX_LENGTH",
    "مكتبة_وتيلس_خطأ_ديتيكتور_MAX_PAGES_PER_ستاتيمينت": "bank_statement_separator.utils.error_detector.MAX_PAGES_PER_STATEMENT",
    "مكتبة_وتيلس_خطأ_ديتيكتور_MIN_PAGES_PER_ستاتيمينت": "bank_statement_separator.utils.error_detector.MIN_PAGES_PER_STATEMENT",
    "مكتبة_وتيلس_خطأ_ديتيكتور_فالباك_اكاونت_بريفيكس": "bank_statement_separator.utils.error_detector.FALLBACK_ACCOUNT_PREFIX",
    "مكتبة_وركفلو_END": "bank_statement_separator.workflow.END",
    "مكتبة_ينف_هيلب_ينف_هيلب_إعداد_ENV_HELP_افتراضي_MAX_طول": "bank_statement_separator.env_help.env_help_config.ENV_HELP_DEFAULT_MAX_LENGTH",
    "مكتبة_ينف_هيلب_ينف_هيلب_إعداد_ENV_HELP_ديسكريبتيون_MAX_طول": "bank_statement_separator.env_help.env_help_config.ENV_HELP_DESCRIPTION_MAX_LENGTH",
}

IMPORT_MODULES = ['bank_statement_separator', 'bank_statement_separator.config', 'bank_statement_separator.env_help.env_help_config', 'bank_statement_separator.llm.base', 'bank_statement_separator.llm.factory', 'bank_statement_separator.llm.ollama_provider', 'bank_statement_separator.llm.openai_provider', 'bank_statement_separator.main', 'bank_statement_separator.nodes.llm_analyzer', 'bank_statement_separator.utils.error_detector', 'bank_statement_separator.utils.error_handler', 'bank_statement_separator.utils.error_tagger', 'bank_statement_separator.utils.hallucination_detector', 'bank_statement_separator.utils.logging_setup', 'bank_statement_separator.utils.paperless_client', 'bank_statement_separator.utils.pdf_processor', 'bank_statement_separator.utils.rate_limiter', 'bank_statement_separator.utils.text', 'bank_statement_separator.workflow']
IMPORT_CHECK = r"(?<![\w.])(?:bank_statement_separator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BANK_STATEMENT_SEPARATOR_HELP = [
    "# bank_statement_separator - مكتبة bank_statement_separator للغة APL",
]

_BANK_STATEMENT_SEPARATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bank_statement_separator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BANK_STATEMENT_SEPARATOR_CONSTS:
        return BANK_STATEMENT_SEPARATOR_CONSTS[word]
    if word in BANK_STATEMENT_SEPARATOR_FUNCS:
        return BANK_STATEMENT_SEPARATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BANK_STATEMENT_SEPARATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BANK_STATEMENT_SEPARATOR_TOKEN.sub(_bank_statement_separator_replace, text)
