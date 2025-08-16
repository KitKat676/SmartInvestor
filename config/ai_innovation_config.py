"""
AI Innovation Analyzer Configuration
Scoring criteria, company lists, and system settings.
"""

# Innovation Scoring Criteria
SCORING_CRITERIA = {
    "rd_investment": {
        "high": {"threshold": 10.0, "points": 3},     # >10% of revenue
        "medium": {"threshold": 5.0, "points": 2},    # 5-10% of revenue
        "low": {"threshold": 0.0, "points": 1}        # >0% of revenue
    },
    "new_products": {
        "high": {"threshold": 5, "points": 2},        # 5+ new product mentions
        "medium": {"threshold": 3, "points": 1},      # 3-4 new product mentions
        "low": {"threshold": 0, "points": 0}          # <3 mentions
    },
    "patents": {
        "high": {"threshold": 10, "points": 2},       # >10 patent filings
        "medium": {"threshold": 5, "points": 1},      # 5-10 patent filings
        "low": {"threshold": 0, "points": 0}          # <5 filings
    },
    "tech_adoption": {
        "max_points": 3,                              # AI/blockchain mentions (+1 each, max 3)
        "keywords": [
            "artificial intelligence", "AI", "machine learning", "deep learning",
            "neural networks", "blockchain", "quantum computing", "edge computing",
            "computer vision", "natural language processing", "generative AI",
            "large language models", "autonomous systems", "robotics"
        ]
    },
    "strategic_vision": {
        "max_points": 2,                              # CEO innovation statements (+1 each, max 2)
        "keywords": [
            "innovation", "future", "revolutionary", "breakthrough", "transform",
            "disrupt", "next-generation", "cutting-edge", "pioneering", "advancing"
        ]
    },
    "partnerships": {
        "max_points": 2,                              # Innovation partnerships/acquisitions (+1 each, max 2)
        "types": ["acquisition", "partnership", "collaboration", "joint venture"]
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

# AI-Related Companies (including recent IPOs and emerging companies)
AI_COMPANIES = [
    # Large Cap AI Leaders
    {"symbol": "NVDA", "name": "NVIDIA Corporation", "category": "AI Hardware"},
    {"symbol": "GOOGL", "name": "Alphabet Inc.", "category": "AI Platform"},
    {"symbol": "MSFT", "name": "Microsoft Corporation", "category": "AI Platform"},
    {"symbol": "AAPL", "name": "Apple Inc.", "category": "AI Consumer"},
    {"symbol": "META", "name": "Meta Platforms Inc.", "category": "AI Platform"},
    {"symbol": "TSLA", "name": "Tesla Inc.", "category": "AI Automotive"},
    {"symbol": "AMD", "name": "Advanced Micro Devices", "category": "AI Hardware"},
    {"symbol": "INTC", "name": "Intel Corporation", "category": "AI Hardware"},
    {"symbol": "ORCL", "name": "Oracle Corporation", "category": "AI Enterprise"},
    {"symbol": "CRM", "name": "Salesforce Inc.", "category": "AI Enterprise"},
    {"symbol": "ADBE", "name": "Adobe Inc.", "category": "AI Creative"},
    {"symbol": "NOW", "name": "ServiceNow Inc.", "category": "AI Enterprise"},
    
    # Mid Cap AI Specialists
    {"symbol": "PLTR", "name": "Palantir Technologies", "category": "AI Analytics"},
    {"symbol": "SNOW", "name": "Snowflake Inc.", "category": "AI Data"},
    {"symbol": "DDOG", "name": "Datadog Inc.", "category": "AI Monitoring"},
    {"symbol": "MDB", "name": "MongoDB Inc.", "category": "AI Database"},
    {"symbol": "ANET", "name": "Arista Networks", "category": "AI Networking"},
    {"symbol": "KLAC", "name": "KLA Corporation", "category": "AI Semiconductor"},
    {"symbol": "SMCI", "name": "Super Micro Computer", "category": "AI Infrastructure"},
    
    # Small Cap and Recent IPO AI Companies
    {"symbol": "AI", "name": "C3.ai Inc.", "category": "AI Software"},
    {"symbol": "PATH", "name": "UiPath Inc.", "category": "AI Automation"},
    {"symbol": "UPST", "name": "Upstart Holdings", "category": "AI Fintech"},
    {"symbol": "SOUN", "name": "SoundHound AI", "category": "AI Voice"},
    {"symbol": "BBAI", "name": "BigBear.ai Holdings", "category": "AI Analytics"},
    {"symbol": "ARM", "name": "Arm Holdings", "category": "AI Chips"},  # Recent IPO
    {"symbol": "RGTI", "name": "Rigetti Computing", "category": "Quantum AI"},
    {"symbol": "IONQ", "name": "IonQ Inc.", "category": "Quantum AI"},
    {"symbol": "SPIR", "name": "Spire Global", "category": "AI Satellite"},
    {"symbol": "RBLX", "name": "Roblox Corporation", "category": "AI Gaming"},
    
    # Emerging AI Companies
    {"symbol": "VEEV", "name": "Veeva Systems", "category": "AI Healthcare"},
    {"symbol": "OKTA", "name": "Okta Inc.", "category": "AI Security"},
    {"symbol": "ZS", "name": "Zscaler Inc.", "category": "AI Security"},
    {"symbol": "CRWD", "name": "CrowdStrike Holdings", "category": "AI Security"},
    {"symbol": "NET", "name": "Cloudflare Inc.", "category": "AI Edge"},
    {"symbol": "TWLO", "name": "Twilio Inc.", "category": "AI Communications"},
    {"symbol": "ZM", "name": "Zoom Video Communications", "category": "AI Communications"},
    {"symbol": "DOCU", "name": "DocuSign Inc.", "category": "AI Documents"},
    {"symbol": "SHOP", "name": "Shopify Inc.", "category": "AI Commerce"},
    {"symbol": "SQ", "name": "Block Inc.", "category": "AI Fintech"},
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
    'INNOVATION_KEYWORDS',
    'COMPETITIVE_FACTORS'
]
