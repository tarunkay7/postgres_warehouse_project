import great_expectations as gx

context = gx.get_context(
    mode="file",
    project_root_dir="."
)

# Retrieve the existing PostgreSQL Data Source
data_source = context.data_sources.get("foodflow_postgres")

# Register the raw.orders table
asset = data_source.add_table_asset(
    name="raw_orders",
    table_name="orders",
    schema_name="raw",
)

# Create a batch definition
batch_definition = asset.add_batch_definition_whole_table(
    name="raw_orders_batch"
)

print("Data Asset:", asset.name)
print("Batch Definition:", batch_definition.name)