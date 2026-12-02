import os
import great_expectations as gx
from dotenv import load_dotenv
from sqlalchemy import URL

load_dotenv()

# Create or load a persistent GX context
context = gx.get_context(
    mode="file",
    project_root_dir="."
)

# Build the connection URL safely
connection_url = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("PGUSER"),
    password=os.getenv("PGPASSWORD"),
    host=os.getenv("PGHOST"),
    port=int(os.getenv("PGPORT")),
    database=os.getenv("PGDATABASE"),
)

# Register PostgreSQL
data_source = context.data_sources.add_postgres(
    name="foodflow_postgres",
    connection_string=connection_url.render_as_string(
        hide_password=False
    ),
)

print("Persistent Data Context:", type(context).__name__)
print("Data Source:", data_source.name)