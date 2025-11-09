from fastapi import FastAPI
import psutil
import subprocess

app = FastAPI()

# Thresholds for our rule-based AI system
CPU_THRESHOLD = 80
MEM_THRESHOLD = 80
DISK_THRESHOLD = 80

def self_heal_actions(cpu, mem, disk):
    actions = []

    if cpu > CPU_THRESHOLD:
        actions.append("High CPU detected → Restarting Docker containers...")
        subprocess.run(["sudo", "systemctl", "restart", "docker"])

    if mem > MEM_THRESHOLD:
        actions.append("High Memory detected → Clearing cache...")
        subprocess.run(["sudo", "sync"])
        subprocess.run(["sudo", "sysctl", "-w", "vm.drop_caches=3"])

    if disk > DISK_THRESHOLD:
        actions.append("Low Disk Space → Cleaning logs & temp files...")
        subprocess.run(["sudo", "rm", "-rf", "/var/log/*.log"])
        subprocess.run(["sudo", "rm", "-rf", "/tmp/*"])

    if not actions:
        actions.append("System healthy. No self-healing needed ✅")

    return actions


@app.get("/health")
def health_check():
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent

    actions = self_heal_actions(cpu, mem, disk)

    return {
        "cpu_usage": f"{cpu}%",
        "memory_usage": f"{mem}%",
        "disk_usage": f"{disk}%",
        "actions_taken": actions
    }
