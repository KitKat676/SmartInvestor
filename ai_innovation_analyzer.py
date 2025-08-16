"""
AI Innovation Analyzer
An AI-powered application to analyze annual reports and CEO call transcripts
for innovation criteria and rank AI-related companies for investment decisions.
"""

import os
import csv
import json
import requests
import pandas as pd
from datetime import datetime
from dataclasses import dataclass
from typing import List, Dict, Optional, Tuple
from dotenv import load_dotenv
from langextract import extract
import logging
from data_fetcher import DocumentFetcher
from config.ai_innovation_config import (
    AI_COMPANIES, SCORING_CRITERIA, MODEL_CONFIG, 
    OUTPUT_CONFIG, INNOVATION_KEYWORDS
)

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

@dataclass
class InnovationScore:
    """Data class to hold innovation scoring results."""
    rd_investment_score: int = 0
    new_products_score: int = 0
    patents_score: int = 0
    tech_adoption_score: int = 0
    strategic_vision_score: int = 0
    partnerships_score: int = 0
    total_score: int = 0
    
    def calculate_total(self):
        """Calculate total innovation score."""
        self.total_score = (
            self.rd_investment_score + 
            self.new_products_score + 
            self.patents_score + 
            self.tech_adoption_score + 
            self.strategic_vision_score + 
            self.partnerships_score
        )

@dataclass
class CompanyAnalysis:
    """Complete analysis result for a company including quality metrics."""
    symbol: str
    company_name: str
    innovation_score: InnovationScore
    rd_percentage: float
    new_products_count: int
    patents_count: int
    innovation_summary: str
    competitive_differentiation: str
    analysis_date: str
    data_quality_score: int = 0  # 0-8 scale
    data_completeness: float = 0.0  # 0-1 scale
    enhanced_extraction: bool = False

