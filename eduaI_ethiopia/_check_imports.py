import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, '.')

results = []
def check(name, fn):
    try:
        fn()
        results.append(f"OK {name}")
    except Exception as e:
        results.append(f"FAIL {name}: {e}")

# Config
check("config.settings", lambda: __import__('config.settings', fromlist=['settings']));
check("config.database_config", lambda: __import__('config.database_config', fromlist=['get_engine_kwargs']));

# Utils
check("utils.constants", lambda: __import__('utils.constants', fromlist=[]));
check("utils.helpers", lambda: __import__('utils.helpers', fromlist=[]));
check("utils.validators", lambda: __import__('utils.validators', fromlist=[]));

# Database
check("database.connection", lambda: __import__('database.connection', fromlist=[]));
check("database.repositories", lambda: __import__('database.repositories', fromlist=[]));

# Models
check("models.user", lambda: __import__('models.user', fromlist=[]));
check("models.course", lambda: __import__('models.course', fromlist=[]));
check("models.quiz", lambda: __import__('models.quiz', fromlist=[]));
check("models.payment", lambda: __import__('models.payment', fromlist=[]));

# Actors
check("actors.base_actor", lambda: __import__('actors.base_actor', fromlist=[]));
check("actors.actor_factory", lambda: __import__('actors.actor_factory', fromlist=[]));
check("actors.user_actors.student", lambda: __import__('actors.user_actors.student', fromlist=[]));
check("actors.user_actors.teacher", lambda: __import__('actors.user_actors.teacher', fromlist=[]));
check("actors.admin_actors.system_admin", lambda: __import__('actors.admin_actors.system_admin', fromlist=[]));

# AI
check("ai.analytics", lambda: __import__('ai.analytics', fromlist=[]));
check("ai.question_generator", lambda: __import__('ai.question_generator', fromlist=[]));
check("ai.tutor", lambda: __import__('ai.tutor', fromlist=[]));

# Services
check("services.auth_service", lambda: __import__('services.auth_service', fromlist=[]));
check("services.course_service", lambda: __import__('services.course_service', fromlist=[]));
check("services.analytics_service", lambda: __import__('services.analytics_service', fromlist=[]));
check("services.content_service", lambda: __import__('services.content_service', fromlist=[]));
check("services.exam_service", lambda: __import__('services.exam_service', fromlist=[]));
check("services.notification_service", lambda: __import__('services.notification_service', fromlist=[]));
check("services.payment_service", lambda: __import__('services.payment_service', fromlist=[]));
check("services.user_service", lambda: __import__('services.user_service', fromlist=[]));

# Middleware
check("middleware.error_handler", lambda: __import__('middleware.error_handler', fromlist=[]));
check("middleware.auth_middleware", lambda: __import__('middleware.auth_middleware', fromlist=[]));

# Routes
check("api.routes.auth_routes", lambda: __import__('api.routes.auth_routes', fromlist=[]));
check("api.routes.course_routes", lambda: __import__('api.routes.course_routes', fromlist=[]));
check("api.routes.exam_routes", lambda: __import__('api.routes.exam_routes', fromlist=[]));
check("api.routes.user_routes", lambda: __import__('api.routes.user_routes', fromlist=[]));
check("api.routes.admin_routes", lambda: __import__('api.routes.admin_routes', fromlist=[]));

# Main
check("main", lambda: __import__('main', fromlist=[]));

print("=" * 60)
print("IMPORT CHECK RESULTS")
print("=" * 60)
for r in results:
    print(r)
print("=" * 60)
fails = [r for r in results if r.startswith("FAIL")]
print(f"Total: {len(results)} | OK: {len(results)-len(fails)} | FAIL: {len(fails)}")
if fails:
    print("\nFAILURES:")
    for f in fails:
        print(f"  {f}")
