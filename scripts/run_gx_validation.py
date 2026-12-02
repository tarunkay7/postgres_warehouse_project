import great_expectations as gx

context = gx.get_context(
    mode="file",
    project_root_dir="."
)

# Retrieve the validation definition
validation_definition = context.validation_definitions.get(
    "validate_raw_orders"
)

# Execute validation against PostgreSQL
results = validation_definition.run()

print("\n========== DATA QUALITY RESULTS ==========")
print("Overall success:", results.success)

for result in results.results:
    config = result.expectation_config
    print(
        f"{config.type}: "
        f"{'PASS' if result.success else 'FAIL'}"
    )

print("==========================================")