# LangExtract Usage Guide

## 🚀 Quick Start

```bash
# 1. Set up your API keys in .env
echo "GOOGLE_API_KEY=your_key_here" >> .env

# 2. Run the quick start script
python quickstart.py

# 3. Try the examples
python examples/basic_extraction.py
python examples/financial_analysis.py
```

## 📋 Core Concepts

### 1. Schema-Based Extraction
LangExtract uses example-based schemas to guide extraction:

```python
schema = [
    {
        "company": "Apple Inc.",
        "revenue": "$89.5 billion", 
        "growth": "12%",
        "ceo": "Tim Cook"
    }
]
```

### 2. Source Grounding
Every extraction is mapped to its exact location in the source text, enabling:
- Verification of extracted data
- Visual highlighting in interactive visualizations
- Traceability back to original content

### 3. Chunking Strategy
For long documents, LangExtract automatically:
- Splits text into manageable chunks
- Maintains context with overlapping sections
- Processes chunks in parallel for efficiency

## 🎯 Use Cases for SmartInvestor

### Financial Document Analysis
```python
# Earnings reports, SEC filings, research notes
financial_schema = [
    {
        "company": "Tesla Inc.",
        "quarter": "Q4 2024", 
        "revenue": "$25.2 billion",
        "growth_rate": "23%",
        "key_metrics": {
            "gross_margin": "19.3%",
            "free_cash_flow": "$7.5 billion"
        }
    }
]
```

### Investment Research Processing
```python
# Analyst reports, recommendations, valuations
investment_schema = [
    {
        "recommendation": "BUY",
        "target_price": "$350",
        "upside_potential": "44%",
        "valuation_metrics": {
            "pe_ratio": "45.2x",
            "ev_ebitda": "28.5x"
        },
        "risk_factors": ["competition", "regulation"]
    }
]
```

### Multi-Document Analysis
```python
# Process multiple documents in parallel
results = {}
for doc_name, text in documents.items():
    results[doc_name] = extract(
        text=text,
        schema=schema,
        model="gemini-1.5-flash",
        max_workers=4
    )
```

## ⚙️ Configuration Options

### Model Selection
- **gemini-1.5-flash**: Fast, cost-effective, good for simple extraction
- **gemini-1.5-pro**: High accuracy, complex reasoning, structured outputs  
- **gpt-4o**: Excellent accuracy, complex understanding
- **gpt-4o-mini**: Balanced performance, moderate complexity

### Processing Parameters
```python
extract(
    text=document,
    schema=schema,
    model="gemini-1.5-flash",
    chunk_size=6000,      # Characters per chunk
    chunk_overlap=500,    # Overlap between chunks
    max_workers=2,        # Parallel processing threads
    temperature=0.1       # Model creativity (0=deterministic)
)
```

## 📊 Output Formats

### JSON Results
```json
{
  "company": "Apple Inc.",
  "revenue": "$94.9 billion",
  "source_grounding": {
    "company": [{"start": 0, "end": 9}],
    "revenue": [{"start": 45, "end": 60}]
  }
}
```

### Interactive HTML Visualization
- Highlights extracted entities in original text
- Shows source grounding with colored annotations
- Enables easy verification and review

### CSV Export for Analysis
- Structured data ready for spreadsheet analysis
- Comparative analysis across multiple documents
- Time series analysis of financial metrics

## 🔧 Best Practices

### Schema Design
1. **Provide Good Examples**: Include diverse, realistic examples
2. **Be Specific**: Use exact formats for dates, currencies, percentages
3. **Include Context**: Add related fields that appear together
4. **Test Iteratively**: Refine schema based on results

### Document Processing
1. **Chunk Appropriately**: Balance context vs. processing speed
2. **Use Parallel Processing**: Enable max_workers for large documents
3. **Handle Errors Gracefully**: Implement try-catch for robust processing
4. **Validate Results**: Check source grounding for accuracy

### Performance Optimization
1. **Choose Right Model**: Balance speed vs. accuracy needs
2. **Optimize Chunk Size**: Larger chunks = better context, slower processing
3. **Batch Similar Documents**: Process related documents together
4. **Monitor API Usage**: Track costs and rate limits

