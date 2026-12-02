import great_expectations as gx

context = gx.get_context(
    mode="file",
    project_root_dir="."
)

# Retrieve the existing Data Asset and Batch Definition
data_source = context.data_sources.get("foodflow_postgres")

asset = data_source.get_asset("raw_orders")

batch_definition = asset.get_batch_definition(
    "raw_orders_batch"
)

# Retrieve the Expectation Suite
suite = context.suites.get("raw_orders_quality")

# Link the batch definition and suite
validation_definition = gx.ValidationDefinition(
    name="validate_raw_orders",
    data=batch_definition,
    suite=suite
)

# Persist it in the Data Context
context.validation_definitions.add(validation_definition)

print("Validation Definition created!")
print("Name:", validation_definition.name)