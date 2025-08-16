"""
AI Innovation Analyzer Configuration
Scoring criteria, company lists, and system settings.
"""

# Innovation Scoring Criteria - Optimized for Growth-Stage Companies
SCORING_CRITERIA = {
    "rd_investment": {
        "high": {"threshold": 15.0, "points": 3},     # >15% of revenue (higher for growth companies)
        "medium": {"threshold": 8.0, "points": 2},    # 8-15% of revenue 
        "low": {"threshold": 3.0, "points": 1}        # >3% of revenue
    },
    "new_products": {
        "high": {"threshold": 3, "points": 2},        # 3+ new product mentions (more realistic for smaller cos)
        "medium": {"threshold": 2, "points": 1},      # 2 new product mentions
        "low": {"threshold": 0, "points": 0}          # <2 mentions
    },
    "patents": {
        "high": {"threshold": 5, "points": 2},        # >5 patent filings (adjusted for small cap)
        "medium": {"threshold": 2, "points": 1},      # 2-5 patent filings
        "low": {"threshold": 0, "points": 0}          # <2 filings
    },
    "tech_adoption": {
        "max_points": 3,                              # AI/emerging tech focus (+1 each, max 3)
        "keywords": [
            "artificial intelligence", "AI", "machine learning", "deep learning",
            "neural networks", "blockchain", "quantum computing", "edge computing",
            "computer vision", "natural language processing", "generative AI",
            "large language models", "autonomous systems", "robotics", "automation"
        ]
    },
    "strategic_vision": {
        "max_points": 2,                              # Growth vision statements (+1 each, max 2)
        "keywords": [
            "innovation", "future", "disruptive", "breakthrough", "transform",
            "scale", "growth", "expansion", "market opportunity", "pioneering", 
            "next-generation", "cutting-edge", "game-changing"
        ]
    },
    "partnerships": {
        "max_points": 2,                              # Strategic partnerships crucial for growth (+1 each, max 2)
        "types": ["acquisition", "partnership", "collaboration", "joint venture", 
                 "strategic investment", "licensing", "integration"]
    }
}

# Maximum possible score: 14 points
MAX_INNOVATION_SCORE = (
    SCORING_CRITERIA["rd_investment"]["high"]["points"] +
    SCORING_CRITERIA["new_products"]["high"]["points"] +
    SCORING_CRITERIA["patents"]["high"]["points"] +
    SCORING_CRITERIA["tech_adoption"]["max_points"] +
    SCORING_CRITERIA["strategic_vision"]["max_points"] +
    SCORING_CRITERIA["partnerships"]["max_points"]
)

