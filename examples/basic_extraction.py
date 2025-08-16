"""
Basic LangExtract Example
Demonstrates fundamental text extraction capabilities with source grounding.
"""

import os
from dotenv import load_dotenv
from langextract import extract

# Load environment variables
load_dotenv()

def basic_extraction_example():
    """Demonstrate basic entity extraction with LangExtract."""
    
    # Sample text for extraction
    sample_text = """
    Apple Inc. reported strong quarterly earnings today, with revenue reaching $89.5 billion 
    in Q4 2024, representing a 12% increase year-over-year. CEO Tim Cook highlighted the 
    company's success in the iPhone 15 launch, which contributed significantly to the growth.
    
    The company's services division also performed well, generating $22.3 billion in revenue.
    Apple's stock price (AAPL) closed at $185.42, up 3.2% from the previous day.
    
    Looking ahead, Apple announced plans to invest $15 billion in research and development
    for 2025, focusing on artificial intelligence and augmented reality technologies.
    """
    
    # Define extraction schema with examples
    examples = [
        {
            "company": "Tesla Inc.",
            "revenue": "$23.4 billion",
            "stock_symbol": "TSLA",
            "stock_price": "$245.67",
            "ceo": "Elon Musk",
            "investment_amount": "$5.2 billion",
            "focus_areas": ["electric vehicles", "autonomous driving"]
        }
    ]
    
    print("🚀 Starting basic extraction example...")
    print(f"📄 Processing text of {len(sample_text)} characters")
    
    try:
        # Perform extraction
        results = extract(
            text=sample_text,
            schema=examples,
            model="gemini-1.5-flash",  # Use Gemini model
            api_key=os.getenv("GOOGLE_API_KEY")
        )
        
        print("\n✅ Extraction completed!")
        print("\n📊 Results:")
        
        for i, result in enumerate(results, 1):
            print(f"\n--- Result {i} ---")
            for key, value in result.items():
                if key != 'source_grounding':  # Display source grounding separately
                    print(f"  {key}: {value}")
            
            # Show source grounding if available
            if 'source_grounding' in result:
                print(f"  📍 Source locations:")
                for field, locations in result['source_grounding'].items():
                    print(f"    {field}: {locations}")
        
        # Save results
        output_file = "output/basic_extraction_results.json"
        import json
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\n💾 Results saved to {output_file}")
        
        return results
        
    except Exception as e:
        print(f"❌ Error during extraction: {str(e)}")
        print("💡 Make sure you have set your GOOGLE_API_KEY in the .env file")
        return None

def demonstrate_visualization():
    """Show how to generate interactive HTML visualization."""
    
    try:
        from langextract import visualize
        
        sample_text = """
        Microsoft Corporation announced its quarterly results yesterday, showing impressive 
        growth across all business segments. The company reported total revenue of $62.0 billion 
        for Q3 2024, marking an 18% increase compared to the same period last year.
        
        Azure cloud services led the growth with a 31% increase, generating $25.7 billion in revenue.
        CEO Satya Nadella emphasized the company's continued investment in AI technologies, 
        particularly in their Copilot suite of products.
        """
        
        examples = [
            {
                "company": "Google Inc.",
                "total_revenue": "$74.3 billion",
                "growth_rate": "15%",
                "key_segment": "Search and advertising",
                "segment_revenue": "$45.2 billion",
                "ceo": "Sundar Pichai"
            }
        ]
        
        print("\n🎨 Generating interactive visualization...")
        
        results = extract(
            text=sample_text,
            schema=examples,
            model="gemini-1.5-flash",
            api_key=os.getenv("GOOGLE_API_KEY")
        )
        
        # Generate HTML visualization
        html_output = visualize(
            text=sample_text,
            extractions=results,
            output_file="output/basic_extraction_visualization.html"
        )
        
        print("✅ Interactive HTML visualization generated!")
        print("📂 Open 'output/basic_extraction_visualization.html' in your browser")
        
    except Exception as e:
        print(f"❌ Visualization error: {str(e)}")

if __name__ == "__main__":
    print("🔍 LangExtract Basic Example")
    print("=" * 50)
    
    # Check if API key is configured
    if not os.getenv("GOOGLE_API_KEY"):
        print("⚠️  Please set your GOOGLE_API_KEY in the .env file")
        print("You can get an API key from: https://makersuite.google.com/app/apikey")
    else:
        # Run basic extraction
        results = basic_extraction_example()
        
        if results:
            # Generate visualization
            demonstrate_visualization()
            
            print("\n🎉 Example completed successfully!")
            print("📋 Next steps:")
            print("  1. Check the output/ directory for results")
            print("  2. Open the HTML file to see interactive visualization")
            print("  3. Try the other examples: financial_analysis.py, medical_extraction.py")
