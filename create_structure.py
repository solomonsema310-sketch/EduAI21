import argparse
import os

DEFAULT_ROOT = r"C:\Program Files\nodejs"

parser = argparse.ArgumentParser(description="Create a project folder structure.")
parser.add_argument("--root", default=DEFAULT_ROOT, help="Root directory where the project structure should be created.")
args = parser.parse_args()



def resolve_root(requested_root):
    root = os.path.abspath(requested_root)
    try:
        os.makedirs(root, exist_ok=True)
        return root
    except PermissionError:
        fallback = os.path.join(os.path.expanduser("~"), "EduAI21", "eduaI_ethiopia")
        os.makedirs(fallback, exist_ok=True)
        print(f"Permission denied for {root}. Falling back to {fallback}.")
        return fallback


fallback_root = os.path.join(os.path.expanduser("~"), "EduAI21", "eduaI_ethiopia")
project_root = resolve_root(args.root)

structure = {
    "actors": [
        "__init__.py", "base_actor.py", "actor_factory.py",
        {"user_actors": ["__init__.py", "student.py", "teacher.py", "parent.py", "school_admin.py", "content_creator.py", "guest.py"]},
        {"admin_actors": ["__init__.py", "system_admin.py", "education_admin.py", "content_admin.py", "support_admin.py", "finance_admin.py", "marketing_admin.py"]}
    ],
    "services": ["__init__.py", "auth_service.py", "course_service.py", "exam_service.py", "analytics_service.py", "payment_service.py", "notification_service.py", "content_service.py"],
    "models": ["__init__.py", "course.py", "user.py", "quiz.py", "payment.py", "notification.py"],
    "database": ["__init__.py", "connection.py", "repositories.py"],
    "api": [
        "__init__.py",
        {"routes": ["__init__.py", "auth_routes.py", "course_routes.py", "exam_routes.py", "user_routes.py", "admin_routes.py"]},
        {"middlewares": ["__init__.py", "auth_middleware.py", "error_handler.py"]}
    ],
    "ai": ["__init__.py", "tutor.py", "question_generator.py", "analytics.py"],
    "config": ["__init__.py", "settings.py", "database_config.py"],
    "utils": ["__init__.py", "validators.py", "helpers.py", "constants.py"],
    "tests": ["__init__.py", "test_actors.py", "test_services.py", "test_api.py"],
    "docs": ["api_docs.md", "user_guide.md"]
}

files_at_root = ["requirements.txt", "Dockerfile", "docker-compose.yml", "README.md", "main.py"]

def fallback_path_for(path):
    if os.path.abspath(path) == os.path.abspath(fallback_root):
        return fallback_root
    if os.path.abspath(project_root) == os.path.abspath(fallback_root):
        return os.path.abspath(path)
    rel = os.path.relpath(path, project_root)
    return os.path.join(fallback_root, rel)


def create_structure(base_path, struct):
    target_base = base_path
    try:
        if not os.path.exists(target_base):
            os.makedirs(target_base, exist_ok=True)

        if isinstance(struct, dict):
            for key, value in struct.items():
                create_structure(os.path.join(target_base, key), value)
        elif isinstance(struct, list):
            for item in struct:
                if isinstance(item, dict):
                    create_structure(target_base, item)
                else:
                    file_path = os.path.join(target_base, item)
                    with open(file_path, 'w') as f:
                        if item != "__init__.py":
                            f.write(f"# {item}\n")
    except PermissionError:
        fallback = fallback_path_for(base_path)
        if os.path.abspath(fallback) == os.path.abspath(base_path):
            raise
        print(f"Permission denied for {base_path}. Falling back to {fallback}.")
        create_structure(fallback, struct)


print(f"Creating structure at {project_root}")
create_structure(project_root, structure)

for file in files_at_root:
    try:
        with open(os.path.join(project_root, file), 'w') as f:
            f.write(f"# {file}\n")
    except PermissionError:
        fallback_file = os.path.join(fallback_root, file)
        print(f"Permission denied for {project_root}. Writing root file to {fallback_file}.")
        with open(fallback_file, 'w') as f:
            f.write(f"# {file}\n")

print("Done!")
