"""مولّد تلقائياً — مكتبة awslabs_postgres_mcp_server لـ APL.

مكتبة awslabs_postgres_mcp_server للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية awslabs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AWSLABS_POSTGRES_MCP_SERVER_FUNCS = {
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سقل_جوارد_اسيرت_يكسيكوتابل": "awslabs.postgres_mcp_server.sql_guard.assert_executable",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سقل_جوارد_سقل_بوليسي_خطأ": "awslabs.postgres_mcp_server.sql_guard.SqlPolicyError",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_إنشاء_كلوستير": "awslabs.postgres_mcp_server.server.create_cluster",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_إنشاء_كلوستير_وركير": "awslabs.postgres_mcp_server.server.create_cluster_worker",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_اتاتش_بريفيليج_ادفيسوري": "awslabs.postgres_mcp_server.server.attach_privilege_advisory",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_بارس_سيكريت_ارن_ارجس": "awslabs.postgres_mcp_server.server.parse_secret_arn_args",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_بارس_يكسيكوت_ريسبونس": "awslabs.postgres_mcp_server.server.parse_execute_response",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_تارجيت_ارجومينت_خطأ": "awslabs.postgres_mcp_server.server.TargetArgumentError",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_جلب_تابل_ستشيما": "awslabs.postgres_mcp_server.server.get_table_schema",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_جلب_جوب_ستاتوس": "awslabs.postgres_mcp_server.server.get_job_status",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_جلب_داتاباس_كونيكتيون_معلومات": "awslabs.postgres_mcp_server.server.get_database_connection_info",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_دومي_كتكس": "awslabs.postgres_mcp_server.server.DummyCtx",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_دومي_كتكس_خطأ": "awslabs.postgres_mcp_server.server.DummyCtx.error",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_دومي_كتكس_موديل_بوست_ينيت": "awslabs.postgres_mcp_server.server.DummyCtx.model_post_init",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_سيرفير_ليفيسبان": "awslabs.postgres_mcp_server.server.server_lifespan",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_سيكريت_ارن_إعداد_خطأ": "awslabs.postgres_mcp_server.server.SecretArnConfigError",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_شغّل_كويري": "awslabs.postgres_mcp_server.server.run_query",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_فاليدات_تابل_اسم": "awslabs.postgres_mcp_server.server.validate_table_name",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_فاليدات_سيكريت_ارن_عند_ستارتوب": "awslabs.postgres_mcp_server.server.validate_secret_arn_at_startup",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_فاليدات_كونيكتيون": "awslabs.postgres_mcp_server.server.validate_connection",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_كونيكت_إلى_داتاباس": "awslabs.postgres_mcp_server.server.connect_to_database",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_كونيكتيون_فاليداتيون_خطأ": "awslabs.postgres_mcp_server.server.ConnectionValidationError",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_مين": "awslabs.postgres_mcp_server.server.main",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_نو_بين_خطأ": "awslabs.postgres_mcp_server.server.no_pin_error",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_هل_داتاباس_كونيكتيد": "awslabs.postgres_mcp_server.server.is_database_connected",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_هل_يكسبريس_كلوستير": "awslabs.postgres_mcp_server.server.is_express_cluster",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_يكستراكت_سيل": "awslabs.postgres_mcp_server.server.extract_cell",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_ينتيرنال_إنشاء_كونيكتيون": "awslabs.postgres_mcp_server.server.internal_create_connection",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_بسيكوبج_بول_كونيكتيون_بسيكوبج_بول_كونيكتيون": "awslabs.postgres_mcp_server.connection.psycopg_pool_connection.PsycopgPoolConnection",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_بسيكوبج_بول_كونيكتيون_بسيكوبج_بول_كونيكتيون_أغلق": "awslabs.postgres_mcp_server.connection.psycopg_pool_connection.PsycopgPoolConnection.close",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_بسيكوبج_بول_كونيكتيون_بسيكوبج_بول_كونيكتيون_تشيك_كونيكتيون_هيلث": "awslabs.postgres_mcp_server.connection.psycopg_pool_connection.PsycopgPoolConnection.check_connection_health",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_بسيكوبج_بول_كونيكتيون_بسيكوبج_بول_كونيكتيون_تشيك_يكسبيري": "awslabs.postgres_mcp_server.connection.psycopg_pool_connection.PsycopgPoolConnection.check_expiry",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_بسيكوبج_بول_كونيكتيون_بسيكوبج_بول_كونيكتيون_جلب_بول_إحصاءات": "awslabs.postgres_mcp_server.connection.psycopg_pool_connection.PsycopgPoolConnection.get_pool_stats",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_بسيكوبج_بول_كونيكتيون_بسيكوبج_بول_كونيكتيون_جلب_يام_اوث_توكين": "awslabs.postgres_mcp_server.connection.psycopg_pool_connection.PsycopgPoolConnection.get_iam_auth_token",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_بسيكوبج_بول_كونيكتيون_بسيكوبج_بول_كونيكتيون_ونوبينيد_انسخ": "awslabs.postgres_mcp_server.connection.psycopg_pool_connection.PsycopgPoolConnection.unopened_copy",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_بسيكوبج_بول_كونيكتيون_بسيكوبج_بول_كونيكتيون_يكسيكوت_كويري": "awslabs.postgres_mcp_server.connection.psycopg_pool_connection.PsycopgPoolConnection.execute_query",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_بسيكوبج_بول_كونيكتيون_بسيكوبج_بول_كونيكتيون_ينيتياليز_بول": "awslabs.postgres_mcp_server.connection.psycopg_pool_connection.PsycopgPoolConnection.initialize_pool",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_بسيكوبج_بول_كونيكتيون_جلب_كريدينتيالس_فروم_سيكريت": "awslabs.postgres_mcp_server.connection.psycopg_pool_connection.get_credentials_from_secret",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_DB_كونيكتيون_طبّق": "awslabs.postgres_mcp_server.connection.db_connection_map.DBConnectionMap",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_DB_كونيكتيون_طبّق_أغلق_كل": "awslabs.postgres_mcp_server.connection.db_connection_map.DBConnectionMap.close_all",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_DB_كونيكتيون_طبّق_أغلق_كل_اسينك": "awslabs.postgres_mcp_server.connection.db_connection_map.DBConnectionMap.close_all_async",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_DB_كونيكتيون_طبّق_احذف": "awslabs.postgres_mcp_server.connection.db_connection_map.DBConnectionMap.remove",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_DB_كونيكتيون_طبّق_احذف_كونيكتيون": "awslabs.postgres_mcp_server.connection.db_connection_map.DBConnectionMap.remove_connection",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_DB_كونيكتيون_طبّق_جلب": "awslabs.postgres_mcp_server.connection.db_connection_map.DBConnectionMap.get",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_DB_كونيكتيون_طبّق_جلب_مفاتيح_جسون": "awslabs.postgres_mcp_server.connection.db_connection_map.DBConnectionMap.get_keys_json",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_DB_كونيكتيون_طبّق_جلب_ور_ضبط": "awslabs.postgres_mcp_server.connection.db_connection_map.DBConnectionMap.get_or_set",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_DB_كونيكتيون_طبّق_ضبط": "awslabs.postgres_mcp_server.connection.db_connection_map.DBConnectionMap.set",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_DB_كونيكتيون_طبّق_قائمة_كونيكتيونس": "awslabs.postgres_mcp_server.connection.db_connection_map.DBConnectionMap.list_connections",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_DB_كونيكتيون_طبّق_قائمة_مفاتيح": "awslabs.postgres_mcp_server.connection.db_connection_map.DBConnectionMap.list_keys",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_داتاباس_نوع": "awslabs.postgres_mcp_server.connection.db_connection_map.DatabaseType",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_كونيكتيون_ميثود": "awslabs.postgres_mcp_server.connection.db_connection_map.ConnectionMethod",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_ردس_ابي_كونيكتيون_RDS_بيانات_API_كونيكتيون": "awslabs.postgres_mcp_server.connection.rds_api_connection.RDSDataAPIConnection",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_ردس_ابي_كونيكتيون_RDS_بيانات_API_كونيكتيون_أغلق": "awslabs.postgres_mcp_server.connection.rds_api_connection.RDSDataAPIConnection.close",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_ردس_ابي_كونيكتيون_RDS_بيانات_API_كونيكتيون_تشيك_كونيكتيون_هيلث": "awslabs.postgres_mcp_server.connection.rds_api_connection.RDSDataAPIConnection.check_connection_health",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_ردس_ابي_كونيكتيون_RDS_بيانات_API_كونيكتيون_يكسيكوت_كويري": "awslabs.postgres_mcp_server.connection.rds_api_connection.RDSDataAPIConnection.execute_query",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_امسح_بروكسي_لوكوب_ذاكرة_مؤقتة": "awslabs.postgres_mcp_server.connection.cp_api_connection.clear_proxy_lookup_cache",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_بروكسي_سوبورتس_كونيكتيون": "awslabs.postgres_mcp_server.connection.cp_api_connection.proxy_supports_connection",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_جد_بروكسي_فور_كلوستير": "awslabs.postgres_mcp_server.connection.cp_api_connection.find_proxy_for_cluster",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_جد_بروكسي_فور_ينستانك": "awslabs.postgres_mcp_server.connection.cp_api_connection.find_proxy_for_instance",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_سيتوب_اورورا_يام_بوليسي_فور_كورينت_وسير": "awslabs.postgres_mcp_server.connection.cp_api_connection.setup_aurora_iam_policy_for_current_user",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_سيليكت_بروكسي_يندبوينت": "awslabs.postgres_mcp_server.connection.cp_api_connection.select_proxy_endpoint",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_كلوستير_كريتيد_خطأ": "awslabs.postgres_mcp_server.connection.cp_api_connection.ClusterCreatedError",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_ينتيرنال_إنشاء_ردس_كلينت": "awslabs.postgres_mcp_server.connection.cp_api_connection.internal_create_rds_client",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_ينتيرنال_إنشاء_سيرفيرليس_كلوستير": "awslabs.postgres_mcp_server.connection.cp_api_connection.internal_create_serverless_cluster",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_ينتيرنال_إنشاء_يكسبريس_كلوستير": "awslabs.postgres_mcp_server.connection.cp_api_connection.internal_create_express_cluster",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_ينتيرنال_احذف_كلوستير": "awslabs.postgres_mcp_server.connection.cp_api_connection.internal_delete_cluster",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_ينتيرنال_جلب_كلوستير_بروبيرتيس": "awslabs.postgres_mcp_server.connection.cp_api_connection.internal_get_cluster_properties",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_ينتيرنال_جلب_كلوستير_فاليد_يندبوينتس": "awslabs.postgres_mcp_server.connection.cp_api_connection.internal_get_cluster_valid_endpoints",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_ينتيرنال_جلب_ينستانك_بروبيرتيس": "awslabs.postgres_mcp_server.connection.cp_api_connection.internal_get_instance_properties",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_مجرد_دب_كونيكتيون_مجرد_DB_كونيكتيون": "awslabs.postgres_mcp_server.connection.abstract_db_connection.AbstractDBConnection",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_مجرد_دب_كونيكتيون_مجرد_DB_كونيكتيون_أغلق": "awslabs.postgres_mcp_server.connection.abstract_db_connection.AbstractDBConnection.close",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_مجرد_دب_كونيكتيون_مجرد_DB_كونيكتيون_تشيك_كونيكتيون_هيلث": "awslabs.postgres_mcp_server.connection.abstract_db_connection.AbstractDBConnection.check_connection_health",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_مجرد_دب_كونيكتيون_مجرد_DB_كونيكتيون_يكسيكوت_كويري": "awslabs.postgres_mcp_server.connection.abstract_db_connection.AbstractDBConnection.execute_query",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_ناميد_بارامس_إلى_بارس_بلاسيهولديرس": "awslabs.postgres_mcp_server.named_params.to_parse_placeholders",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_ناميد_بارامس_إلى_بسيكوبج_بلاسيهولديرس": "awslabs.postgres_mcp_server.named_params.to_psycopg_placeholders",
}

AWSLABS_POSTGRES_MCP_SERVER_CONSTS = {
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سقل_جوارد_MAX_SQL_LEN": "awslabs.postgres_mcp_server.sql_guard.MAX_SQL_LEN",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_DB_يندبوينت_ديسكريبتيون": "awslabs.postgres_mcp_server.server.DB_ENDPOINT_DESCRIPTION",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_MAX_PARTS": "awslabs.postgres_mcp_server.server.MAX_PARTS",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_MAX_يدينتيفير_BYTES": "awslabs.postgres_mcp_server.server.MAX_IDENTIFIER_BYTES",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_PROXY_ليستين_PORT": "awslabs.postgres_mcp_server.server.PROXY_LISTEN_PORT",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_RDS_API_DB_يندبوينت_CLI_ERROR": "awslabs.postgres_mcp_server.server.RDS_API_DB_ENDPOINT_CLI_ERROR",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_RDS_API_DB_يندبوينت_ERROR": "awslabs.postgres_mcp_server.server.RDS_API_DB_ENDPOINT_ERROR",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_RDS_API_NEEDS_اورورا_CLI_ERROR": "awslabs.postgres_mcp_server.server.RDS_API_NEEDS_AURORA_CLI_ERROR",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_RDS_API_NEEDS_اورورا_ERROR": "awslabs.postgres_mcp_server.server.RDS_API_NEEDS_AURORA_ERROR",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_RDS_API_PORT_CLI_ERROR": "awslabs.postgres_mcp_server.server.RDS_API_PORT_CLI_ERROR",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_RDS_API_PORT_ERROR": "awslabs.postgres_mcp_server.server.RDS_API_PORT_ERROR",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_RDS_API_PROXY_ERROR": "awslabs.postgres_mcp_server.server.RDS_API_PROXY_ERROR",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_RDS_PROXY_AUTO": "awslabs.postgres_mcp_server.server.RDS_PROXY_AUTO",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_RDS_PROXY_OFF": "awslabs.postgres_mcp_server.server.RDS_PROXY_OFF",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_افتراضي_بوستجريس_PORT": "awslabs.postgres_mcp_server.server.DEFAULT_POSTGRES_PORT",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_افتراضي_سلمود": "awslabs.postgres_mcp_server.server.DEFAULT_SSLMODE",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_بريفيليج_CHECK_OFF": "awslabs.postgres_mcp_server.server.PRIVILEGE_CHECK_OFF",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_بريفيليج_CHECK_WARN": "awslabs.postgres_mcp_server.server.PRIVILEGE_CHECK_WARN",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_بريفيليج_CHECK_ينفورك": "awslabs.postgres_mcp_server.server.PRIVILEGE_CHECK_ENFORCE",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_بوستجريس_بريفيليج_QUERY": "awslabs.postgres_mcp_server.server.POSTGRES_PRIVILEGE_QUERY",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_يكسبريس_PROBE_RETRY_DELAY_ثوانٍ": "awslabs.postgres_mcp_server.server.EXPRESS_PROBE_RETRY_DELAY_SECONDS",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_يكسبريس_PROBE_محاولات": "awslabs.postgres_mcp_server.server.EXPRESS_PROBE_ATTEMPTS",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_سيرفير_ينفاليد_بارامس": "awslabs.postgres_mcp_server.server.INVALID_PARAMS",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_بسيكوبج_بول_كونيكتيون_افتراضي_سلمود": "awslabs.postgres_mcp_server.connection.psycopg_pool_connection.DEFAULT_SSLMODE",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_داتاباس_نوع_APG": "awslabs.postgres_mcp_server.connection.db_connection_map.DatabaseType.APG",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_داتاباس_نوع_RPG": "awslabs.postgres_mcp_server.connection.db_connection_map.DatabaseType.RPG",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_كونيكتيون_ميثود_PG_WIRE_IAM_بروتوكول": "awslabs.postgres_mcp_server.connection.db_connection_map.ConnectionMethod.PG_WIRE_IAM_PROTOCOL",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_كونيكتيون_ميثود_PG_WIRE_بروتوكول": "awslabs.postgres_mcp_server.connection.db_connection_map.ConnectionMethod.PG_WIRE_PROTOCOL",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_دب_كونيكتيون_طبّق_كونيكتيون_ميثود_RDS_API": "awslabs.postgres_mcp_server.connection.db_connection_map.ConnectionMethod.RDS_API",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_PROXY_ليستين_PORT": "awslabs.postgres_mcp_server.connection.cp_api_connection.PROXY_LISTEN_PORT",
    "أو_إس_لابس_بوستجريس_بوستجريس_مكب_سيرفير_كونيكتيون_كب_ابي_كونيكتيون_افتراضي_بوستجريس_PORT": "awslabs.postgres_mcp_server.connection.cp_api_connection.DEFAULT_POSTGRES_PORT",
}

IMPORT_MODULES = ['awslabs', 'awslabs.postgres_mcp_server.connection.abstract_db_connection', 'awslabs.postgres_mcp_server.connection.cp_api_connection', 'awslabs.postgres_mcp_server.connection.db_connection_map', 'awslabs.postgres_mcp_server.connection.psycopg_pool_connection', 'awslabs.postgres_mcp_server.connection.rds_api_connection', 'awslabs.postgres_mcp_server.named_params', 'awslabs.postgres_mcp_server.server', 'awslabs.postgres_mcp_server.sql_guard']
IMPORT_CHECK = r"(?<![\w.])(?:awslabs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AWSLABS_POSTGRES_MCP_SERVER_HELP = [
    "# awslabs_postgres_mcp_server - مكتبة awslabs_postgres_mcp_server للغة APL",
]

_AWSLABS_POSTGRES_MCP_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _awslabs_postgres_mcp_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AWSLABS_POSTGRES_MCP_SERVER_CONSTS:
        return AWSLABS_POSTGRES_MCP_SERVER_CONSTS[word]
    if word in AWSLABS_POSTGRES_MCP_SERVER_FUNCS:
        return AWSLABS_POSTGRES_MCP_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AWSLABS_POSTGRES_MCP_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AWSLABS_POSTGRES_MCP_SERVER_TOKEN.sub(_awslabs_postgres_mcp_server_replace, text)
