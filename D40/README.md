# CSV Chart Viewer

A Streamlit app for uploading a CSV file, inspecting the data, handling missing numeric values, and generating charts quickly.

## Features

- Upload any CSV file from your machine
- Preview the data and basic shape information
- Detect large datasets and warn when charts may be slow
- Option to fill missing numeric values with column means
- Generate one chart at a time:
  - Line
  - Bar
  - Scatter
  - Histogram
- Option to plot all chart types at once
- Download the cleaned CSV after processing
- Uses a polished Streamlit layout with custom styling

## Requirements

Install the Python packages listed in [requirements.txt](requirements.txt).

## Run Locally

```bash
streamlit run app.py
```

If you are using a virtual environment, activate it first and then run the command above.

## How to Use

1. Upload a CSV file.
2. Review the data preview and row/column counts.
3. Select whether to fill missing numeric values with the mean.
4. Choose the X axis and Y axis columns.
5. Pick a chart type or enable the option to plot all chart types.
6. Download the cleaned CSV if needed.

## Notes

- The X axis can be any column.
- The Y axis must be numeric.
- For bar charts, smaller category counts are easier to read.
- Large CSV files may take longer to render.

## Project Files

- [app.py](app.py) - main Streamlit app
- [requirements.txt](requirements.txt) - Python dependencies for deployment
