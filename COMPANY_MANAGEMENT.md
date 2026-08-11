# AI Innovation Analyzer - Company Configuration Management

## Overview

The AI Innovation Analyzer now uses a flexible JSON-based configuration system for managing the list of AI companies to analyze. This allows for easy maintenance and updates without modifying code.

## Configuration Files

### `company_list.json`
The main configuration file containing all AI companies and metadata:

```json
{
  "ai_companies": [
    {
      "symbol": "NVDA",
      "name": "NVIDIA Corporation",
      "category": "AI Hardware",
      "type": "Large Cap"
    },
    // ... more companies
  ],
  "metadata": {
    "last_updated": "2025-08-15",
    "total_companies": 39,
    "description": "AI-Related Companies categorized by market cap and growth stage",
    "categories": {
      "Large Cap": "Established AI leaders with market cap >$200B",
      "Mid Cap": "Growing AI specialists with market cap $10B-$200B",
      "Small Cap": "Emerging AI innovators with market cap $2B-$10B",
      "Recent IPO": "Companies that went public in the last 2-3 years",
      "Emerging": "Fast-growing AI companies with strong innovation focus"
    }
  }
}
```

## Company Management Utility

### `manage_companies.py`
A command-line utility for managing the company list:

#### Commands

**List Companies**
```bash
# List all companies
python manage_companies.py list

# List companies of specific type
python manage_companies.py list "Small Cap"
python manage_companies.py list "Large Cap"
```

**Add Company**
```bash
python manage_companies.py add <symbol> <name> <category> <type>

# Example
python manage_companies.py add NVAI "NVIDIA AI Corp" "AI Hardware" "Large Cap"
```

**Remove Company**
```bash
python manage_companies.py remove <symbol>

# Example
python manage_companies.py remove NVAI
```

**Show Statistics**
```bash
python manage_companies.py stats
```

**Validate Company List**
```bash
python manage_companies.py validate
```

#### Features

- **Automatic Backups**: Creates timestamped backups before modifications
- **Validation**: Ensures data integrity and consistency
- **Statistics**: Shows distribution by type and category
- **Error Handling**: Robust error handling for common issues

## Company Types

### Large Cap (12 companies)
Established AI leaders with market cap >$200B
- Examples: NVDA, MSFT, GOOGL, META, TSLA, AMZN

### Mid Cap (7 companies)  
Growing AI specialists with market cap $10B-$200B
- Examples: PLTR, SNOW, CRM, NOW, AMD

### Small Cap (8 companies)
Emerging AI innovators with market cap $2B-$10B
- Examples: AI, PATH, UPST, SOUN, BBAI

### Recent IPO (2 companies)
Companies that went public in the last 2-3 years
- Examples: GTLB, S

### Emerging (10 companies)
Fast-growing AI companies with strong innovation focus
- Examples: SMCI, ARM, MRVL, AVGO, QCOM

## Configuration API

### Loading Companies
```python
from config.ai_innovation_config import load_companies_from_json, get_company_metadata

# Load all companies
companies = load_companies_from_json()

# Get metadata
metadata = get_company_metadata()
```

### Filtering by Type
```python
from config.ai_innovation_config import get_companies_by_type

# Get specific company types
small_caps = get_companies_by_type(['Small Cap'])
large_and_mid = get_companies_by_type(['Large Cap', 'Mid Cap'])
```

### Error Handling
The configuration system includes robust error handling:
- Missing JSON file
- Invalid JSON format
- Missing required fields
- Network/filesystem issues

## Integration with Analysis System

The JSON-based configuration seamlessly integrates with existing analysis scripts:

### `run_ai_analysis.py`
Main analysis with flexible recommendations and top 10 display

### `run_selective_analysis.py`
Interactive company type selection for focused analysis

### `ai_innovation_analyzer.py`
Core analyzer supports filtering by company types loaded from JSON

## Best Practices

### Adding Companies
1. Use consistent category naming
2. Verify company type classification
3. Run validation after changes
4. Keep backups of important configurations

### Maintenance
1. Regular validation checks
2. Update metadata when making changes
3. Review company classifications quarterly
4. Archive old backups periodically

### Performance
- JSON loading is cached for performance
- Large company lists (>100) load efficiently
- Filtering operations are optimized

## Troubleshooting

### Common Issues

**"Company list file not found"**
- Ensure `company_list.json` exists in the root directory
- Check file permissions

**"Invalid JSON format"**
- Use `python manage_companies.py validate` to check syntax
- Review JSON structure against the schema

**"Duplicate company symbol"**
- Each company symbol must be unique
- Use validation to identify duplicates

**"Missing required fields"**
- All companies need: symbol, name, category, type
- Validation will identify incomplete entries

### Recovery
If the JSON file becomes corrupted:
1. Restore from automatic backup (`.backup_*` files)
2. Use git to revert to last known good state
3. Rebuild from company data in code comments

## Migration Notes

### From Hardcoded Lists
The system automatically migrated from hardcoded company lists to JSON configuration while maintaining:
- All existing company data
- Category and type classifications  
- Backward compatibility with existing scripts

### Future Enhancements
- Support for additional company metadata (market cap, IPO date, etc.)
- Integration with external data sources
- Automated company discovery and classification
- Real-time market data integration

## Examples

### Basic Usage
```bash
# Show current statistics
python manage_companies.py stats

# List all Small Cap companies
python manage_companies.py list "Small Cap"

# Add a new company
python manage_companies.py add NEWAI "New AI Company" "AI Software" "Emerging"

# Validate the list
python manage_companies.py validate
```

### Advanced Operations
```python
# Load and analyze specific company types
from config.ai_innovation_config import get_companies_by_type
from ai_innovation_analyzer import AIInnovationAnalyzer

# Focus on emerging companies
emerging_companies = get_companies_by_type(['Emerging', 'Recent IPO'])
analyzer = AIInnovationAnalyzer()

# Run targeted analysis
results = analyzer.analyze_companies(emerging_companies)
```

## Support

For issues or questions about the configuration system:
1. Run validation to check data integrity
2. Check backup files for recovery options
3. Review error messages for specific guidance
4. Test with a minimal company list for debugging

The JSON-based configuration system provides a robust, maintainable foundation for managing AI company data while supporting the advanced analysis capabilities of the AI Innovation Analyzer.