# AI-Related Companies (All Categories - Filterable by Type)
AI_COMPANIES = [
    # Large Cap AI Leaders
    {"symbol": "NVDA", "name": "NVIDIA Corporation", "category": "AI Hardware", "type": "Large Cap"},
    {"symbol": "GOOGL", "name": "Alphabet Inc.", "category": "AI Platform", "type": "Large Cap"},
    {"symbol": "MSFT", "name": "Microsoft Corporation", "category": "AI Platform", "type": "Large Cap"},
    {"symbol": "AAPL", "name": "Apple Inc.", "category": "AI Consumer", "type": "Large Cap"},
    {"symbol": "META", "name": "Meta Platforms Inc.", "category": "AI Platform", "type": "Large Cap"},
    {"symbol": "TSLA", "name": "Tesla Inc.", "category": "AI Automotive", "type": "Large Cap"},
    {"symbol": "AMD", "name": "Advanced Micro Devices", "category": "AI Hardware", "type": "Large Cap"},
    {"symbol": "INTC", "name": "Intel Corporation", "category": "AI Hardware", "type": "Large Cap"},
    {"symbol": "ORCL", "name": "Oracle Corporation", "category": "AI Enterprise", "type": "Large Cap"},
    {"symbol": "CRM", "name": "Salesforce Inc.", "category": "AI Enterprise", "type": "Large Cap"},
    {"symbol": "ADBE", "name": "Adobe Inc.", "category": "AI Creative", "type": "Large Cap"},
    {"symbol": "NOW", "name": "ServiceNow Inc.", "category": "AI Enterprise", "type": "Large Cap"},
    
    # Mid Cap AI Specialists
    {"symbol": "PLTR", "name": "Palantir Technologies", "category": "AI Analytics", "type": "Mid Cap"},
    {"symbol": "SNOW", "name": "Snowflake Inc.", "category": "AI Data", "type": "Mid Cap"},
    {"symbol": "DDOG", "name": "Datadog Inc.", "category": "AI Monitoring", "type": "Mid Cap"},
    {"symbol": "MDB", "name": "MongoDB Inc.", "category": "AI Database", "type": "Mid Cap"},
    {"symbol": "ANET", "name": "Arista Networks", "category": "AI Networking", "type": "Mid Cap"},
    {"symbol": "KLAC", "name": "KLA Corporation", "category": "AI Semiconductor", "type": "Mid Cap"},
    {"symbol": "SMCI", "name": "Super Micro Computer", "category": "AI Infrastructure", "type": "Mid Cap"},
    
    # Small Cap and Recent IPO AI Companies
    {"symbol": "AI", "name": "C3.ai Inc.", "category": "AI Software", "type": "Small Cap"},
    {"symbol": "PATH", "name": "UiPath Inc.", "category": "AI Automation", "type": "Small Cap"},
    {"symbol": "UPST", "name": "Upstart Holdings", "category": "AI Fintech", "type": "Small Cap"},
    {"symbol": "SOUN", "name": "SoundHound AI", "category": "AI Voice", "type": "Small Cap"},
    {"symbol": "BBAI", "name": "BigBear.ai Holdings", "category": "AI Analytics", "type": "Small Cap"},
    {"symbol": "ARM", "name": "Arm Holdings", "category": "AI Chips", "type": "Recent IPO"},
    {"symbol": "RGTI", "name": "Rigetti Computing", "category": "Quantum AI", "type": "Small Cap"},
    {"symbol": "IONQ", "name": "IonQ Inc.", "category": "Quantum AI", "type": "Small Cap"},
    {"symbol": "SPIR", "name": "Spire Global", "category": "AI Satellite", "type": "Small Cap"},
    {"symbol": "RBLX", "name": "Roblox Corporation", "category": "AI Gaming", "type": "Recent IPO"},
    
    # Emerging AI Companies
    {"symbol": "VEEV", "name": "Veeva Systems", "category": "AI Healthcare", "type": "Emerging"},
    {"symbol": "OKTA", "name": "Okta Inc.", "category": "AI Security", "type": "Emerging"},
    {"symbol": "ZS", "name": "Zscaler Inc.", "category": "AI Security", "type": "Emerging"},
    {"symbol": "CRWD", "name": "CrowdStrike Holdings", "category": "AI Security", "type": "Emerging"},
    {"symbol": "NET", "name": "Cloudflare Inc.", "category": "AI Edge", "type": "Emerging"},
    {"symbol": "TWLO", "name": "Twilio Inc.", "category": "AI Communications", "type": "Emerging"},
    {"symbol": "ZM", "name": "Zoom Video Communications", "category": "AI Communications", "type": "Emerging"},
    {"symbol": "DOCU", "name": "DocuSign Inc.", "category": "AI Documents", "type": "Emerging"},
    {"symbol": "SHOP", "name": "Shopify Inc.", "category": "AI Commerce", "type": "Emerging"},
    {"symbol": "SQ", "name": "Block Inc.", "category": "AI Fintech", "type": "Emerging"},
]