## 🎨 Visualization Features

### Interactive HTML Reports
- Source text with highlighted extractions
- Hover effects showing extraction details
- Navigation between multiple extractions
- Export capabilities for sharing

### Comparative Dashboards
- Side-by-side document comparison
- Trend analysis across time periods
- Performance metrics visualization
- Risk factor aggregation

## 🚨 Error Handling

### Common Issues
1. **API Key Missing**: Check .env configuration
2. **Rate Limiting**: Implement delays between requests
3. **Large Documents**: Adjust chunk_size and max_workers
4. **Empty Results**: Refine schema with better examples

### Debugging Tips
1. **Check Source Grounding**: Verify extractions map correctly
2. **Test with Simple Text**: Start small and build complexity
3. **Review Schema Examples**: Ensure examples match target format
4. **Monitor API Responses**: Log errors for troubleshooting

## 📈 Advanced Features

### Multi-Pass Extraction
```python
# First pass: basic information
basic_results = extract(text, basic_schema, model="gemini-1.5-flash")

# Second pass: detailed analysis
detailed_results = extract(text, detailed_schema, model="gemini-1.5-pro")
```

### Custom Post-Processing
```python
def clean_financial_data(results):
    """Clean and standardize financial data."""
    for result in results:
        # Standardize currency formats
        if 'revenue' in result:
            result['revenue'] = standardize_currency(result['revenue'])
        
        # Parse percentages
        if 'growth_rate' in result:
            result['growth_rate_numeric'] = parse_percentage(result['growth_rate'])
    
    return results
```

### Integration with Data Pipelines
```python
# Example: Integration with pandas for analysis
import pandas as pd

def create_financial_dataframe(extraction_results):
    """Convert extraction results to pandas DataFrame."""
    data = []
    for doc_name, results in extraction_results.items():
        for result in results:
            result['document'] = doc_name
            data.append(result)
    
    return pd.DataFrame(data)

# Usage
df = create_financial_dataframe(parallel_results)
df.to_csv('financial_analysis.csv', index=False)
```

## 🔄 Model Comparison

### When to Use Each Model

**Gemini 1.5 Flash**
- ✅ High-volume processing
- ✅ Simple extraction tasks  
- ✅ Cost-sensitive applications
- ✅ Real-time processing

**Gemini 1.5 Pro**
- ✅ Complex document structures
- ✅ Nuanced extraction requirements
- ✅ High accuracy needs
- ✅ Structured output validation

**GPT-4o**
- ✅ Maximum accuracy requirements
- ✅ Complex reasoning tasks
- ✅ Novel document types
- ✅ Research applications

**GPT-4o Mini**
- ✅ Balanced performance/cost
- ✅ Production applications
- ✅ Moderate complexity tasks
- ✅ Reliable processing

## 📚 Resources

### Documentation
- [LangExtract GitHub](https://github.com/google/langextract)
- [Google AI Studio](https://makersuite.google.com/)
- [OpenAI API Documentation](https://platform.openai.com/docs)

### Community
- GitHub Issues for bug reports
- Stack Overflow for questions
- Discord/Slack communities for discussions

### Example Datasets
- SEC Edgar filings
- Yahoo Finance data
- Company annual reports
- Investment research reports

## 🎯 SmartInvestor Integration

### Automated Analysis Pipeline
1. **Document Ingestion**: RSS feeds, SEC filings, news articles
2. **Content Processing**: LangExtract for structured data
3. **Data Validation**: Source grounding verification
4. **Storage**: Database integration with extracted data
5. **Analysis**: Trend detection, comparative analysis
6. **Reporting**: Interactive dashboards and alerts

### Investment Workflow
1. **Earnings Season**: Automated earnings report processing
2. **Research Analysis**: Analyst report extraction and comparison  
3. **Risk Assessment**: Automated risk factor identification
4. **Portfolio Review**: Multi-company comparative analysis
5. **Market Monitoring**: Real-time news and announcement processing

This guide provides a comprehensive foundation for using LangExtract in your SmartInvestor project. Start with the examples and gradually build more sophisticated extraction pipelines!
