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
    """Data class to hold complete company analysis."""
    symbol: str
    name: str
    market_cap: str
    innovation_score: InnovationScore
    rd_percentage: float
    new_products_count: int
    patents_count: int
    tech_mentions: List[str]
    innovation_summary: str
    competitive_differentiation: str
    analysis_date: str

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
        """Extract innovation data from documents using simple text analysis."""
        logger.info(f"Extracting innovation data for {company_name}")
        
        try:
            # Simple keyword-based extraction for now
            combined_text = f"{annual_report} {ceo_transcript}".lower()
            
            # Extract R&D information
            rd_percentage = 0.0
            if "r&d" in combined_text or "research and development" in combined_text:
                # Look for percentage patterns
                import re
                rd_matches = re.findall(r'r&d.*?(\d+(?:\.\d+)?)\s*%', combined_text)
                if rd_matches:
                    rd_percentage = float(rd_matches[0])
            
            # Count new product mentions using research terms
            new_products = 0
            for keyword in INNOVATION_KEYWORDS["research_terms"]:
                new_products += combined_text.count(keyword.lower())
            
            # Count patent mentions
            patents = 0
            patents += combined_text.count("patent")
            patents += combined_text.count("intellectual property")
            patents += combined_text.count("ip portfolio")
            
            # Count technology adoption mentions
            tech_adoption = 0
            for keyword in INNOVATION_KEYWORDS["ai_technologies"]:
                tech_adoption += combined_text.count(keyword.lower())
            for keyword in INNOVATION_KEYWORDS["emerging_technologies"]:
                tech_adoption += combined_text.count(keyword.lower())
            
            # Count CEO innovation statements
            ceo_statements = 0
            for keyword in INNOVATION_KEYWORDS["innovation_indicators"]:
                ceo_statements += combined_text.count(keyword.lower())
            
            # Count partnerships
            partnerships = 0
            partnerships += combined_text.count("partnership")
            partnerships += combined_text.count("acquisition")
            partnerships += combined_text.count("collaboration")
            partnerships += combined_text.count("joint venture")
            
            combined_data = {
                "rd_percentage": rd_percentage,
                "new_products": min(new_products, 10),  # Cap at reasonable number
                "patents": min(patents, 20),
                "tech_adoption": min(tech_adoption, 5),
                "ceo_statements": min(ceo_statements, 5),
                "partnerships": min(partnerships, 5),
                "extraction_success": True
            }
            
            return combined_data
            
        except Exception as e:
            logger.error(f"Error extracting data for {company_name}: {str(e)}")
            return {"extraction_success": False, "error": str(e)}
    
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
        
        # Extract innovation data
        extracted_data = self.extract_innovation_data(
            annual_report, ceo_transcript, company_name
        )
        
        # Calculate innovation score
        innovation_score = self.calculate_innovation_score(extracted_data, company_name)
        
        # Generate summaries
        innovation_summary = self.generate_innovation_summary(extracted_data, company_name)
        competitive_diff = self.generate_competitive_differentiation(extracted_data, company_name)
        
        # Extract specific metrics for reporting
        rd_percentage = 0.0
        new_products_count = 0
        patents_count = 0
        tech_mentions = []
        
        if extracted_data.get("extraction_success"):
            annual_data = extracted_data.get("annual_report_data", {})
            
            # R&D percentage
            financial_metrics = annual_data.get("financial_metrics", {})
            rd_percentage_str = financial_metrics.get("rd_percentage", "0%")
            rd_percentage = float(rd_percentage_str.replace("%", ""))
            
            # New products count
            innovation_indicators = annual_data.get("innovation_indicators", {})
            new_products = innovation_indicators.get("new_products", [])
            new_products_count = len(new_products)
            
            # Patents count
            patent_activity = innovation_indicators.get("patent_activity", {})
            patents_filed_str = patent_activity.get("patents_filed", "0")
            patents_count = int(''.join(filter(str.isdigit, patents_filed_str)) or 0)
            
            # Technology mentions
            tech_adoption = innovation_indicators.get("technology_adoption", [])
            emerging_tech = innovation_indicators.get("emerging_tech_mentions", [])
            tech_mentions = tech_adoption + emerging_tech
        
        # Create analysis object
        analysis = CompanyAnalysis(
            symbol=symbol,
            name=company_name,
            market_cap="N/A",  # Would fetch from API in production
            innovation_score=innovation_score,
            rd_percentage=rd_percentage,
            new_products_count=new_products_count,
            patents_count=patents_count,
            tech_mentions=tech_mentions,
            innovation_summary=innovation_summary,
            competitive_differentiation=competitive_diff,
            analysis_date=datetime.now().strftime("%Y-%m-%d")
        )
        
        return analysis
    
    def analyze_all_companies(self) -> List[CompanyAnalysis]:
        """Analyze all AI companies and return sorted results."""
        
        logger.info(f"Starting analysis of {len(self.ai_companies)} AI companies")
        
        analyses = []
        
        for company in self.ai_companies:
            try:
                analysis = self.analyze_company(company["symbol"], company["name"])
                analyses.append(analysis)
                logger.info(f"Completed analysis for {company['name']} - Score: {analysis.innovation_score.total_score}")
            
            except Exception as e:
                logger.error(f"Failed to analyze {company['name']}: {str(e)}")
                continue
        
        # Sort by innovation score (highest first)
        analyses.sort(key=lambda x: x.innovation_score.total_score, reverse=True)
        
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
                    'Company_Name': analysis.name,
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
            print(f"{i:2d}. {analysis.name} ({analysis.symbol})")
            print(f"    Innovation Score: {analysis.innovation_score.total_score}")
            print(f"    R&D Investment: {analysis.rd_percentage}%")
            print(f"    Key Innovation: {analysis.innovation_summary[:100]}...")
            print()
        
        print(f"📊 Complete results exported to: {csv_path}")
        print(f"📈 Total companies analyzed: {len(analyses)}")
        
        # Display scoring breakdown for top company
        if analyses:
            top_company = analyses[0]
            print(f"\n🥇 Top Performer: {top_company.name}")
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
