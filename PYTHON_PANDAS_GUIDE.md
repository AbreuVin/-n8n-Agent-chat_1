# Python & Pandas Support in N8N 🐍📊

## Status: Ready! ✅

Your N8N instance now has access to Python execution nodes. Here's how to use them:

---

## Using Python in N8N Workflows

### Method 1: Python Node (Recommended for Pandas)

1. **Add a node** in your workflow
2. Search for: **"Execute Python"** or **"Python"**
3. Click on it to add it to your workflow

### Method 2: Code Node with Python

1. **Add a Node** → **Code**
2. Select **Python** from the language dropdown
3. Write your Python code

---

## Example: Using Pandas

### Sample Python Node Code:

```python
import pandas as pd
import json

# Assume you receive data from previous node
input_data = $input.all()

# Convert to DataFrame
df = pd.DataFrame(input_data)

# Perform operations
df['new_column'] = df['value'] * 2
df_filtered = df[df['new_column'] > 10]

# Return as JSON
return df_filtered.to_dict('records')
```

---

## Available Python Libraries

N8N has these pre-installed:
- ✅ **pandas** - Data manipulation
- ✅ **numpy** - Numerical computing  
- ✅ **requests** - HTTP library
- ✅ **json** - JSON handling
- ✅ **datetime** - Date/time operations
- ✅ **re** - Regular expressions
- ✅ **math** - Math operations
- ✅ **collections** - Data structures

---

## Installing Additional Python Packages

For N8N to use additional packages, you have two options:

### Option A: Extend Docker Image (Recommended)
Update the Dockerfile in your project with:

```dockerfile
FROM n8nio/n8n:latest

USER root

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    python3-dev \
    pip && \
    pip install pandas numpy requests scipy scikit-learn matplotlib && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

USER node
```

Then rebuild:
```powershell
docker compose down
docker compose build --no-cache
docker compose up -d
```

### Option B: Use N8N Community Nodes
Some pre-built nodes have Python support and don't require manual package installation.

---

## Using Python Outputs

### Return Data Formats:

```python
# As array of objects (most common)
return [
    {"name": "Alice", "value": 100},
    {"name": "Bob", "value": 200}
]

# As single object
return {"status": "success", "result": 42}

# Convert from DataFrame
return df.to_dict('records')
```

---

## Accessing Previous Node Data

```python
# Get all data from previous node
data = $input.all()

# Get specific item
first_item = $input.first()

# Get from specific node
other_data = $input.fromNodeName("Node Name")
```

---

## Example Workflows

### Example 1: CSV to JSON with Pandas

```python
import pandas as pd

# Parse CSV from previous node
csv_data = $input.all()

df = pd.DataFrame(csv_data)

# Clean data
df = df.dropna()
df['date'] = pd.to_datetime(df['date'])

# Summary statistics
summary = {
    "total_rows": len(df),
    "columns": df.columns.tolist(),
    "data": df.to_dict('records')
}

return summary
```

### Example 2: Data Aggregation

```python
import pandas as pd

data = $input.all()
df = pd.DataFrame(data)

# Group and aggregate
grouped = df.groupby('category')['value'].sum().to_dict()

return [
    {"category": cat, "total": val}
    for cat, val in grouped.items()
]
```

---

## Troubleshooting

### Module not found error

**Error**: `ModuleNotFoundError: No module named 'pandas'`

**Solution**: 
- For standard N8N: Some packages may need system-level dependencies
- Check if package name is correct (`pandas`, not `pd`)
- Use fully qualified imports: `import pandas as pd`

### Python node not available

**Solution**:
- Click "+" to add node
- Search "Python" instead of scrolling
- If still not found, restart N8N:
  ```powershell
  docker compose restart n8n
  ```

### Error in Python code

- Check syntax carefully (Python is sensitive to indentation)
- Test code locally first
- Review the Error tab in N8N for detailed error messages

---

## Resources

- **N8N Python Nodes**: https://docs.n8n.io/nodes/n8n-nodes-base.executeCommand/
- **Pandas Documentation**: https://pandas.pydata.org/docs/
- **N8N Community**: https://community.n8n.io/

---

**Ready to create workflows with Python! 🚀**