class AIInnovationAnalyzer:
    """Main analyzer class for AI company innovation assessment."""
    
    def __init__(self):
        self.api_key = os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY not found in environment variables")
        
        # Initialize document fetcher
        self.document_fetcher = DocumentFetcher()
        
        # Load AI companies from configuration
        self.ai_companies = AI_COMPANIES
        
        # Innovation extraction schema
        self.innovation_schema = [
            {
                "company_name": "NVIDIA Corporation",
                "financial_metrics": {
                    "total_revenue": "$60.9 billion",
                    "rd_investment": "$7.3 billion",
                    "rd_percentage": "12.0%"
                },
                "innovation_indicators": {
                    "new_products": [
                        "H100 GPU architecture",
                        "Grace CPU platform", 
                        "Omniverse Enterprise",
                        "Drive Thor automotive platform",
                        "Clara medical imaging"
                    ],
                    "patent_activity": {
                        "patents_filed": "850 applications",
                        "patents_granted": "1,200 patents",
                        "total_portfolio": "15,000 active patents"
                    },
                    "technology_adoption": [
                        "artificial intelligence",
                        "machine learning",
                        "quantum computing simulation",
                        "edge computing",
                        "autonomous vehicles"
                    ],
                    "emerging_tech_mentions": [
                        "generative AI",
                        "large language models",
                        "neural networks",
                        "computer vision",
                        "robotics"
                    ]
                },
                "strategic_vision": {
                    "ceo_statements": [
                        "AI is transforming every industry",
                        "Accelerated computing is the future",
                        "Building the infrastructure for AI revolution"
                    ],
                    "innovation_focus": [
                        "AI data center acceleration",
                        "autonomous machine intelligence",
                        "digital twin simulation"
                    ]
                },
                "partnerships_acquisitions": [
                    {
                        "type": "acquisition",
                        "target": "Mellanox Technologies",
                        "value": "$7 billion",
                        "focus": "high-performance networking"
                    },
                    {
                        "type": "partnership", 
                        "partner": "Microsoft Azure",
                        "focus": "AI cloud infrastructure"
                    }
                ],
                "competitive_advantages": [
                    "market leading GPU architecture",
                    "comprehensive AI software stack",
                    "dominant position in data center AI",
                    "strong developer ecosystem"
                ],
                "innovation_summary": "Leading AI hardware and software development with breakthrough GPU architectures"
            }
        ]
        
        # CEO call transcript schema
        self.ceo_call_schema = [
            {
                "company_name": "Tesla Inc.",
                "call_date": "2024-10-23",
                "innovation_mentions": {
                    "ai_technologies": [
                        "Full Self-Driving",
                        "neural networks",
                        "computer vision",
                        "machine learning"
                    ],
                    "new_initiatives": [
                        "Robotaxi network",
                        "Optimus humanoid robot",
                        "4680 battery cells",
                        "Dojo supercomputer"
                    ],
                    "rd_discussions": [
                        "increased AI research investment",
                        "expanding engineering teams",
                        "new manufacturing technologies"
                    ]
                },
                "ceo_vision_statements": [
                    "AI will revolutionize transportation",
                    "We're building the future of sustainable energy",
                    "Robotics will transform manufacturing"
                ],
                "competitive_differentiation": [
                    "vertical integration strategy",
                    "real-world AI training data",
                    "manufacturing innovation"
                ]
            }
        ]
    
    def get_company_documents(self, symbol: str, company_name: str) -> Tuple[str, str]:
        """
        Retrieve annual report and CEO call transcript for a company.
        Uses the DocumentFetcher to get real documents from various sources.
        """
        logger.info(f"Fetching documents for {company_name} ({symbol})")
        
        # Use the document fetcher to get real documents
        annual_report, ceo_transcript = self.document_fetcher.get_company_documents(symbol, company_name)
        
        return annual_report, ceo_transcript
    
    def _get_simulated_rd_investment(self, symbol: str) -> str:
        """Get simulated R&D investment based on company."""
        rd_investments = {
            "NVDA": "7.3 billion", "GOOGL": "45.6 billion", "MSFT": "24.5 billion",
            "AAPL": "29.9 billion", "META": "35.3 billion", "TSLA": "3.1 billion",
            "AMD": "5.9 billion", "INTC": "15.2 billion", "ORCL": "6.8 billion"
        }
        return rd_investments.get(symbol, "2.5 billion")
    
    def _get_simulated_rd_percentage(self, symbol: str) -> str:
        """Get simulated R&D percentage based on company."""
        rd_percentages = {
            "NVDA": "12.0", "GOOGL": "15.1", "MSFT": "11.6", "AAPL": "7.8",
            "META": "18.7", "TSLA": "3.2", "AMD": "24.5", "INTC": "19.2"
        }
        return rd_percentages.get(symbol, "8.5")
    
    def _get_simulated_patents(self, symbol: str) -> int:
        """Get simulated patent count based on company."""
        patent_counts = {
            "NVDA": 850, "GOOGL": 2100, "MSFT": 1800, "AAPL": 2800,
            "META": 1200, "TSLA": 450, "AMD": 950, "INTC": 2200
        }
        return patent_counts.get(symbol, 300)
    
    def _get_simulated_products(self, symbol: str) -> str:
        """Get simulated new products based on company."""
        products = {
            "NVDA": "H100 GPU, Grace CPU, Omniverse platform",
            "GOOGL": "Bard AI, Gemini models, Cloud AI services",
            "MSFT": "Copilot suite, Azure AI, ChatGPT integration",
            "AAPL": "Vision Pro, M3 chips, AI-powered features",
            "META": "Llama 2 models, Ray-Ban smart glasses, VR platforms"
        }
        return products.get(symbol, "AI-powered solutions, cloud services, mobile applications")
    
    def _get_company_focus(self, symbol: str) -> str:
        """Get company focus area based on symbol."""
        focus_areas = {
            "NVDA": "AI computing and graphics processing",
            "GOOGL": "search, cloud computing, and AI services",
            "MSFT": "productivity software and cloud platforms",
            "AAPL": "consumer electronics and mobile devices",
            "META": "social media and virtual reality"
        }
        return focus_areas.get(symbol, "technology solutions")
    
    def extract_innovation_data(self, annual_report: str, ceo_transcript: str, 
                              company_name: str) -> Dict:
        """Extract innovation data from documents using enhanced text analysis."""
        logger.info(f"Extracting innovation data for {company_name}")
        
        try:
            import re
            
            # Combine and clean text
            combined_text = f"{annual_report} {ceo_transcript}".lower()
            
            # Enhanced R&D extraction with multiple patterns
            rd_percentage = 0.0
            rd_patterns = [
                r'r&d.*?(\d+(?:\.\d+)?)\s*%',
                r'research and development.*?(\d+(?:\.\d+)?)\s*%',
                r'(\d+(?:\.\d+)?)\s*%.*?r&d',
                r'(\d+(?:\.\d+)?)\s*%.*?research and development',
                r'r&d.*?\$(\d+(?:\.\d+)?)\s*billion.*?revenue.*?\$(\d+(?:\.\d+)?)\s*billion',
                r'research.*?(\d+(?:\.\d+)?)\s*billion.*?revenue'
            ]
            
            for pattern in rd_patterns:
                matches = re.findall(pattern, combined_text)
                if matches:
                    try:
                        if len(matches[0]) == 2:  # R&D amount and revenue amount
                            rd_amount = float(matches[0][0])
                            revenue = float(matches[0][1])
                            if revenue > 0:
                                rd_percentage = (rd_amount / revenue) * 100
                        else:
                            rd_percentage = float(matches[0])
                        break
                    except (ValueError, IndexError):
                        continue
            
            # Enhanced new product detection
            new_products = 0
            product_patterns = [
                r'launch(?:ed|ing)?\s+(?:new\s+)?products?',
                r'new\s+(?:product|service|offering|solution)s?',
                r'introduc(?:ed|ing)\s+(?:new\s+)?(?:product|service)',
                r'(?:product|service)\s+launch',
                r'beta\s+(?:version|release|test)',
                r'pilot\s+program',
                r'next[\s-]generation\s+(?:product|service|platform)'
            ]
            
            for pattern in product_patterns:
                matches = re.findall(pattern, combined_text)
                new_products += len(matches)
            
            # Weight by research terms
            for keyword in INNOVATION_KEYWORDS["research_terms"]:
                if keyword.lower() in combined_text:
                    new_products += 1
            
            # Enhanced patent detection
            patents = 0
            patent_patterns = [
                r'(\d+)\s+patents?\s+(?:filed|granted|pending)',
                r'patents?\s+(?:filed|granted|pending).*?(\d+)',
                r'intellectual\s+property.*?(\d+)',
                r'patent\s+portfolio.*?(\d+)',
                r'(\d+)\s+patent\s+applications?'
            ]
            
            for pattern in patent_patterns:
                matches = re.findall(pattern, combined_text)
                for match in matches:
                    try:
                        patents += int(match)
                    except ValueError:
                        continue
            
            # Fallback patent counting
            if patents == 0:
                patents += combined_text.count("patent")
                patents += combined_text.count("intellectual property")
                patents += combined_text.count("ip portfolio")
            
            # Enhanced technology adoption with weighted scoring
            tech_adoption = 0
            tech_score_weights = {
                "ai_technologies": 2,  # AI technologies get higher weight
                "emerging_technologies": 1
            }
            
            for category, keywords in INNOVATION_KEYWORDS.items():
                if category in tech_score_weights:
                    weight = tech_score_weights[category]
                    for keyword in keywords:
                        count = combined_text.count(keyword.lower())
                        tech_adoption += count * weight
            
            # Enhanced CEO innovation statements detection
            ceo_statements = 0
            vision_patterns = [
                r'(?:ceo|chief executive).*?(?:innovation|future|transform|revolutionary)',
                r'(?:innovation|future|transform).*?(?:strategy|vision|direction)',
                r'(?:disrupt|pioneer|lead|breakthrough).*?(?:industry|market|technology)'
            ]
            
            for pattern in vision_patterns:
                matches = re.findall(pattern, combined_text)
                ceo_statements += len(matches)
            
            # Add keyword-based detection
            for keyword in INNOVATION_KEYWORDS["innovation_indicators"]:
                ceo_statements += combined_text.count(keyword.lower())
            
            # Enhanced partnership detection
            partnerships = 0
            partnership_patterns = [
                r'(?:partnership|alliance|collaboration)\s+with\s+(\w+)',
                r'acquire(?:d|s|ing)\s+(\w+)',
                r'joint\s+venture\s+with\s+(\w+)',
                r'strategic\s+(?:partnership|alliance|investment)',
                r'merger\s+(?:with|and)\s+(\w+)'
            ]
            
            for pattern in partnership_patterns:
                matches = re.findall(pattern, combined_text)
                partnerships += len(matches)
            
            # Fallback partnership counting
            partnership_keywords = ["partnership", "acquisition", "collaboration", "joint venture", "strategic alliance"]
            for keyword in partnership_keywords:
                partnerships += combined_text.count(keyword)
            
            combined_data = {
                "rd_percentage": rd_percentage,
                "new_products": min(new_products, 15),  # Increased cap
                "patents": min(patents, 30),  # Increased cap
                "tech_adoption": min(tech_adoption // 2, 5),  # Normalize weighted scores
                "ceo_statements": min(ceo_statements // 3, 5),  # Normalize for frequency
                "partnerships": min(partnerships // 2, 5),  # Normalize for frequency
                "extraction_success": True,
                "enhanced_extraction": True  # Flag for enhanced processing
            }
            
            return combined_data
            
        except Exception as e:
            logger.error(f"Error extracting data for {company_name}: {str(e)}")
            return {"extraction_success": False, "error": str(e)}
            
    def assess_data_quality(self, annual_report: str, ceo_transcript: str, 
                           company_name: str) -> Dict:
        """Assess the quality and completeness of extracted data."""
        
        quality_score = 0
        quality_details = {}
        
        # Document length assessment
        annual_length = len(annual_report)
        transcript_length = len(ceo_transcript)
        
        if annual_length > 5000:
            quality_score += 2
            quality_details["annual_report"] = "Good length"
        elif annual_length > 1000:
            quality_score += 1
            quality_details["annual_report"] = "Moderate length"
        else:
            quality_details["annual_report"] = "Short content"
        
        if transcript_length > 1000:
            quality_score += 2
            quality_details["transcript"] = "Good length"
        elif transcript_length > 500:
            quality_score += 1
            quality_details["transcript"] = "Moderate length"
        else:
            quality_details["transcript"] = "Short content"
        
        # Content relevance assessment
        combined_text = f"{annual_report} {ceo_transcript}".lower()
        
        # Check for financial terms
        financial_terms = ["revenue", "income", "profit", "earnings", "billion", "million"]
        financial_count = sum(1 for term in financial_terms if term in combined_text)
        
        if financial_count >= 4:
            quality_score += 2
            quality_details["financial_content"] = "Rich financial data"
        elif financial_count >= 2:
            quality_score += 1
            quality_details["financial_content"] = "Some financial data"
        else:
            quality_details["financial_content"] = "Limited financial data"
        
        # Check for innovation content
        innovation_terms = ["innovation", "technology", "research", "development", "AI", "artificial intelligence"]
        innovation_count = sum(1 for term in innovation_terms if term in combined_text)
        
        if innovation_count >= 5:
            quality_score += 2
            quality_details["innovation_content"] = "Rich innovation data"
        elif innovation_count >= 2:
            quality_score += 1
            quality_details["innovation_content"] = "Some innovation data"
        else:
            quality_details["innovation_content"] = "Limited innovation data"
        
        return {
            "quality_score": quality_score,  # Max 8 points
            "quality_details": quality_details,
            "data_completeness": quality_score / 8.0  # Normalized to 0-1
        }
    
    def calculate_innovation_score(self, extracted_data: Dict, 
                                 company_name: str) -> InnovationScore:
        """Calculate innovation score based on extracted data and configuration."""
        
        score = InnovationScore()
        
        if not extracted_data.get("extraction_success"):
            return score
        
        # R&D Investment Score using configuration
        rd_percentage = extracted_data.get("rd_percentage", 0.0)
        
        rd_criteria = SCORING_CRITERIA["rd_investment"]
        if rd_percentage >= rd_criteria["high"]["threshold"]:
            score.rd_investment_score = rd_criteria["high"]["points"]
        elif rd_percentage >= rd_criteria["medium"]["threshold"]:
            score.rd_investment_score = rd_criteria["medium"]["points"]
        elif rd_percentage > rd_criteria["low"]["threshold"]:
            score.rd_investment_score = rd_criteria["low"]["points"]
        
        # New Products Score
        new_products = extracted_data.get("new_products", 0)
        products_criteria = SCORING_CRITERIA["new_products"]
        if new_products >= products_criteria["high"]["threshold"]:
            score.new_products_score = products_criteria["high"]["points"]
        elif new_products >= products_criteria["medium"]["threshold"]:
            score.new_products_score = products_criteria["medium"]["points"]
        
        # Patents Score
        patents = extracted_data.get("patents", 0)
        patents_criteria = SCORING_CRITERIA["patents"]
        if patents >= patents_criteria["high"]["threshold"]:
            score.patents_score = patents_criteria["high"]["points"]
        elif patents >= patents_criteria["medium"]["threshold"]:
            score.patents_score = patents_criteria["medium"]["points"]
        
        # Technology Adoption Score
        tech_adoption = extracted_data.get("tech_adoption", 0)
        score.tech_adoption_score = min(tech_adoption, SCORING_CRITERIA["tech_adoption"]["max_points"])
        
        # Strategic Vision Score
        ceo_statements = extracted_data.get("ceo_statements", 0)
        score.strategic_vision_score = min(ceo_statements, SCORING_CRITERIA["strategic_vision"]["max_points"])
        
        # Partnerships Score
        partnerships = extracted_data.get("partnerships", 0)
        score.partnerships_score = min(partnerships, SCORING_CRITERIA["partnerships"]["max_points"])
        
        # Calculate total score
        score.calculate_total()
        
        return score
    
    def generate_innovation_summary(self, extracted_data: Dict, 
                                  company_name: str) -> str:
        """Generate a brief summary of innovative steps taken by the company."""
        
        if not extracted_data.get("extraction_success"):
            return "Unable to analyze innovation data due to extraction issues."
        
        summary_parts = []
        
        # R&D Investment
        rd_percentage = extracted_data.get("rd_percentage", 0.0)
        if rd_percentage > 0:
            summary_parts.append(f"Invests {rd_percentage:.1f}% of revenue in R&D")
        
        # New Products
        new_products = extracted_data.get("new_products", 0)
        if new_products > 0:
            summary_parts.append(f"Mentions {new_products} new product initiatives")
        
        # Patents
        patents = extracted_data.get("patents", 0)
        if patents > 0:
            summary_parts.append(f"Active in patent filings ({patents} mentions)")
        
        # Technology adoption
        tech_adoption = extracted_data.get("tech_adoption", 0)
        if tech_adoption > 0:
            summary_parts.append(f"Embracing emerging technologies ({tech_adoption} initiatives)")
        
        if not summary_parts:
            return f"Limited innovation data available for analysis."
        
        return f"{company_name}: " + "; ".join(summary_parts[:3]) + "."
        
        summary_parts = []
        
        if new_products:
            products_str = ", ".join(new_products)
            summary_parts.append(f"Launched innovative products: {products_str}")
        
        if tech_adoption:
            tech_str = ", ".join(tech_adoption)
            summary_parts.append(f"Adopting emerging technologies: {tech_str}")
        
        # R&D investment
        financial_metrics = annual_data.get("financial_metrics", {})
        rd_percentage = financial_metrics.get("rd_percentage", "N/A")
        if rd_percentage != "N/A":
            summary_parts.append(f"Significant R&D investment at {rd_percentage} of revenue")
        
        if not summary_parts:
            summary_parts.append("Focus on AI and technology innovation")
        
        return "; ".join(summary_parts)
    
    def generate_competitive_differentiation(self, extracted_data: Dict, 
                                           company_name: str) -> str:
        """Generate competitive differentiation analysis."""
        
        if not extracted_data.get("extraction_success"):
            return "Competitive analysis unavailable due to data extraction issues."
        
        annual_data = extracted_data.get("annual_report_data", {})
        competitive_advantages = annual_data.get("competitive_advantages", [])
        
        if competitive_advantages:
            return "; ".join(competitive_advantages[:3])  # Top 3 advantages
        else:
            # Fallback based on company focus
            symbol = self._get_symbol_from_name(company_name)
            focus = self._get_company_focus(symbol)
            return f"Competitive position in {focus} with focus on AI innovation"
    
    def _get_symbol_from_name(self, company_name: str) -> str:
        """Get stock symbol from company name."""
        for company in self.ai_companies:
            if company["name"].lower() in company_name.lower():
                return company["symbol"]
        return "UNKNOWN"
    
    def analyze_company(self, symbol: str, company_name: str) -> CompanyAnalysis:
        """Perform complete innovation analysis for a single company."""
        
        logger.info(f"Analyzing {company_name} ({symbol})")
        
        # Get documents
        annual_report, ceo_transcript = self.get_company_documents(symbol, company_name)
        
        # Extract innovation data with enhanced methods
        extracted_data = self.extract_innovation_data(
            annual_report, ceo_transcript, company_name
        )
        
        # Assess data quality
        quality_assessment = self.assess_data_quality(annual_report, ceo_transcript, company_name)
        extracted_data["data_quality"] = quality_assessment
        
        # Calculate innovation score
        innovation_score = self.calculate_innovation_score(extracted_data, company_name)
        
        # Generate summaries
        innovation_summary = self.generate_innovation_summary(extracted_data, company_name)
        competitive_diff = self.generate_competitive_differentiation(extracted_data, company_name)
        
        # Extract specific metrics for reporting (enhanced)
        rd_percentage = extracted_data.get("rd_percentage", 0.0)
        new_products_count = extracted_data.get("new_products", 0)
        patents_count = extracted_data.get("patents", 0)
        
        quality_metrics = extracted_data.get("data_quality", {})
        
        # Create enhanced analysis object
        analysis = CompanyAnalysis(
            symbol=symbol,
            company_name=company_name,
            innovation_score=innovation_score,
            rd_percentage=rd_percentage,
            new_products_count=new_products_count,
            patents_count=patents_count,
            innovation_summary=innovation_summary,
            competitive_differentiation=competitive_diff,
            analysis_date=datetime.now().strftime("%Y-%m-%d"),
            data_quality_score=quality_metrics.get("quality_score", 0),
            data_completeness=quality_metrics.get("data_completeness", 0.0),
            enhanced_extraction=extracted_data.get("enhanced_extraction", False)
        )
        
        return analysis
    
    def analyze_all_companies(self, company_types=None) -> List[CompanyAnalysis]:
        """
        Analyze AI companies and return sorted results.
        
        Args:
            company_types (list): Types of companies to analyze 
                                 (e.g., ["Small Cap", "Emerging"]).
                                 If None, uses default types from config.
        
        Returns:
            List[CompanyAnalysis]: Sorted analysis results
        """
        # Import here to avoid circular imports
        from config.ai_innovation_config import get_companies_by_type
        
        # Determine which companies to analyze
        if company_types is not None:
            companies_to_analyze = get_companies_by_type(company_types)
            logger.info(f"Filtering companies by types: {', '.join(company_types)}")
        else:
            companies_to_analyze = get_companies_by_type()  # Uses default types
            logger.info("Using default company types for analysis")
        
        logger.info(f"Starting analysis of {len(companies_to_analyze)} AI companies")
        
        # Print company types being analyzed
        if company_types:
            print(f"🎯 Analyzing company types: {', '.join(company_types)}")
        
        analyses = []
        
        for i, company in enumerate(companies_to_analyze, 1):
            try:
                print(f"\n[{i}/{len(companies_to_analyze)}] Analyzing {company['name']} ({company['symbol']}) - {company.get('type', 'Unknown Type')}...")
                
                analysis = self.analyze_company(company["symbol"], company["name"])
                analyses.append(analysis)
                
                score = analysis.innovation_score.total_score
                print(f"✅ Analysis complete - Score: {score}/14 ({score/14*100:.1f}%)")
                logger.info(f"Completed analysis for {company['name']} - Score: {score}")
            
            except Exception as e:
                print(f"❌ Error analyzing {company['name']}: {str(e)}")
                logger.error(f"Failed to analyze {company['name']}: {str(e)}")
                continue
        
        # Sort by innovation score (highest first)
        analyses.sort(key=lambda x: x.innovation_score.total_score, reverse=True)
        
        print(f"\n🎉 Analysis completed for {len(analyses)} companies!")
        logger.info(f"Analysis completed for {len(analyses)} companies")
        return analyses
    
    def export_to_csv(self, analyses: List[CompanyAnalysis], 
                     filename: str = "ai_innovation_rankings.csv") -> str:
        """Export analysis results to CSV file."""
        
        output_path = os.path.join("output", filename)
        
        # Ensure output directory exists
        os.makedirs("output", exist_ok=True)
        
        with open(output_path, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = [
                'Rank', 'Symbol', 'Company_Name', 'Total_Innovation_Score',
                'RD_Investment_Score', 'New_Products_Score', 'Patents_Score',
                'Tech_Adoption_Score', 'Strategic_Vision_Score', 'Partnerships_Score',
                'RD_Percentage', 'New_Products_Count', 'Patents_Count',
                'Innovation_Summary', 'Competitive_Differentiation', 'Analysis_Date'
            ]
            
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            for rank, analysis in enumerate(analyses, 1):
                writer.writerow({
                    'Rank': rank,
                    'Symbol': analysis.symbol,
                    'Company_Name': analysis.company_name,
                    'Total_Innovation_Score': analysis.innovation_score.total_score,
                    'RD_Investment_Score': analysis.innovation_score.rd_investment_score,
                    'New_Products_Score': analysis.innovation_score.new_products_score,
                    'Patents_Score': analysis.innovation_score.patents_score,
                    'Tech_Adoption_Score': analysis.innovation_score.tech_adoption_score,
                    'Strategic_Vision_Score': analysis.innovation_score.strategic_vision_score,
                    'Partnerships_Score': analysis.innovation_score.partnerships_score,
                    'RD_Percentage': f"{analysis.rd_percentage}%",
                    'New_Products_Count': analysis.new_products_count,
                    'Patents_Count': analysis.patents_count,
                    'Innovation_Summary': analysis.innovation_summary,
                    'Competitive_Differentiation': analysis.competitive_differentiation,
                    'Analysis_Date': analysis.analysis_date
                })
        
        logger.info(f"Results exported to {output_path}")
        return output_path
    
    def export_to_json(self, analyses: List[CompanyAnalysis], 
                      filename: str = "ai_innovation_data.json") -> str:
        """Export analysis results to JSON file with detailed data."""
        
        output_path = os.path.join("output", filename)
        
        # Ensure output directory exists
        os.makedirs("output", exist_ok=True)
        
        # Prepare data for JSON export
        export_data = {
            "analysis_metadata": {
                "analysis_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "total_companies": len(analyses),
                "max_possible_score": 14,
                "average_score": sum(a.innovation_score.total_score for a in analyses) / len(analyses) if analyses else 0
            },
            "companies": []
        }
        
        for rank, analysis in enumerate(analyses, 1):
            company_data = {
                "rank": rank,
                "symbol": analysis.symbol,
                "company_name": analysis.company_name,
                "analysis_date": analysis.analysis_date,
                "innovation_score": {
                    "total_score": analysis.innovation_score.total_score,
                    "max_possible": 14,
                    "percentage": (analysis.innovation_score.total_score / 14) * 100,
                    "breakdown": {
                        "rd_investment": analysis.innovation_score.rd_investment_score,
                        "new_products": analysis.innovation_score.new_products_score,
                        "patents": analysis.innovation_score.patents_score,
                        "tech_adoption": analysis.innovation_score.tech_adoption_score,
                        "strategic_vision": analysis.innovation_score.strategic_vision_score,
                        "partnerships": analysis.innovation_score.partnerships_score
                    }
                },
                "metrics": {
                    "rd_percentage": analysis.rd_percentage,
                    "new_products_count": analysis.new_products_count,
                    "patents_count": analysis.patents_count,
                    "data_quality_score": analysis.data_quality_score,
                    "data_completeness": analysis.data_completeness
                },
                "analysis": {
                    "innovation_summary": analysis.innovation_summary,
                    "competitive_differentiation": analysis.competitive_differentiation,
                    "enhanced_extraction": analysis.enhanced_extraction
                }
            }
            export_data["companies"].append(company_data)
        
        with open(output_path, 'w', encoding='utf-8') as jsonfile:
            json.dump(export_data, jsonfile, indent=2, ensure_ascii=False)
        
        logger.info(f"JSON results exported to {output_path}")
        return output_path

def main():
    """Main function to run the AI Innovation Analyzer."""
    
    print("🤖 AI Innovation Analyzer")
    print("=" * 60)
    print("Analyzing AI companies for innovation criteria...")
    
    try:
        # Initialize analyzer
        analyzer = AIInnovationAnalyzer()
        
        # Analyze all companies
        analyses = analyzer.analyze_all_companies()
        
        if not analyses:
            print("❌ No companies were successfully analyzed")
            return
        
        # Export results
        csv_path = analyzer.export_to_csv(analyses)
        
        # Display top 10 results
        print(f"\n🏆 Top 10 Most Innovative AI Companies:")
        print("=" * 60)
        
        for i, analysis in enumerate(analyses[:10], 1):
            print(f"{i:2d}. {analysis.company_name} ({analysis.symbol})")
            print(f"    Innovation Score: {analysis.innovation_score.total_score}")
            print(f"    R&D Investment: {analysis.rd_percentage}%")
            print(f"    Key Innovation: {analysis.innovation_summary[:100]}...")
            print()
        
        print(f"📊 Complete results exported to: {csv_path}")
        print(f"📈 Total companies analyzed: {len(analyses)}")
        
        # Display scoring breakdown for top company
        if analyses:
            top_company = analyses[0]
            print(f"\n🥇 Top Performer: {top_company.company_name}")
            print("Score Breakdown:")
            print(f"  R&D Investment: {top_company.innovation_score.rd_investment_score}/3")
            print(f"  New Products: {top_company.innovation_score.new_products_score}/2")
            print(f"  Patents: {top_company.innovation_score.patents_score}/2")
            print(f"  Tech Adoption: {top_company.innovation_score.tech_adoption_score}/3")
            print(f"  Strategic Vision: {top_company.innovation_score.strategic_vision_score}/2")
            print(f"  Partnerships: {top_company.innovation_score.partnerships_score}/2")
            print(f"  TOTAL: {top_company.innovation_score.total_score}/14")
        
    except Exception as e:
        logger.error(f"Application error: {str(e)}")
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    main()
