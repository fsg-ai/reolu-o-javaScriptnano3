import json
import os
import platform
import shutil
import subprocess
from datetime import datetime, timezone

def run_cmd(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, text=True).strip()
    except Exception:
        return "N/A"

# Cria a pasta public se ela não existir
os.makedirs("public", exist_ok=True)

disk = shutil.disk_usage("/")

info = {
    "coletado_em_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
    "sistema_operacional": run_cmd("lsb_release -ds 2>/dev/null || uname -s"),
    "cpu_nucleos": os.cpu_count(),
    "disco_total_gb": round(disk.total / (1024**3), 2),
    "disco_livre_gb": round(disk.free / (1024**3), 2),
    "python_versao": platform.python_version(),
}

# Salva o arquivo direto na pasta que vai para o GitHub Pages
with open("public/dados.json", "w", encoding="utf-8") as f:
    json.dump(info, f, indent=2, ensure_ascii=False)

print("Arquivo public/dados.json gerado com sucesso!")