# LangExtract Configuration

# Default extraction configurations
DEFAULT_CONFIG = {
    "model": "gemini-1.5-flash",
    "chunk_size": 6000,
    "chunk_overlap": 500,
    "max_workers": 2,
    "temperature": 0.1,
    "max_tokens": 4000
}

# Model configurations
MODELS = {
    "gemini-1.5-flash": {
        "provider": "google",
        "api_key_env": "GOOGLE_API_KEY",
        "strengths": ["fast", "cost-effective", "good for basic extraction"],
        "best_for": ["simple documents", "high-volume processing"]
    },
    "gemini-1.5-pro": {
        "provider": "google", 
        "api_key_env": "GOOGLE_API_KEY",
        "strengths": ["high accuracy", "complex reasoning", "structured outputs"],
        "best_for": ["complex documents", "nuanced extraction"]
    },
    "gpt-4o": {
        "provider": "openai",
        "api_key_env": "OPENAI_API_KEY", 
        "strengths": ["excellent accuracy", "complex understanding"],
        "best_for": ["high-stakes extraction", "complex schemas"]
    },
    "gpt-4o-mini": {
        "provider": "openai",
        "api_key_env": "OPENAI_API_KEY",
        "strengths": ["fast", "cost-effective", "good accuracy"],
        "best_for": ["balanced performance", "moderate complexity"]
    }
}

# Domain-specific schemas
FINANCIAL_SCHEMA = [
    {
        "company_name": "Apple Inc.",
        "stock_symbol": "AAPL", 
        "quarter": "Q4 2024",
        "total_revenue": "$89.5 billion",
        "revenue_growth": "12%",
        "net_income": "$22.3 billion",
        "earnings_per_share": "$1.64",
        "gross_margin": "46.2%",
        "operating_margin": "30.7%",
        "key_segments": {
            "iphone": "$46.2 billion",
            "services": "$25.0 billion",
            "mac": "$7.7 billion"
        },
        "guidance": {
            "next_quarter_revenue": "$125 billion",
            "growth_expectations": "8-12%"
        },
        "ceo_statement": "Strong performance across all segments",
        "risk_factors": ["market competition", "supply chain"],
        "cash_position": "$162.1 billion"
    }
]

INVESTMENT_SCHEMA = [
    {
        "company_name": "Tesla Inc.",
        "stock_symbol": "TSLA",
        "recommendation": "BUY",
        "target_price": "$350.00",
        "current_price": "$242.50", 
        "upside_potential": "44%",
        "investment_thesis": "Market leader in electric vehicles",
        "key_strengths": [
            "market leadership",
            "brand loyalty", 
            "innovation pipeline"
        ],
        "key_risks": [
            "increased competition",
            "regulatory challenges",
            "execution risk"
        ],
        "valuation_metrics": {
            "pe_ratio": "45.2x",
            "ev_ebitda": "28.5x", 
            "price_sales": "6.8x",
            "peg_ratio": "1.2x"
        },
        "financial_metrics": {
            "revenue_ttm": "$96.8 billion",
            "gross_margin": "19.3%",
            "free_cash_flow": "$7.5 billion"
        }
    }
]

MEDICAL_SCHEMA = [
    {
        "patient_info": {
            "name": "John Smith",
            "age": "58",
            "mrn": "123456789"
        },
        "chief_complaint": "chest pain and shortness of breath",
        "medical_history": [
            "hypertension",
            "diabetes type 2",
            "hyperlipidemia"
        ],
        "medications": [
            {
                "name": "Lisinopril", 
                "dose": "10mg",
                "frequency": "daily"
            }
        ],
        "allergies": [
            {
                "allergen": "Penicillin",
                "reaction": "rash"
            }
        ],
        "vital_signs": {
            "blood_pressure": "140/90 mmHg",
            "heart_rate": "85 bpm",
            "temperature": "98.6°F"
        },
        "diagnosis": "acute coronary syndrome",
        "treatment_plan": [
            "cardiology consult",
            "cardiac catheterization"
        ]
    }
]

# Output configurations
OUTPUT_CONFIG = {
    "save_json": True,
    "save_csv": True,
    "generate_html": True,
    "output_directory": "output",
    "filename_prefix": "langextract_results"
}
