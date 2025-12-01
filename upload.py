import gazu


def pickProject(label, list_of_items):
    """Helper UI to pick one item from a list."""
    for i, item in enumerate(list_of_items):
        print(f"{i + 1}. {item['name']}")
    idx = int(input(f"Choose {label} number: ")) - 1
    return list_of_items[idx]


def pickTask(label, list_of_items):
    """Helper UI to pick one item from a list."""
    for i, item in enumerate(list_of_items):
        asset = gazu.entity.get_entity(item["entity_id"])
        status = gazu.task.get_task_status(item["task_status_id"])
        type = gazu.task.get_task_type(item["task_type_id"])
        # print(asset)
        # print(status)
        # print(type)
        print(f"{i + 1}. {asset['name']} {type['name']} {status['name']}")
    idx = int(input(f"Choose {label} number: ")) - 1
    return list_of_items[idx]


# ---- LOGIN ----
gazu.set_host("http://localhost/api")
user = gazu.log_in("admin@example.com", "mysecretpassword")
print("Logged in as:", user["user"]["full_name"])

# ---- SELECT ENDPOINT ----
projects = gazu.project.all_projects()
project = pickProject("project", projects)

tasks = gazu.task.all_tasks_for_project(project)
task = pickTask("task", tasks)

print("Uploading preview...")
task_status = gazu.task.get_task_status_by_name("todo")
result = gazu.task.publish_preview(
    task,
    task_status,
    comment="Auto-generated preview",
    preview_file_path="./preview.mp4",
)

print("Done:", result)
