ENABLE_PROXY_FIX = True
# Fly Proxy puts the app's own address last in X-Forwarded-For, after the visitor's.
PROXY_FIX_CONFIG = {"x_for": 2, "x_proto": 1, "x_host": 0, "x_port": 0, "x_prefix": 0}
SESSION_COOKIE_SECURE = True
