"""
Financial Analysis with LangExtract
Demonstrates extraction of investment-related information from financial documents.
Perfect for the SmartInvestor project!
"""

import os
import json
from dotenv import load_dotenv
from langextract import extract

# Load environment variables
load_dotenv()

def financial_document_extraction():
    """Extract structured investment data from financial reports."""
    
    # Sample financial document text
    financial_text = """
    QUARTERLY EARNINGS REPORT - Q4 2024
    
    NVIDIA Corporation (NASDAQ: NVDA) today reported record revenue of $60.9 billion for 
    the fourth quarter ended January 28, 2024, up 22% from the previous quarter and up 409% 
    from a year ago. Net income reached $14.9 billion, representing a 769% increase year-over-year.
    
    Data Center revenue was $47.5 billion, up 27% from the previous quarter and up 409% 
    from a year ago. Gaming revenue was $2.9 billion, up 56% from the previous quarter 
    and up 6% from a year ago.
    
    The company declared a quarterly cash dividend of $0.04 per share, to be paid on 
    March 28, 2024 to shareholders of record on March 7, 2024.
    
    CEO Jensen Huang stated: "We had an outstanding quarter as global demand for our 
    data center platforms surged. Enterprise adoption of NVIDIA AI is accelerating."
    
    Gross margin was 73.0%, compared to 70.1% in the previous quarter. Operating expenses 
    were $3.9 billion, up 1% from the previous quarter.
    
    For the first quarter of fiscal 2025, NVIDIA expects revenue of $24.0 billion, 
    plus or minus 2%. The company projects continued strong growth in AI and data center markets.
    
    Risk factors include potential trade restrictions, supply chain constraints, and 
    increased competition in the AI chip market. The company maintains a strong balance 
    sheet with $50.3 billion in cash and marketable securities.
    """
    
    # Define financial extraction schema
    financial_schema = [
        {
            "company_name": "Apple Inc.",
            "stock_symbol": "AAPL",
            "quarter": "Q3 2024",
            "total_revenue": "$89.5 billion",
            "revenue_growth_qoq": "8%",
            "revenue_growth_yoy": "15%",
            "net_income": "$22.3 billion",
            "net_income_growth": "25%",
            "segment_revenues": {
                "iPhone": "$43.8 billion",
                "Services": "$22.3 billion",
                "Mac": "$7.2 billion"
            },
            "dividend_per_share": "$0.24",
            "dividend_date": "2024-11-14",
            "gross_margin": "45.2%",
            "operating_expenses": "$15.3 billion",
            "guidance": {
                "next_quarter_revenue": "$125 billion",
                "revenue_range": "plus or minus 3%"
            },
            "ceo_statement": "We are pleased with our strong performance",
            "risk_factors": ["supply chain issues", "regulatory challenges"],
            "cash_position": "$162.1 billion",
            "key_metrics": {
                "eps": "$1.46",
                "free_cash_flow": "$24.1 billion"
            }
        }
    ]
    
    print("💰 Financial Document Analysis")
    print("=" * 50)
    print(f"📊 Analyzing financial document ({len(financial_text)} characters)")
    
    try:
        # Extract financial information
        results = extract(
            text=financial_text,
            schema=financial_schema,
            model="gemini-1.5-flash",
            api_key=os.getenv("GOOGLE_API_KEY")
        )
        
        print("\n✅ Financial extraction completed!")
        
        # Display results in a structured format
        for i, result in enumerate(results, 1):
            print(f"\n--- Financial Analysis {i} ---")
            
            # Basic company info
            if 'company_name' in result:
                print(f"🏢 Company: {result['company_name']}")
            if 'stock_symbol' in result:
                print(f"📈 Symbol: {result['stock_symbol']}")
            if 'quarter' in result:
                print(f"📅 Period: {result['quarter']}")
                
            # Revenue metrics
            print(f"\n💵 Revenue Metrics:")
            if 'total_revenue' in result:
                print(f"  Total Revenue: {result['total_revenue']}")
            if 'revenue_growth_yoy' in result:
                print(f"  YoY Growth: {result['revenue_growth_yoy']}")
            if 'revenue_growth_qoq' in result:
                print(f"  QoQ Growth: {result['revenue_growth_qoq']}")
                
            # Profitability
            if 'net_income' in result:
                print(f"  Net Income: {result['net_income']}")
            if 'gross_margin' in result:
                print(f"  Gross Margin: {result['gross_margin']}")
                
            # Segment performance
            if 'segment_revenues' in result:
                print(f"\n📊 Segment Revenues:")
                for segment, revenue in result['segment_revenues'].items():
                    print(f"  {segment}: {revenue}")
                    
            # Forward guidance
            if 'guidance' in result:
                print(f"\n🔮 Guidance:")
                for key, value in result['guidance'].items():
                    print(f"  {key}: {value}")
                    
            # Risk factors
            if 'risk_factors' in result:
                print(f"\n⚠️  Risk Factors:")
                for risk in result['risk_factors']:
                    print(f"  • {risk}")
        
        # Save results
        output_file = "output/financial_analysis_results.json"
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\n💾 Results saved to {output_file}")
        
        return results
        
    except Exception as e:
        print(f"❌ Error during financial extraction: {str(e)}")
        return None

