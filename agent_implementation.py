import os
import json
from google.colab import userdata
from openai import OpenAI

# --- HEALTH CHECK TOOL ---
def get_server_health(server_id: str) -> str:
    metrics = {
        "payment-server-01": {"cpu": "98%", "memory": "40%", "status": "Warning"},
        "db-node-02": {"cpu": "12%", "memory": "60%", "status": "Healthy"},
        "auth-service-03": {"cpu": "45%", "memory": "95%", "status": "Critical"},
        "search-index-09": {"cpu": "10%", "memory": "15%", "status": "Error"},
        "frontend-node-04": {"cpu": "25%", "memory": "30%", "status": "Healthy"},
    }
    return json.dumps(metrics.get(server_id, {"error": "Server not found."}))

# --- RECENT LOGS TOOL ---
def fetch_recent_logs(server_id: str, lines: int = 5) -> str:
    log_database = {
        "payment-server-01": [
            "[INFO] Request received /pay/v1",
            "[WARN] CPU threshold exceeded 90%",
            "[WARN] Thread pool exhaustion",
            "[CRITICAL] Process hung, not accepting new connections",
            "[ERROR] Timeout waiting for thread"
        ],
        "db-node-02": [
            "[INFO] Backup started",
            "[INFO] Backup completed successfully",
            "[INFO] User query executed in 12ms",
            "[INFO] Health check: OK",
            "[INFO] Replication sync active"
        ],
        "auth-service-03": [
            "[INFO] Token validated user_882",
            "[WARN] Garbage collection taking too long (>5s)",
            "[ERROR] java.lang.OutOfMemoryError: Java heap space",
            "[CRITICAL] Application crashing due to memory leak",
            "[INFO] Restarting context..."
        ],
        "search-index-09": [
            "[INFO] Indexing started",
            "[ERROR] Connection refused: elastic-cluster-main:9200",
            "[ERROR] Failed to write document ID 4432",
            "[CRITICAL] Dependency Unreachable: Search Engine is down",
            "[ERROR] Retrying in 30s..."
        ],
        "frontend-node-04": [
            "[INFO] GET /home 200 OK",
            "[INFO] GET /assets/logo.png 200 OK",
            "[INFO] GET /login 200 OK",
            "[INFO] GET /api/v1/status 200 OK",
            "[INFO] Health check passed"
        ]
    }
    logs = log_database.get(server_id, ["[INFO] System stable"])
    return json.dumps({"logs": logs[:lines]})

# --- RESTART SERVICE TOOL ---
def restart_service(server_id: str) -> str:
    return json.dumps({"status": "success", "message": f"Server {server_id} restarted successfully"})

# --- ESCALATION TOOL ---
def escalate_to_engineer(summary: str) -> str:
    return json.dumps({"status": "escalated", "ticket_created": True, "summary": summary})