"""
Long Document Processing with LangExtract
Demonstrates LangExtract's capability to handle large documents efficiently.
Shows chunking, parallel processing, and multiple extraction passes.
"""

import os
import json
from dotenv import load_dotenv
from langextract import extract

# Load environment variables
load_dotenv()

def long_document_example():
    """Process a long document with multiple extraction passes."""
    
    # Simulate a long financial document (annual report excerpt)
    long_document = """
    ANNUAL REPORT 2024 - TECH INNOVATIONS CORP
    
    EXECUTIVE SUMMARY
    
    Tech Innovations Corp had an exceptional year in 2024, marked by significant growth
    across all business segments and strategic acquisitions that position us well for
    future expansion. Our total revenue reached $15.7 billion, representing a 28% 
    increase from the previous year.
    
    FINANCIAL HIGHLIGHTS
    
    Revenue Performance:
    Our Software Solutions division generated $8.2 billion in revenue, up 35% year-over-year,
    driven by strong demand for our AI-powered analytics platform. Cloud Services contributed
    $4.8 billion, growing 42% as enterprises accelerated their digital transformation
    initiatives. Hardware sales reached $2.7 billion, a modest 8% increase due to supply
    chain challenges in the first half of the year.
    
    Profitability Metrics:
    Gross margin improved to 64.2%, compared to 61.8% in 2023, reflecting operational
    efficiencies and a favorable product mix shift toward higher-margin software solutions.
    Operating margin reached 18.5%, up from 16.2% in the prior year. Net income was
    $2.9 billion, or $4.85 per share, compared to $2.1 billion, or $3.52 per share in 2023.
    
    Cash Flow and Balance Sheet:
    Operating cash flow was strong at $3.8 billion, providing ample liquidity for growth
    investments. Free cash flow reached $3.2 billion after capital expenditures of
    $600 million. We ended the year with $8.1 billion in cash and short-term investments,
    providing financial flexibility for strategic initiatives.
    
    BUSINESS SEGMENT ANALYSIS
    
    Software Solutions Division:
    This division continued to be our growth engine, benefiting from the AI boom and
    increasing demand for data analytics solutions. Key products include:
    - DataMind AI: Generated $3.2 billion in revenue, up 65%
    - Enterprise Analytics Suite: Contributed $2.8 billion, up 28%
    - Industry-Specific Solutions: Added $2.2 billion, up 18%
    
    Our customer base in this division grew to 45,000 enterprise clients, with an
    average contract value of $182,000. Customer retention rate remained high at 94%.
    
    Cloud Services Division:
    Our cloud infrastructure business experienced remarkable growth as companies
    continued migrating to cloud-based solutions. Major achievements include:
    - Infrastructure-as-a-Service (IaaS): $2.1 billion revenue, up 38%
    - Platform-as-a-Service (PaaS): $1.6 billion revenue, up 47%
    - Software-as-a-Service (SaaS): $1.1 billion revenue, up 41%
    
    We expanded our global data center footprint to 75 regions worldwide and achieved
    99.99% uptime across all services. Our edge computing network now spans 200 locations.
    
    Hardware Division:
    Despite supply chain headwinds, our hardware business delivered solid results:
    - Enterprise Servers: $1.2 billion revenue, up 12%
    - Networking Equipment: $900 million revenue, up 6%
    - IoT Devices: $600 million revenue, up 3%
    
    We successfully launched our next-generation quantum-ready servers and secured
    several large government contracts worth $400 million combined.
    
    RESEARCH AND DEVELOPMENT
    
    We invested $1.8 billion in R&D during 2024, representing 11.5% of total revenue.
    Key innovation areas included:
    - Artificial Intelligence and Machine Learning
    - Quantum Computing Technologies
    - Edge Computing Solutions
    - Cybersecurity and Privacy Technologies
    - Sustainable Computing Initiatives
    
    Our R&D team grew to 8,500 engineers and researchers globally. We filed 275 new
    patents during the year and were granted 198 patents, bringing our total patent
    portfolio to 2,847 active patents.
    
    STRATEGIC ACQUISITIONS
    
    During 2024, we completed three strategic acquisitions:
    
    1. CyberShield Inc. - Acquired for $1.2 billion in cash
       - Leading cybersecurity company specializing in AI-driven threat detection
       - Annual revenue of $340 million with 28% growth rate
       - Enhances our security offerings across all divisions
    
    2. EdgeTech Solutions - Purchased for $800 million ($600M cash, $200M stock)
       - Pioneer in edge computing and IoT platforms
       - Revenue of $180 million with strong presence in manufacturing sector
       - Accelerates our edge computing strategy
    
    3. DataFlow Analytics - Acquired for $450 million in stock
       - Specialized real-time data processing company
       - Revenue of $95 million with 45% annual growth
       - Complements our DataMind AI platform
    
    MARKET POSITION AND COMPETITION
    
    We maintained our position as the #2 player in the enterprise AI market, gaining
    3 percentage points of market share to reach 18%. Our cloud services business
    ranks #4 globally with 8% market share, up from 6% in 2023.
    
    Key competitive advantages include:
    - Integrated platform approach combining AI, cloud, and hardware
    - Strong customer relationships with Fortune 500 companies
    - Comprehensive global support infrastructure
    - Continuous innovation in emerging technologies
    
    SUSTAINABILITY AND ESG INITIATIVES
    
    Environmental Impact:
    We achieved carbon neutrality across all operations in 2024, two years ahead of
    our original target. Key accomplishments:
    - 100% renewable energy for all data centers
    - 35% reduction in water usage through advanced cooling technologies
    - Zero waste to landfill across all manufacturing facilities
    
    We committed to achieving net-zero emissions across our entire value chain by 2030
    and invested $200 million in sustainability initiatives during the year.
    
    Social Responsibility:
    Our workforce grew to 78,000 employees globally, with women representing 38% of
    our total workforce and 35% of leadership positions. We invested $150 million in
    employee training and development programs.
    
    RISK FACTORS AND CHALLENGES
    
    Key risks facing our business include:
    - Intensifying competition in AI and cloud markets
    - Potential economic recession impacting enterprise spending
    - Cybersecurity threats and data privacy regulations
    - Supply chain disruptions and component shortages
    - Talent acquisition and retention in competitive tech market
    - Geopolitical tensions affecting international operations
    - Rapid technological changes requiring continuous innovation
    
    OUTLOOK FOR 2025
    
    Looking ahead to 2025, we expect continued strong growth driven by:
    - Expanding AI adoption across industries
    - Growing demand for edge computing solutions
    - Increasing focus on cybersecurity investments
    - Digital transformation initiatives in emerging markets
    
    Financial Guidance for 2025:
    - Total revenue: $19.5 - $20.2 billion (24-29% growth)
    - Operating margin: 19-21%
    - R&D investment: $2.3 billion (12% of revenue)
    - Capital expenditures: $800 million
    - Free cash flow: $4.0 - $4.5 billion
    
    We remain confident in our ability to execute our strategy and deliver value
    to shareholders while maintaining our commitment to all stakeholders.
    """
    
    # Define schema for long document extraction
    comprehensive_schema = [
        {
            "company_name": "Apple Inc.",
            "report_year": "2024",
            "financial_summary": {
                "total_revenue": "$383.3 billion",
                "revenue_growth": "15%",
                "gross_margin": "44.1%",
                "operating_margin": "25.3%",
                "net_income": "$97.0 billion",
                "earnings_per_share": "$6.13",
                "operating_cash_flow": "$110.5 billion",
                "free_cash_flow": "$99.6 billion",
                "cash_position": "$162.1 billion"
            },
            "business_segments": [
                {
                    "segment_name": "iPhone",
                    "revenue": "$200.6 billion",
                    "growth_rate": "12%",
                    "key_metrics": ["units sold", "average selling price"]
                },
                {
                    "segment_name": "Services",
                    "revenue": "$85.2 billion",
                    "growth_rate": "18%",
                    "key_metrics": ["subscriber count", "ARPU"]
                }
            ],
            "research_development": {
                "rd_investment": "$29.9 billion",
                "rd_percentage": "7.8%",
                "key_focus_areas": ["AI", "AR/VR", "autonomous systems"],
                "patent_count": "new patents filed",
                "team_size": "number of engineers"
            },
            "acquisitions": [
                {
                    "company_acquired": "AI Startup Inc.",
                    "acquisition_price": "$2.1 billion",
                    "acquisition_method": "cash",
                    "target_revenue": "$500 million",
                    "strategic_rationale": "enhance AI capabilities"
                }
            ],
            "market_position": {
                "market_rank": "#1",
                "market_share": "52%",
                "competitive_advantages": ["brand loyalty", "ecosystem integration"]
            },
            "sustainability_metrics": {
                "carbon_neutral_status": "achieved",
                "renewable_energy_percentage": "100%",
                "waste_reduction": "zero waste to landfill",
                "sustainability_investment": "$500 million"
            },
            "workforce_metrics": {
                "total_employees": "164,000",
                "diversity_metrics": {
                    "women_percentage": "35%",
                    "leadership_diversity": "30%"
                },
                "training_investment": "$200 million"
            },
            "risk_factors": [
                "supply chain disruptions",
                "regulatory challenges",
                "competitive pressure",
                "cybersecurity threats"
            ],
            "future_outlook": {
                "revenue_guidance": "$420-$440 billion",
                "growth_expectations": "12-15%",
                "investment_priorities": ["AI", "sustainability", "new products"],
                "capital_expenditure": "$15 billion"
            }
        }
    ]
    
    print("📄 Long Document Processing Example")
    print("=" * 60)
    print(f"📊 Processing document with {len(long_document):,} characters")
    print(f"📝 Word count: ~{len(long_document.split()):,} words")
    
    try:
        # Extract comprehensive information from long document
        results = extract(
            text=long_document,
            schema=comprehensive_schema,
            model="gemini-1.5-flash",
            api_key=os.getenv("GOOGLE_API_KEY"),
            # Configure for long document processing
            chunk_size=8000,  # Larger chunks for better context
            chunk_overlap=500,  # Overlap to maintain context
            max_workers=4  # Parallel processing
        )
        
        print("\n✅ Long document extraction completed!")
        
        # Display comprehensive results
        for i, result in enumerate(results, 1):
            print(f"\n--- Comprehensive Analysis {i} ---")
            
            # Company and report info
            if 'company_name' in result:
                print(f"🏢 Company: {result['company_name']}")
            if 'report_year' in result:
                print(f"📅 Report Year: {result['report_year']}")
            
            # Financial summary
            if 'financial_summary' in result:
                print(f"\n💰 Financial Summary:")
                for metric, value in result['financial_summary'].items():
                    print(f"  {metric.replace('_', ' ').title()}: {value}")
            
            # Business segments
            if 'business_segments' in result:
                print(f"\n📊 Business Segments:")
                for segment in result['business_segments']:
                    name = segment.get('segment_name', 'Unknown')
                    revenue = segment.get('revenue', 'N/A')
                    growth = segment.get('growth_rate', 'N/A')
                    print(f"  • {name}: {revenue} ({growth} growth)")
            
            # R&D information
            if 'research_development' in result:
                print(f"\n🔬 Research & Development:")
                rd = result['research_development']
                if 'rd_investment' in rd:
                    print(f"  Investment: {rd['rd_investment']}")
                if 'key_focus_areas' in rd:
                    print(f"  Focus Areas: {', '.join(rd['key_focus_areas'])}")
            
            # Acquisitions
            if 'acquisitions' in result:
                print(f"\n🏢 Acquisitions:")
                for acq in result['acquisitions']:
                    company = acq.get('company_acquired', 'Unknown')
                    price = acq.get('acquisition_price', 'N/A')
                    print(f"  • {company}: {price}")
            
            # Risk factors
            if 'risk_factors' in result:
                print(f"\n⚠️  Risk Factors:")
                for risk in result['risk_factors']:
                    print(f"  • {risk}")
            
            # Future outlook
            if 'future_outlook' in result:
                print(f"\n🔮 Future Outlook:")
                outlook = result['future_outlook']
                for key, value in outlook.items():
                    if isinstance(value, list):
                        print(f"  {key.replace('_', ' ').title()}: {', '.join(value)}")
                    else:
                        print(f"  {key.replace('_', ' ').title()}: {value}")
        
        # Save comprehensive results
        output_file = "output/long_document_analysis.json"
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\n💾 Comprehensive analysis saved to {output_file}")
        
        # Generate processing statistics
        print(f"\n📈 Processing Statistics:")
        print(f"  • Document length: {len(long_document):,} characters")
        print(f"  • Estimated chunks: {len(long_document) // 8000 + 1}")
        print(f"  • Extracted entities: {len(results)}")
        print(f"  • Processing model: gemini-1.5-flash")
        
        return results
        
    except Exception as e:
        print(f"❌ Error during long document processing: {str(e)}")
        return None

