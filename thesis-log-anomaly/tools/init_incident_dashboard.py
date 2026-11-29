"""Create the local dashboard password once, preserving existing workflow secrets."""
import secrets
from pathlib import Path


def main():
    path = Path(__file__).resolve().parents[1] / ".env.n8n"
    content = path.read_text(encoding="utf-8")
    if any(line.startswith("DASHBOARD_PASSWORD=") and line.split("=", 1)[1].strip() for line in content.splitlines()):
        print("Dashboard password already configured in .env.n8n")
        return
    lines = [line for line in content.splitlines() if not line.startswith("DASHBOARD_PASSWORD=")]
    lines.append("DASHBOARD_PASSWORD=" + secrets.token_urlsafe(24))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("Dashboard password saved to .env.n8n. Open that local file to sign in.")


if __name__ == "__main__":
    main()
