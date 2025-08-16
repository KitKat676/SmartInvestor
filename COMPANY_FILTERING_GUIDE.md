# AI Innovation Analyzer - Company Type Filtering Guide

The AI Innovation Analyzer now supports flexible filtering by company type, allowing you to focus your analysis on specific categories of AI companies.

## Available Company Types

1. **Large Cap** (12 companies)
   - Established AI leaders with market cap >$200B
   - Examples: NVIDIA, Google, Microsoft, Apple, Meta

2. **Mid Cap** (7 companies)
   - Growing AI specialists with market cap $10B-$200B
   - Examples: Palantir, Snowflake, Datadog, MongoDB

3. **Small Cap** (8 companies)
   - Emerging AI innovators with market cap $2B-$10B
   - Examples: C3.ai, UiPath, SoundHound AI, Rigetti Computing

4. **Recent IPO** (2 companies)
   - Companies that went public in the last 2-3 years
   - Examples: ARM Holdings, Roblox

5. **Emerging** (10 companies)
   - Fast-growing AI companies with strong innovation focus
   - Examples: CrowdStrike, Cloudflare, Shopify, Zoom

## Usage Options

### 1. Interactive Selection
```bash
python run_selective_analysis.py
```
- Interactive menu to select company types
- Preview companies before analysis
- Confirmation before starting

### 2. Command Line Filtering
```bash
# List available company types
python run_ai_analysis.py --list-types

# Analyze only Small Cap companies
python run_ai_analysis.py --types "Small Cap"

# Analyze Small Cap and Emerging companies
python run_ai_analysis.py --types "Small Cap" "Emerging"

# Analyze Recent IPO companies in test mode
python run_ai_analysis.py --types "Recent IPO" --test
```

### 3. Programmatic Filtering
```python
from config.ai_innovation_config import get_companies_by_type
from ai_innovation_analyzer import AIInnovationAnalyzer

# Get specific company types
small_cap_companies = get_companies_by_type(["Small Cap"])
emerging_companies = get_companies_by_type(["Emerging"])

# Run analysis on specific types
analyzer = AIInnovationAnalyzer()
results = analyzer.analyze_all_companies(company_types=["Small Cap", "Emerging"])
```

## Default Behavior

If no company types are specified, the system uses these defaults:
- **Small Cap**
- **Recent IPO** 
- **Emerging**

This focuses on high-growth opportunities rather than established large-cap companies.

## Why Use Filtering?

- **Investment Focus**: Target specific market segments (growth vs. value)
- **Risk Management**: Analyze companies with similar risk profiles
- **Sector Analysis**: Compare innovation within specific company sizes
- **Time Efficiency**: Reduce analysis time by focusing on relevant companies
- **Resource Management**: Manage API costs by analyzing fewer companies

## Examples

### Focus on High-Growth Opportunities
```bash
python run_ai_analysis.py --types "Small Cap" "Recent IPO" "Emerging"
```

### Compare Established Leaders
```bash
python run_ai_analysis.py --types "Large Cap"
```

### Analyze Growing Specialists
```bash
python run_ai_analysis.py --types "Mid Cap"
```

### Quick Test of Quantum AI Companies
```bash
python -c "
from config.ai_innovation_config import get_companies_by_type, AI_COMPANIES
quantum_companies = [c for c in AI_COMPANIES if 'Quantum' in c['category']]
for c in quantum_companies:
    print(f'{c[\"name\"]} ({c[\"symbol\"]}) - {c[\"type\"]} - {c[\"category\"]}')
"
```

## Output

All filtered analyses include:
- CSV export with company type information
- JSON export with detailed analysis
- Innovation rankings focused on selected categories
- Type-specific statistics and insights

The filtering system maintains all existing functionality while providing maximum flexibility for targeted investment analysis.