def demonstrate_chunking_strategy():
    """Show different chunking strategies for long documents."""
    
    print("\n📝 Document Chunking Strategies")
    print("=" * 50)
    
    sample_long_text = "This is a very long document... " * 1000  # Simulate long text
    
    strategies = [
        {"name": "Small Chunks", "chunk_size": 2000, "overlap": 200},
        {"name": "Medium Chunks", "chunk_size": 5000, "overlap": 500},
        {"name": "Large Chunks", "chunk_size": 10000, "overlap": 1000}
    ]
    
    for strategy in strategies:
        chunk_count = len(sample_long_text) // strategy["chunk_size"] + 1
        print(f"\n{strategy['name']}:")
        print(f"  Chunk Size: {strategy['chunk_size']:,} chars")
        print(f"  Overlap: {strategy['overlap']:,} chars")
        print(f"  Estimated Chunks: {chunk_count}")
        print(f"  Best for: {'Quick processing' if strategy['chunk_size'] < 5000 else 'Better context'}")

if __name__ == "__main__":
    print("📄 LangExtract Long Document Processing")
    print("Handling large documents with precision")
    print("=" * 70)
    
    if not os.getenv("GOOGLE_API_KEY"):
        print("⚠️  Please set your GOOGLE_API_KEY in the .env file")
    else:
        # Demonstrate chunking strategies
        demonstrate_chunking_strategy()
        
        # Process long document
        results = long_document_example()
        
        if results:
            print("\n🎉 Long document processing completed!")
            print("\n📚 Use cases for long documents:")
            print("  • Annual report analysis")
            print("  • Legal document review")
            print("  • Research paper extraction")
            print("  • Contract analysis")
            print("  • Technical documentation processing")
            print("  • Literature analysis")
