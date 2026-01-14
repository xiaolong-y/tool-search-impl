"""Data tools - Analytics, visualization, and data processing."""

from ..catalog import AccessLevel, Domain, ToolDefinition

DATA_TOOLS = [
    # Data loading
    ToolDefinition(
        name="load_csv",
        description="Load data from a CSV file into a dataframe",
        input_schema={
            "type": "object",
            "properties": {
                "path": {"type": "string"},
                "delimiter": {"type": "string", "default": ","},
                "header": {"type": "boolean", "default": True},
                "encoding": {"type": "string", "default": "utf-8"}
            },
            "required": ["path"]
        },
        domain=Domain.DATA,
        tags=["csv", "load", "import", "data"],
        keywords=["csv", "load", "read", "pandas", "dataframe"],
    ),
    ToolDefinition(
        name="load_json",
        description="Load data from a JSON file",
        input_schema={
            "type": "object",
            "properties": {
                "path": {"type": "string"},
                "lines": {"type": "boolean", "default": False, "description": "JSON Lines format"}
            },
            "required": ["path"]
        },
        domain=Domain.DATA,
        tags=["json", "load", "import"],
        keywords=["json", "load", "read", "parse"],
    ),
    ToolDefinition(
        name="load_parquet",
        description="Load data from a Parquet file",
        input_schema={
            "type": "object",
            "properties": {
                "path": {"type": "string"},
                "columns": {"type": "array", "items": {"type": "string"}}
            },
            "required": ["path"]
        },
        domain=Domain.DATA,
        tags=["parquet", "load", "columnar"],
        keywords=["parquet", "load", "arrow", "columnar"],
    ),
    # Data analysis
    ToolDefinition(
        name="describe_data",
        description="Get statistical summary of a dataset",
        input_schema={
            "type": "object",
            "properties": {
                "data_id": {"type": "string", "description": "Reference to loaded data"},
                "percentiles": {"type": "array", "items": {"type": "number"}}
            },
            "required": ["data_id"]
        },
        domain=Domain.DATA,
        tags=["statistics", "summary", "describe"],
        keywords=["describe", "statistics", "summary", "mean", "std"],
    ),
    ToolDefinition(
        name="filter_data",
        description="Filter rows in a dataset based on conditions",
        input_schema={
            "type": "object",
            "properties": {
                "data_id": {"type": "string"},
                "condition": {"type": "string", "description": "Filter expression (e.g., 'age > 25')"}
            },
            "required": ["data_id", "condition"]
        },
        domain=Domain.DATA,
        tags=["filter", "query", "select"],
        keywords=["filter", "query", "where", "select", "subset"],
    ),
    ToolDefinition(
        name="aggregate_data",
        description="Aggregate data with groupby operations",
        input_schema={
            "type": "object",
            "properties": {
                "data_id": {"type": "string"},
                "group_by": {"type": "array", "items": {"type": "string"}},
                "agg_funcs": {"type": "object", "description": "Column: aggregation mapping"}
            },
            "required": ["data_id", "group_by", "agg_funcs"]
        },
        domain=Domain.DATA,
        tags=["aggregate", "groupby", "summarize"],
        keywords=["aggregate", "groupby", "sum", "count", "mean", "pivot"],
    ),
    ToolDefinition(
        name="join_data",
        description="Join two datasets together",
        input_schema={
            "type": "object",
            "properties": {
                "left_data_id": {"type": "string"},
                "right_data_id": {"type": "string"},
                "on": {"type": "array", "items": {"type": "string"}},
                "how": {"type": "string", "enum": ["inner", "left", "right", "outer"]}
            },
            "required": ["left_data_id", "right_data_id", "on"]
        },
        domain=Domain.DATA,
        tags=["join", "merge", "combine"],
        keywords=["join", "merge", "combine", "inner", "outer"],
    ),
    # Visualization
    ToolDefinition(
        name="create_chart",
        description="Create a visualization chart",
        input_schema={
            "type": "object",
            "properties": {
                "data_id": {"type": "string"},
                "chart_type": {
                    "type": "string",
                    "enum": ["line", "bar", "scatter", "histogram", "pie", "heatmap", "box"]
                },
                "x": {"type": "string", "description": "X-axis column"},
                "y": {"type": "string", "description": "Y-axis column"},
                "color": {"type": "string", "description": "Color grouping column"},
                "title": {"type": "string"}
            },
            "required": ["data_id", "chart_type"]
        },
        domain=Domain.DATA,
        tags=["chart", "plot", "visualization", "graph"],
        keywords=["chart", "plot", "graph", "visualize", "matplotlib", "plotly"],
    ),
    ToolDefinition(
        name="export_chart",
        description="Export a chart to file",
        input_schema={
            "type": "object",
            "properties": {
                "chart_id": {"type": "string"},
                "path": {"type": "string"},
                "format": {"type": "string", "enum": ["png", "svg", "pdf", "html"]}
            },
            "required": ["chart_id", "path"]
        },
        domain=Domain.DATA,
        tags=["export", "save", "chart"],
        keywords=["export", "save", "image", "png", "svg"],
    ),
    # Machine learning
    ToolDefinition(
        name="train_model",
        description="Train a machine learning model",
        input_schema={
            "type": "object",
            "properties": {
                "data_id": {"type": "string"},
                "target": {"type": "string", "description": "Target column"},
                "features": {"type": "array", "items": {"type": "string"}},
                "model_type": {
                    "type": "string",
                    "enum": ["linear_regression", "logistic_regression", "random_forest", "xgboost"]
                },
                "params": {"type": "object"}
            },
            "required": ["data_id", "target", "model_type"]
        },
        domain=Domain.DATA,
        tags=["ml", "train", "model", "machine learning"],
        keywords=["train", "model", "ml", "sklearn", "fit"],
    ),
    ToolDefinition(
        name="predict",
        description="Make predictions with a trained model",
        input_schema={
            "type": "object",
            "properties": {
                "model_id": {"type": "string"},
                "data_id": {"type": "string"}
            },
            "required": ["model_id", "data_id"]
        },
        domain=Domain.DATA,
        tags=["ml", "predict", "inference"],
        keywords=["predict", "inference", "model", "ml"],
    ),
    ToolDefinition(
        name="evaluate_model",
        description="Evaluate model performance",
        input_schema={
            "type": "object",
            "properties": {
                "model_id": {"type": "string"},
                "test_data_id": {"type": "string"},
                "metrics": {"type": "array", "items": {"type": "string"}}
            },
            "required": ["model_id", "test_data_id"]
        },
        domain=Domain.DATA,
        tags=["ml", "evaluate", "metrics"],
        keywords=["evaluate", "metrics", "accuracy", "f1", "rmse"],
    ),
]
