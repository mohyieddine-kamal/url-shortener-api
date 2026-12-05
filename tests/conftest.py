import os

# Tests need a PostgreSQL database in DATABASE_URL (see README).
# A fixed API key is used so the tests don't depend on your .env.
os.environ["API_KEY"] = "test-api-key"
