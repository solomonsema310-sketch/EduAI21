import sys, os, traceback
os.environ.setdefault('PYTHONIOENCODING', 'utf-8')
errors = []

modules_to_import = [
    "utils.constants",
    "utils.helpers",
    "utils.validators",
    "utils",
    "config.settings",
    "config.database_config",
    "config",
    "models.user",
    "models.course",
    "models.quiz",
    "models.payment",
    "models.notification",
    "models",
    "database.connection",
    "database.repositories",
    "database",
    "actors.base_actor",
    "actors.actor_factory",
    "actors.user_actors.student",
    "actors.user_actors.teacher",
    "actors.user_actors.parent",
    "actors.user_actors.guest",
    "actors.user_actors.school_admin",
    "actors.user_actors.content_creator",
    "actors.user_actors",
    "actors.admin_actors.system_admin",
    "actors.admin_actors.finance_admin",
    "actors.admin_actors.support_admin",
    "actors.admin_actors.education_admin",
    "actors.admin_actors.content_admin",
    "actors.admin_actors.marketing_admin",
    "actors.admin_actors",
    "actors",
    "ai.analytics",
    "ai.tutor",
    "ai.question_generator",
    "ai",
    "services.auth_service",
    "services.user_service",
    "services.course_service",
    "services.exam_service",
    "services.analytics_service",
    "services.content_service",
    "services.payment_service",
    "services.notification_service",
    "services.portal_service",
    "services",
    "logging_setup",
    "curriculum_notes_data",
    "curriculum_chapters",
    "curriculum_chapters.grade8",
    "curriculum_chapters.grade9",
    "curriculum_chapters.grade10",
    "curriculum_chapters.grade11",
    "curriculum_chapters.grade12",
    "seed_db",
    "middleware.auth_middleware",
    "middleware.error_handler",
    "middleware",
    "api.middlewares.auth_middleware",
    "api.middlewares.error_handler",
    "api.middlewares",
    "api.routes.auth_routes",
    "api.routes.ai_routes",
    "api.routes.user_routes",
    "api.routes.course_routes",
    "api.routes.exam_routes",
    "api.routes.portal_routes",
    "api.routes.admin_routes",
    "api.routes",
    "api",
]

for mod in modules_to_import:
    try:
        __import__(mod)
        print(f"[OK]   {mod}")
    except Exception as e:
        errors.append((mod, e, traceback.format_exc()))
        print(f"[FAIL] {mod}: {type(e).__name__}: {e}")

print("\n" + "="*60)
if errors:
    print(f"FAILURES: {len(errors)} modules failed to import:")
    for mod, e, tb in errors:
        print(f"\n--- {mod} ---")
        print(tb)
    sys.exit(1)
else:
    print(f"SUCCESS: All {len(modules_to_import)} modules imported cleanly!")

print("\n--- Testing FastAPI app (main.py) ---")
try:
    import main
    print(f"[OK]   main.py imported, app = {type(main.app).__name__}, title = {getattr(main.app, 'title', None)}")
    print(f"[OK]   Routes count: {len(main.app.routes)}")
except Exception as e:
    print(f"[FAIL] main.py: {type(e).__name__}: {e}")
    traceback.print_exc()
    sys.exit(1)