# Document Sources Configuration
DOCUMENT_SOURCES = {
    "sec_edgar": {
        "name": "SEC EDGAR Database",
        "url": "https://www.sec.gov/edgar/",
        "priority": 1,
        "document_types": ["10-K", "10-Q", "8-K"],
        "free": True
    },
    "seeking_alpha": {
        "name": "Seeking Alpha",
        "url": "https://seekingalpha.com/",
        "priority": 2,
        "document_types": ["earnings_transcripts"],
        "free": True,
        "premium": True
    },
    "marketbeat": {
        "name": "MarketBeat",
        "url": "https://www.marketbeat.com/",
        "priority": 3,
        "document_types": ["earnings_transcripts"],
        "free": True
    },
    "quartr": {
        "name": "Quartr.dev",
        "url": "https://quartr.com/",
        "priority": 4,
        "document_types": ["earnings_transcripts"],
        "accuracy": "high",
        "speaker_id": True
    },
    "earnings_call_ai": {
        "name": "EarningsCall.ai",
        "url": "https://earningscall.ai/",
        "priority": 5,
        "document_types": ["earnings_transcripts"],
        "ai_powered": True,
        "sentiment_analysis": True
    },
    "company_ir": {
        "name": "Company Investor Relations",
        "priority": 1,
        "document_types": ["annual_reports", "earnings_transcripts"],
        "reliability": "high"
    }
}

# LangExtract Model Configuration
MODEL_CONFIG = {
    "primary_model": "gemini-1.5-flash",
    "fallback_model": "gemini-1.5-pro",
    "chunk_size": 8000,
    "chunk_overlap": 1000,
    "max_workers": 3,
    "temperature": 0.1,
    "max_tokens": 4000
}

# Output Configuration
OUTPUT_CONFIG = {
    "csv_filename": "ai_innovation_rankings_{date}.csv",
    "json_filename": "ai_innovation_data_{date}.json",
    "html_report": "ai_innovation_report_{date}.html",
    "include_timestamp": True,
    "sort_by": "total_score",
    "sort_descending": True,
    "max_summary_length": 200,
    "max_differentiation_length": 150
}

# Analysis Configuration
ANALYSIS_CONFIG = {
    "min_companies_to_analyze": 5,
    "max_companies_to_analyze": 50,
    "request_delay_seconds": 2,  # Delay between API requests
    "max_retries": 3,
    "timeout_seconds": 30,
    "cache_documents": True,
    "cache_duration_days": 7
}

# Company Type Filtering Configuration
COMPANY_FILTER_CONFIG = {
    "available_types": [
        "Large Cap",     # Established AI leaders (NVIDIA, Google, Microsoft)
        "Mid Cap",       # Growing AI specialists (Palantir, Snowflake)
        "Small Cap",     # Emerging AI innovators (C3.ai, UiPath, SoundHound)
        "Recent IPO",    # Companies that went public recently (ARM Holdings, Roblox)
        "Emerging"       # Fast-growing AI companies (CrowdStrike, Cloudflare)
    ],
    "default_types": ["Small Cap", "Recent IPO", "Emerging"],  # Default selection
    "descriptions": {
        "Large Cap": "Established AI leaders with market cap >$200B (NVIDIA, Google, Microsoft)",
        "Mid Cap": "Growing AI specialists with market cap $10B-$200B (Palantir, Snowflake)",
        "Small Cap": "Emerging AI innovators with market cap $2B-$10B (C3.ai, UiPath)",
        "Recent IPO": "Companies that went public in the last 2-3 years (ARM Holdings, Roblox)",
        "Emerging": "Fast-growing AI companies with strong innovation focus (CrowdStrike, Cloudflare)"
    }
}

# Helper Functions
def get_companies_by_type(company_types=None):
    """
    Filter companies by type(s).
    
    Args:
        company_types (list): List of company types to include. 
                             If None, uses default types from config.
    
    Returns:
        list: Filtered list of companies
    """
    if company_types is None:
        company_types = COMPANY_FILTER_CONFIG["default_types"]
    
    return [company for company in AI_COMPANIES 
            if company.get("type") in company_types]

