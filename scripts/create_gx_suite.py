import great_expectations as gx

context = gx.get_context(
    mode="file",
    project_root_dir="."
)

# Create the Expectation Suite
suite = gx.ExpectationSuite(
    name="raw_orders_quality"
)

# Add data quality rules
suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeUnique(
        column="id"
    )
)

suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="id"
    )
)

suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="user_id"
    )
)

suite.add_expectation(
    gx.expectations.ExpectColumnValuesToBeBetween(
        column="total_amount",
        min_value=0
    )
)

suite.add_expectation(
    gx.expectations.ExpectColumnValuesToNotBeNull(
        column="created_at"
    )
)

# Save the suite
context.suites.add(suite)

print(f"Created suite: {suite.name}")
print(f"Total expectations: {len(suite.expectations)}")