def investment_screening_example():
    """Demonstrate investment screening using LangExtract."""
    
    # Sample investment research text
    research_text = """
    Investment Research Note: Tesla Inc. (TSLA)
    
    Recommendation: BUY
    Target Price: $350
    Current Price: $242.50
    Upside Potential: 44%
    
    Investment Thesis:
    Tesla continues to dominate the electric vehicle market with strong delivery numbers
    and expanding manufacturing capacity. The company delivered 1.81 million vehicles 
    in 2024, representing 38% growth year-over-year.
    
    Key Strengths:
    - Market leader in EVs with 20% global market share
    - Strong brand and customer loyalty
    - Vertical integration advantages
    - Expanding energy storage business
    - Autonomous driving technology leadership
    
    Key Risks:
    - Increasing competition from traditional automakers
    - Regulatory challenges in key markets
    - CEO risk and governance concerns
    - High valuation multiples
    
    Valuation Metrics:
    P/E Ratio: 45.2x
    EV/EBITDA: 28.5x
    Price/Sales: 6.8x
    PEG Ratio: 1.2
    
    Financial Highlights:
    Revenue (TTM): $96.8 billion
    Gross Margin: 19.3%
    Free Cash Flow: $7.5 billion
    Debt/Equity: 0.15
    ROE: 23.1%
    """
    
    # Investment screening schema
    investment_schema = [
        {
            "company_name": "Apple Inc.",
            "stock_symbol": "AAPL",
            "recommendation": "BUY",
            "target_price": "$200",
            "current_price": "$185",
            "upside_potential": "8%",
            "investment_thesis": "Strong fundamentals and market position",
            "key_strengths": [
                "Market leadership",
                "Strong financials",
                "Innovation capabilities"
            ],
            "key_risks": [
                "Market competition",
                "Regulatory risks"
            ],
            "valuation_metrics": {
                "pe_ratio": "25.5x",
                "ev_ebitda": "18.2x",
                "price_sales": "6.1x",
                "peg_ratio": "1.8"
            },
            "financial_highlights": {
                "revenue_ttm": "$383.3 billion",
                "gross_margin": "44.1%",
                "free_cash_flow": "$99.6 billion",
                "debt_equity": "0.78",
                "roe": "147.4%"
            }
        }
    ]
    
    print("\n🎯 Investment Screening Analysis")
    print("=" * 50)
    
    try:
        results = extract(
            text=research_text,
            schema=investment_schema,
            model="gemini-1.5-flash",
            api_key=os.getenv("GOOGLE_API_KEY")
        )
        
        print("✅ Investment screening completed!")
        
        for result in results:
            print(f"\n📋 Investment Summary:")
            print(f"  Company: {result.get('company_name', 'N/A')}")
            print(f"  Symbol: {result.get('stock_symbol', 'N/A')}")
            print(f"  Recommendation: {result.get('recommendation', 'N/A')}")
            print(f"  Target Price: {result.get('target_price', 'N/A')}")
            print(f"  Upside: {result.get('upside_potential', 'N/A')}")
            
            if 'valuation_metrics' in result:
                print(f"\n📊 Valuation:")
                for metric, value in result['valuation_metrics'].items():
                    print(f"  {metric.upper()}: {value}")
        
        # Save investment screening results
        output_file = "output/investment_screening_results.json"
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\n💾 Investment screening saved to {output_file}")
        
        return results
        
    except Exception as e:
        print(f"❌ Investment screening error: {str(e)}")
        return None

if __name__ == "__main__":
    print("💰 LangExtract Financial Analysis")
    print("Perfect for SmartInvestor applications!")
    print("=" * 60)
    
    if not os.getenv("GOOGLE_API_KEY"):
        print("⚠️  Please set your GOOGLE_API_KEY in the .env file")
    else:
        # Run financial document extraction
        financial_results = financial_document_extraction()
        
        if financial_results:
            # Run investment screening
            investment_results = investment_screening_example()
            
            print("\n🎉 Financial analysis completed!")
            print("\n📈 Use cases for SmartInvestor:")
            print("  • Automated earnings report analysis")
            print("  • Investment research document processing")
            print("  • Risk factor extraction")
            print("  • Competitive analysis")
            print("  • Portfolio screening automation")
