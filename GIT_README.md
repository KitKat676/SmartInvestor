# 🤖 SmartInvestor: AI Innovation Analyzer

**Version**: 1.0.0  
**Author**: Diya Krishnan  
**Date**: August 15, 2025

An AI-powered investment analysis tool that evaluates innovation metrics across 39+ AI companies to identify the most promising investment opportunities.

## 🎯 Overview

The AI Innovation Analyzer processes annual reports and CEO earnings call transcripts to score companies based on:
- **R&D Investment** (0-3 points)
- **New Product Development** (0-2 points)  
- **Patent Activity** (0-2 points)
- **Technology Adoption** (0-3 points)
- **Strategic Vision** (0-2 points)
- **Partnerships & Acquisitions** (0-2 points)

**Maximum Score**: 14 points

## 🏢 Companies Analyzed

39 AI-related companies including:
- **Major Tech**: NVIDIA, Google, Microsoft, Apple, Meta
- **Hardware**: AMD, Intel, Qualcomm, ARM Holdings
- **Platforms**: Palantir, Snowflake, MongoDB
- **Emerging**: OpenAI, Anthropic, Scale AI, Hugging Face
- **Recent IPOs**: Reddit, Arm Holdings, Instacart

## 🚀 Quick Start

```bash
# 1. Clone repository
git clone <repository-url>
cd SmartInvestor

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set API key
echo "GOOGLE_API_KEY=your_key_here" > .env

# 4. Run test analysis
python test_analyzer.py

# 5. Analyze companies
python run_ai_analysis.py --test    # Test on 3 companies
python run_ai_analysis.py           # Full analysis (10 companies)
```

## 📊 Sample Results

Based on recent analysis:
1. **Alphabet (GOOGL)** - Score: 11/14 - Industry leader in AI innovation
2. **Microsoft (MSFT)** - Score: 7/14 - Strong AI platform development
3. **NVIDIA (NVDA)** - Score: 6/14 - AI hardware dominance

## 🔧 Technical Stack

- **Python 3.11+**
- **LangExtract** - Google's structured text extraction library
- **Google Gemini API** - Large language model for analysis
- **Data Sources**: SEC EDGAR, company investor relations, earnings transcripts
- **Output**: CSV rankings with detailed scoring breakdown

## 📈 Features

- ✅ Real-time document fetching from multiple sources
- ✅ AI-powered text analysis and extraction
- ✅ Configurable scoring criteria
- ✅ Comprehensive test suite
- ✅ CSV export with investment recommendations
- ✅ Command-line interface with progress tracking
- ✅ 39+ pre-configured AI companies

## 🧪 Testing

```bash
# Run full test suite
python test_analyzer.py

# Test specific functionality
python -c "from ai_innovation_analyzer import AIInnovationAnalyzer; print('✅ Import successful')"
```

## 📁 Project Structure

```
SmartInvestor/
├── ai_innovation_analyzer.py      # Main analyzer class
├── run_ai_analysis.py            # Command-line interface
├── data_fetcher.py               # Document retrieval system
├── test_analyzer.py              # Comprehensive test suite
├── config/
│   ├── ai_innovation_config.py   # Scoring criteria & companies
│   └── langextract_config.py     # LangExtract configuration
├── examples/                     # LangExtract demo scripts
├── notebooks/                    # Jupyter analysis notebooks
├── data/                         # Sample documents
├── output/                       # Generated analysis results
└── requirements.txt              # Dependencies
```

## 🔑 Configuration

### API Keys Required:
- **Google Gemini API** - For LLM-powered text analysis
- Get your key at: https://aistudio.google.com/

### Scoring Criteria:
Fully configurable in `config/ai_innovation_config.py`:
- R&D thresholds and point values
- Innovation keyword sets
- Company categories and symbols

## 📊 Output Format

Results exported to CSV with columns:
- Company ranking and basic info
- Detailed score breakdown by category
- Innovation summary and competitive analysis
- R&D percentages and metrics
- Investment recommendations

## 🔄 Version History

- **v1.0.0** (Aug 15, 2025) - Initial release with full AI innovation analysis system

## 📧 Contact

**Diya Krishnan**  
Email: diyak@andrew.cmu.edu  
Project: SmartInvestor AI Innovation Analyzer

---
*Built with LangExtract and powered by Google Gemini AI* 🚀
