import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

modules = [
    'config.settings',
    'config.database_config',
    'utils.constants',
    'utils.helpers',
    'utils.validators',
    'database.connection',
    'database.repositories',
    'models.user',
    'models.course',
    'models.quiz',
    'models.payment',
    'models.notification',
    'actors.base_actor',
    'actors.actor_factory',
    'actors.user_actors.student',
    'actors.user_actors.teacher',
    'actors.user_actors.parent',
    'actors.user_actors.content_creator',
    'actors.user_actors.school_admin',
    'actors.user_actors.guest',
    'actors.admin_actors.system_admin',
    'actors.admin_actors.content_admin',
    'actors.admin_actors.education_admin',
    'actors.admin_actors.finance_admin',
    'actors.admin_actors.marketing_admin',
    'actors.admin_actors.support_admin',
    'ai.analytics',
    'ai.question_generator',
    'ai.tutor',
    'services.auth_service',
    'services.course_service',
    'services.exam_service',
    'services.analytics_service',
    'services.content_service',
    'services.notification_service',
    'services.payment_service',
    'services.user_service',
    'middleware.error_handler',
    'middleware.auth_middleware',
    'api.routes.auth_routes',
    'api.routes.course_routes',
    'api.routes.exam_routes',
    'api.routes.user_routes',
    'api.routes.admin_routes',
    'main',
]

ok = 0
fail = 0
for m in modules:
    try:
        __import__(m)
        print(f'  OK  {m}')
        ok += 1
    except Exception as e:
        import traceback
        print(f'  FAIL  {m}: {type(e).__name__}: {e}')
        traceback.print_exc()
        fail += 1

print(f'\n=== Import Check Result: {ok} OK, {fail} FAIL ===')
sys.exit(0 if fail == 0 else 1)
