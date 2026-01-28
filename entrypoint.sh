#!/bin/bash

# If REDIS_HOST is not set, default to "redis" (container name)
# In local dev you override this; in containers "redis" resolves to the Redis container
export APP_REDIS_HOST=${APP_REDIS_HOST:-redis}
export APP_REDIS_PORT=${APP_REDIS_PORT:-6379}

echo "Connecting to Redis at $APP_REDIS_HOST:$APP_REDIS_PORT"

# Execute the main command (whatever was passed to this script)
exec "$@"
