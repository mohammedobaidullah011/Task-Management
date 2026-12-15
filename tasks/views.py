import json

from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import Task


def home(request):
    return JsonResponse({"message": "Task Management API", "tasks": "/api/tasks/"})


def swagger_ui(request):
    return HttpResponse("""<!doctype html>
<html><head><title>Task API</title>
<link rel="stylesheet" href="https://unpkg.com/swagger-ui-dist@5.18.2/swagger-ui.css">
</head><body><div id="swagger-ui"></div>
<script src="https://unpkg.com/swagger-ui-dist@5.18.2/swagger-ui-bundle.js"></script>
<script>SwaggerUIBundle({url: "/api/schema/", dom_id: "#swagger-ui"});</script>
</body></html>""")


def api_schema(request):
    task = {"type": "object", "properties": {
        "id": {"type": "integer"},
        "title": {"type": "string", "maxLength": 200},
        "description": {"type": "string"},
        "status": {"type": "string", "enum": [value for value, _ in Task.STATUS]},
        "priority": {"type": "string", "enum": [value for value, _ in Task.PRIORITY]},
        "created_at": {"type": "string", "format": "date-time"},
        "updated_at": {"type": "string", "format": "date-time"},
    }}
    task_input = {
        "type": "object",
        "required": ["title"],
        "properties": {key: value for key, value in task["properties"].items()
                       if key in ("title", "description", "status", "priority")},
    }
    task_ref = {"$ref": "#/components/schemas/Task"}
    return JsonResponse({
        "openapi": "3.0.3",
        "info": {"title": "Task Management API", "version": "1.0.0"},
        "paths": {
            "/api/tasks/": {
                "get": {
                    "summary": "List, filter, search, and paginate tasks",
                    "parameters": [
                        {"name": name, "in": "query", "schema": schema}
                        for name, schema in (
                            ("status", {"type": "string", "enum": [v for v, _ in Task.STATUS]}),
                            ("priority", {"type": "string", "enum": [v for v, _ in Task.PRIORITY]}),
                            ("search", {"type": "string"}),
                            ("page", {"type": "integer", "minimum": 1}),
                            ("page_size", {"type": "integer", "minimum": 1, "maximum": 100}),
                        )
                    ],
                    "responses": {"200": {"description": "Paginated tasks"}},
                },
                "post": {
                    "summary": "Create a task",
                    "requestBody": {"required": True, "content": {
                        "application/json": {"schema": {"$ref": "#/components/schemas/TaskInput"}}
                    }},
                    "responses": {"201": {"description": "Task created"}},
                },
            },
            "/api/tasks/{task_id}/": {
                "parameters": [{"name": "task_id", "in": "path", "required": True,
                                "schema": {"type": "integer"}}],
                "get": {"summary": "Get a task", "responses": {"200": {
                    "description": "Task", "content": {"application/json": {"schema": task_ref}}
                }}},
                "put": {"summary": "Replace task fields", "requestBody": {
                    "required": True, "content": {"application/json": {
                        "schema": {"$ref": "#/components/schemas/TaskInput"}
                    }}}, "responses": {"200": {"description": "Task updated"}}},
                "patch": {"summary": "Update task fields", "requestBody": {
                    "required": True, "content": {"application/json": {
                        "schema": {"type": "object", "properties": task_input["properties"]}
                    }}}, "responses": {"200": {"description": "Task updated"}}},
                "delete": {"summary": "Delete a task", "responses": {
                    "204": {"description": "Task deleted"}
                }},
            },
        },
        "components": {"schemas": {"Task": task, "TaskInput": task_input}},
    })


def task_json(task):
    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "status": task.status,
        "priority": task.priority,
        "created_at": task.created_at,
        "updated_at": task.updated_at,
    }


def read_json(request):
    try:
        return json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return None


@csrf_exempt
def task_list(request):
    if request.method == "GET":
        tasks = Task.objects.all()
        for field in ("status", "priority"):
            if request.GET.get(field):
                tasks = tasks.filter(**{field: request.GET[field]})
        if request.GET.get("search"):
            tasks = tasks.filter(title__icontains=request.GET["search"])
        try:
            page = max(int(request.GET.get("page", 1)), 1)
            size = min(max(int(request.GET.get("page_size", 10)), 1), 100)
        except ValueError:
            return JsonResponse({"error": "page and page_size must be numbers"}, status=400)
        return JsonResponse({
            "count": tasks.count(),
            "results": list(tasks[(page - 1) * size:page * size].values()),
        })

    if request.method == "POST":
        data = read_json(request)
        if not isinstance(data, dict) or not data.get("title"):
            return JsonResponse({"error": "A JSON object with a title is required"}, status=400)
        task = Task.objects.create(
            title=data["title"],
            description=data.get("description", ""),
            status=data.get("status", "pending"),
            priority=data.get("priority", "medium"),
        )
        return JsonResponse(task_json(task), status=201)

    return JsonResponse({"error": "Method not allowed"}, status=405)


@csrf_exempt
def task_detail(request, task_id):
    task = Task.objects.filter(id=task_id).first()
    if task is None:
        return JsonResponse({"error": "Task not found"}, status=404)
    if request.method == "GET":
        return JsonResponse(task_json(task))
    if request.method in ("PUT", "PATCH"):
        data = read_json(request)
        if not isinstance(data, dict):
            return JsonResponse({"error": "A JSON object is required"}, status=400)
        for field in ("title", "description", "status", "priority"):
            if field in data:
                setattr(task, field, data[field])
        task.save()
        return JsonResponse(task_json(task))
    if request.method == "DELETE":
        task.delete()
        return HttpResponse(status=204)
    return JsonResponse({"error": "Method not allowed"}, status=405)
