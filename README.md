# LangExtract Demo Project & AI Innovation Analyzer

This project demonstrates the capabilities of Google's LangExtract library for extracting structured information from unstructured text documents, with a specialized **AI Innovation Analyzer** for investment decision-making.

## 🚀 AI Innovation Analyzer

The **AI Innovation Analyzer** is an AI-powered application that analyzes annual reports and CEO call transcripts to identify highly innovative AI companies for investment based on specific innovation criteria.

### Innovation Scoring Criteria

- **R&D Investment**: >10% of revenue (+3 points), 5-10% (+2 points), >0% (+1 point)
- **New Products**: 5+ mentions (+2 points), 3-4 mentions (+1 point) 
- **Patents**: >10 filings (+2 points), 5-10 filings (+1 point)
- **Technology Adoption**: AI/emerging tech mentions (+1 each, max 3 points)
- **Strategic Vision**: CEO innovation statements (+1 each, max 2 points)
- **Partnerships**: Innovation partnerships/acquisitions (+1 each, max 2 points)

**Maximum Score**: 14 points

### Data Sources

- **Annual Reports**: SEC EDGAR Database, Company IR websites
- **CEO Transcripts**: Seeking Alpha, MarketBeat, Quartr.dev, Company IR
- **Coverage**: 40+ AI-related companies including recent IPOs

### Quick Start

```bash
# 1. Set up API keys
echo "GOOGLE_API_KEY=your_key_here" >> .env

# 2. Test the setup
python test_analyzer.py

# 3. Run analysis (test mode)
python run_ai_analysis.py --test

# 4. Full analysis
python run_ai_analysis.py
```

### Output

The analyzer generates a CSV file with:
- Company rankings by innovation score
- Detailed scoring breakdown
- Innovation summaries
- Competitive differentiation analysis

## 📋 LangExtract Features Demonstrated

1. **Basic Text Extraction** - Simple entity extraction with source grounding
2. **Financial Document Processing** - Extract investment data from financial reports
3. **Medical Text Analysis** - Process clinical notes and extract medical information
4. **Long Document Processing** - Handle large documents efficiently
5. **Interactive Visualization** - Generate HTML visualizations of extractions
6. **Multiple LLM Support** - Examples with different model providers

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up your API keys in `.env`:
   ```
   GOOGLE_API_KEY=your_gemini_api_key
   OPENAI_API_KEY=your_openai_api_key
   ```

3. Run the examples:
   ```bash
   python examples/basic_extraction.py
   python examples/financial_analysis.py
   python ai_innovation_analyzer.py
   ```

## Project Structure

- `ai_innovation_analyzer.py` - **Main AI Innovation Analyzer**
- `run_ai_analysis.py` - **Command-line interface for analysis**
- `test_analyzer.py` - **Test suite for verification**
- `data_fetcher.py` - **Document retrieval from multiple sources**
- `config/ai_innovation_config.py` - **Scoring criteria and company lists**
- `examples/` - Demo scripts showing different use cases
- `data/` - Sample documents for processing
- `output/` - Generated visualizations and results
- `notebooks/` - Jupyter notebooks for interactive exploration
- `config/` - Configuration files and schemas
