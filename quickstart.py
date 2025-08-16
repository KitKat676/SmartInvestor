#!/usr/bin/env python3
"""
LangExtract Quick Start Script
Run this script to quickly test LangExtract with sample data.
"""

import os
import sys
import json
from pathlib import Path
from dotenv import load_dotenv

# Add project root to path
project_root = Path(__file__).parent
sys.path.append(str(project_root))

# Import configuration
from config.langextract_config import DEFAULT_CONFIG, FINANCIAL_SCHEMA, MODELS

def check_setup():
    """Check if the environment is properly set up."""
    print("🔍 Checking LangExtract setup...")
    
    issues = []
    
    # Check if .env file exists
    env_file = project_root / ".env"
    if not env_file.exists():
        issues.append("❌ .env file not found")
    else:
        print("✅ .env file found")
    
    # Load environment variables
    load_dotenv()
    
    # Check API keys
    google_key = os.getenv("GOOGLE_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")
    
    if google_key:
        print("✅ Google API key configured")
    else:
        issues.append("⚠️  Google API key not found (required for Gemini)")
    
    if openai_key:
        print("✅ OpenAI API key configured")
    else:
        print("ℹ️  OpenAI API key not configured (optional)")
    
    # Check if langextract is installed
    try:
        import langextract
        print("✅ LangExtract library imported successfully")
    except ImportError:
        issues.append("❌ LangExtract not installed - run: pip install langextract")
    
    # Check output directory
    output_dir = project_root / "output"
    if not output_dir.exists():
        output_dir.mkdir()
        print("✅ Output directory created")
    else:
        print("✅ Output directory exists")
    
    if issues:
        print("\n⚠️  Setup Issues Found:")
        for issue in issues:
            print(f"  {issue}")
        return False
    else:
        print("\n🎉 Setup looks good!")
        return True

def quick_demo():
    """Run a quick demonstration of LangExtract."""
    from langextract import extract
    
    print("\n🚀 Running Quick Demo...")
    print("=" * 50)
    
    # Sample financial text
    sample_text = """
    Apple Inc. reported strong Q4 2024 earnings with total revenue of $94.9 billion, 
    up 6% year-over-year. iPhone revenue reached $46.2 billion, while Services 
    generated $25.0 billion. CEO Tim Cook highlighted the company's success across 
    all product categories. The company's gross margin was 46.2% and operating 
    margin reached 30.7%. Apple returned $29 billion to shareholders during the quarter.
    """
    
    try:
        # Perform extraction
        results = extract(
            text=sample_text,
            schema=FINANCIAL_SCHEMA,
            model=DEFAULT_CONFIG["model"],
            api_key=os.getenv("GOOGLE_API_KEY")
        )
        
        print("✅ Extraction completed successfully!")
        print(f"📊 Results found: {len(results)}")
        
        # Display results
        if results:
            result = results[0]
            print("\n📋 Extracted Information:")
            print(f"  Company: {result.get('company_name', 'N/A')}")
            print(f"  Revenue: {result.get('total_revenue', 'N/A')}")
            print(f"  Growth: {result.get('revenue_growth', 'N/A')}")
            print(f"  CEO Statement: {result.get('ceo_statement', 'N/A')}")
            
            # Save results
            output_file = project_root / "output" / "quick_demo_results.json"
            with open(output_file, 'w') as f:
                json.dump(results, f, indent=2)
            print(f"\n💾 Results saved to: {output_file}")
        
        return True
        
    except Exception as e:
        print(f"❌ Demo failed: {str(e)}")
        print("💡 Check your API key configuration")
        return False

def show_next_steps():
    """Show user what to do next."""
    print("\n🎯 Next Steps:")
    print("=" * 50)
    print("1. 📓 Open the Jupyter notebook: notebooks/langextract_comprehensive_guide.ipynb")
    print("2. 🔧 Customize schemas in: config/langextract_config.py")  
    print("3. 📊 Try examples in: examples/")
    print("4. 📂 Check outputs in: output/")
    print("\n📚 Available Examples:")
    print("  • python examples/basic_extraction.py")
    print("  • python examples/financial_analysis.py")
    print("  • python examples/medical_extraction.py")
    print("  • python examples/long_document_processing.py")
    
    print("\n🔧 Configuration:")
    print("  • Edit .env file to add your API keys")
    print("  • Modify config/langextract_config.py for custom schemas")
    print("  • Adjust DEFAULT_CONFIG for your needs")

def main():
    """Main function to run the quick start."""
    print("🚀 LangExtract Quick Start")
    print("=" * 60)
    print("Welcome to your LangExtract setup for SmartInvestor!")
    
    # Check setup
    if not check_setup():
        print("\n⚠️  Please fix the setup issues above and try again.")
        print("📖 See README.md for detailed setup instructions.")
        return
    
    # Run demo
    demo_success = quick_demo()
    
    # Show next steps
    show_next_steps()
    
    if demo_success:
        print("\n🎉 Quick start completed successfully!")
        print("🔍 You're ready to explore LangExtract's powerful features!")
    else:
        print("\n⚠️  Demo encountered issues, but setup looks good.")
        print("🔧 Try running individual examples or check API key configuration.")

if __name__ == "__main__":
    main()
