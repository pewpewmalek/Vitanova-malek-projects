import os

def get_config() -> dict:
    critical_vars = ["DB_URL", "REDIS_URL", "ZEPTOMAIL_TOKEN"]
    defaults = {
        "DB_URL": "mysql+aiomysql://root:password@localhost:3306/vnias",
        "REDIS_URL": "redis://localhost:6379/0",
        "ZEPTOMAIL_TOKEN": "default_token",
        "FROM_EMAIL": "noreply@vnias.org",
        "MAX_UPLOAD_MB": "20"
    }
    config = {}
    for key, default_val in defaults.items():
        val = os.getenv(key)
        if val is None:
            val = default_val
            if key in critical_vars:
                print(f"WARNING: {key} is not set — using default value")
        config[key] = val
    return config

if __name__ == "__main__":
    print(get_config())