def get_available_company_types():
    """Get list of all available company types."""
    return COMPANY_FILTER_CONFIG["available_types"]

def get_company_type_description(company_type):
    """Get description for a specific company type."""
    return COMPANY_FILTER_CONFIG["descriptions"].get(company_type, "No description available")

def print_company_filter_options():
    """Print available filtering options for user selection."""
    print("Available Company Types for Analysis:")
    print("=" * 40)
    for i, comp_type in enumerate(get_available_company_types(), 1):
        description = get_company_type_description(comp_type)
        count = len([c for c in AI_COMPANIES if c.get("type") == comp_type])
        print(f"{i}. {comp_type} ({count} companies)")
        print(f"   {description}")
        print()
    
    default_types = COMPANY_FILTER_CONFIG["default_types"]
    print(f"Default selection: {', '.join(default_types)}")
    print(f"Total companies with default: {len(get_companies_by_type())}")

# Innovation Keywords for Enhanced Detection
INNOVATION_KEYWORDS = {
    "ai_technologies": [
        "artificial intelligence", "AI", "machine learning", "ML", "deep learning",
        "neural networks", "computer vision", "natural language processing", "NLP",
        "generative AI", "large language models", "LLM", "transformer models",
        "reinforcement learning", "supervised learning", "unsupervised learning",
        "foundation models", "multimodal AI", "AGI", "artificial general intelligence"
    ],
    "emerging_technologies": [
        "quantum computing", "quantum algorithms", "quantum supremacy", "quantum advantage",
        "blockchain", "distributed ledger", "cryptocurrency", "DeFi", "web3",
        "edge computing", "5G", "6G", "IoT", "Internet of Things",
        "augmented reality", "AR", "virtual reality", "VR", "mixed reality", "metaverse",
        "autonomous vehicles", "self-driving", "robotics", "automation", "digital twins"
    ],
    "innovation_indicators": [
        "breakthrough", "revolutionary", "cutting-edge", "next-generation",
        "pioneering", "innovative", "disruptive", "transformative",
        "state-of-the-art", "advanced", "novel", "unprecedented", "groundbreaking",
        "paradigm shift", "game-changing", "first-of-its-kind"
    ],
    "research_terms": [
        "research and development", "R&D", "innovation lab", "research center",
        "patent filing", "intellectual property", "IP portfolio",
        "proof of concept", "prototype", "pilot program", "beta testing",
        "innovation hub", "skunkworks", "incubator", "accelerator"
    ],
    "product_development": [
        "product launch", "new product", "product line", "service offering",
        "platform development", "solution development", "feature release",
        "product roadmap", "go-to-market", "commercial launch"
    ],
    "strategic_partnerships": [
        "strategic partnership", "joint venture", "collaboration", "alliance",
        "acquisition", "merger", "investment", "consortium", "ecosystem"
    ]
}

# Competitive Analysis Framework
COMPETITIVE_FACTORS = [
    "market_leadership",
    "technological_superiority", 
    "patent_portfolio_strength",
    "ecosystem_integration",
    "developer_community",
    "strategic_partnerships",
    "financial_resources",
    "talent_acquisition",
    "innovation_speed",
    "market_execution"
]

# Export these for easy importing
__all__ = [
    'SCORING_CRITERIA',
    'MAX_INNOVATION_SCORE', 
    'AI_COMPANIES',
    'DOCUMENT_SOURCES',
    'MODEL_CONFIG',
    'OUTPUT_CONFIG',
    'ANALYSIS_CONFIG',
    'COMPANY_FILTER_CONFIG',
    'INNOVATION_KEYWORDS',
    'COMPETITIVE_FACTORS',
    'get_companies_by_type',
    'get_available_company_types',
    'get_company_type_description',
    'print_company_filter_options'
]
