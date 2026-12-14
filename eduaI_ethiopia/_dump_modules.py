import sys, os, importlib, inspect, json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

modules = [
    'utils.constants','utils.helpers','utils.validators',
    'models.user','models.course','models.quiz','models.payment','models.notification',
    'database.repositories','database.connection',
    'ai.tutor','ai.question_generator','ai.analytics',
    'services.auth_service','services.user_service','services.course_service',
    'services.exam_service','services.analytics_service','services.content_service',
    'services.payment_service','services.notification_service',
    'actors.base_actor','actors.actor_factory',
    'actors.user_actors.student','actors.user_actors.teacher','actors.user_actors.parent',
    'actors.user_actors.guest','actors.user_actors.school_admin','actors.user_actors.content_creator',
    'actors.admin_actors.system_admin','actors.admin_actors.content_admin','actors.admin_actors.education_admin',
    'actors.admin_actors.finance_admin','actors.admin_actors.marketing_admin','actors.admin_actors.support_admin',
    'config.settings','config.database_config',
    'middleware.auth_middleware','middleware.error_handler',
    'api.routes.auth_routes','api.routes.user_routes','api.routes.course_routes',
    'api.routes.exam_routes','api.routes.admin_routes',
]

report = {}
for m in modules:
    try:
        mod = importlib.import_module(m)
        public_names = [n for n in dir(mod) if not n.startswith('_')]
        info = {"exports": public_names}
        classes = {}
        for name in public_names:
            obj = getattr(mod, name)
            if inspect.isclass(obj):
                try:
                    methods = [mn for mn in dir(obj) if not mn.startswith('_')]
                    classes[name] = methods
                except Exception:
                    classes[name] = []
        if classes:
            info["classes"] = classes
        report[m] = {"status": "ok", "info": info}
    except Exception as e:
        report[m] = {"status": "fail", "error": f"{type(e).__name__}: {e}"}

ok = {k: v for k, v in report.items() if v["status"] == "ok"}
fail = {k: v for k, v in report.items() if v["status"] == "fail"}

print(f"OK: {len(ok)} / {len(report)}")
print(f"FAIL: {len(fail)} / {len(report)}")
for m, data in fail.items():
    print(f"  FAIL {m}: {data['error']}")

with open('_module_dump.json', 'w', encoding='utf-8') as f:
    json.dump(report, f, indent=2, default=str)

print("Wrote _module_dump.json")
