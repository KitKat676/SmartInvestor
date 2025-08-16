#!/usr/bin/env python3
"""
Test AI Innovation Analyzer
Quick test to verify the setup and functionality.
"""

import os
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.append(str(project_root))

def test_imports():
    """Test that all required modules can be imported."""
    print("🧪 Testing imports...")
    
    try:
        from dotenv import load_dotenv
        print("✅ dotenv imported")
        
        from langextract import extract
        print("✅ langextract imported")
        
        from ai_innovation_analyzer import AIInnovationAnalyzer
        print("✅ AIInnovationAnalyzer imported")
        
        from data_fetcher import DocumentFetcher
        print("✅ DocumentFetcher imported")
        
        from config.ai_innovation_config import AI_COMPANIES
        print("✅ Configuration imported")
        
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_configuration():
    """Test configuration loading."""
    print("\n🔧 Testing configuration...")
    
    try:
        from config.ai_innovation_config import (
            AI_COMPANIES, SCORING_CRITERIA, MAX_INNOVATION_SCORE
        )
        
        print(f"✅ Loaded {len(AI_COMPANIES)} AI companies")
        print(f"✅ Maximum innovation score: {MAX_INNOVATION_SCORE}")
        print(f"✅ Scoring criteria configured")
        
        # Show sample companies
        print("📋 Sample companies:")
        for i, company in enumerate(AI_COMPANIES[:5], 1):
            category = company.get('category', 'AI Technology')
            print(f"  {i}. {company['name']} ({company['symbol']}) - {category}")
        
        return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False

def test_api_key():
    """Test API key configuration."""
    print("\n🔑 Testing API key...")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if api_key:
        print("✅ Google API key found")
        print(f"   Key length: {len(api_key)} characters")
        print(f"   Key prefix: {api_key[:10]}...")
        return True
    else:
        print("❌ Google API key not found")
        print("💡 Please set GOOGLE_API_KEY in the .env file")
        return False

def test_analyzer_initialization():
    """Test analyzer initialization."""
    print("\n🤖 Testing analyzer initialization...")
    
    try:
        from ai_innovation_analyzer import AIInnovationAnalyzer
        
        analyzer = AIInnovationAnalyzer()
        print("✅ Analyzer initialized successfully")
        print(f"✅ Loaded {len(analyzer.ai_companies)} companies for analysis")
        
        return analyzer
    except Exception as e:
        print(f"❌ Analyzer initialization failed: {e}")
        return None

def test_document_fetcher():
    """Test document fetcher."""
    print("\n📄 Testing document fetcher...")
    
    try:
        from data_fetcher import DocumentFetcher
        
        fetcher = DocumentFetcher()
        print("✅ Document fetcher initialized")
        
        # Test with a sample company (using fallback content)
        annual_report, transcript = fetcher.get_company_documents("NVDA", "NVIDIA Corporation")
        
        print(f"✅ Fetched annual report ({len(annual_report)} characters)")
        print(f"✅ Fetched transcript ({len(transcript)} characters)")
        
        return True
    except Exception as e:
        print(f"❌ Document fetcher test failed: {e}")
        return False

def test_single_company_analysis():
    """Test analysis of a single company."""
    print("\n🏢 Testing single company analysis...")
    
    try:
        from ai_innovation_analyzer import AIInnovationAnalyzer
        
        analyzer = AIInnovationAnalyzer()
        
        # Test with NVIDIA (likely to have good innovation data)
        test_company = {"symbol": "NVDA", "name": "NVIDIA Corporation"}
        
        print(f"📊 Analyzing {test_company['name']}...")
        
        analysis = analyzer.analyze_company(test_company["symbol"], test_company["name"])
        
        print("✅ Analysis completed successfully")
        print(f"   Innovation Score: {analysis.innovation_score.total_score}")
        print(f"   R&D Percentage: {analysis.rd_percentage}%")
        print(f"   New Products: {analysis.new_products_count}")
        print(f"   Patents: {analysis.patents_count}")
        print(f"   Summary: {analysis.innovation_summary[:100]}...")
        
        return analysis
    except Exception as e:
        print(f"❌ Single company analysis failed: {e}")
        return None

def test_csv_export():
    """Test CSV export functionality."""
    print("\n💾 Testing CSV export...")
    
    try:
        from ai_innovation_analyzer import AIInnovationAnalyzer, CompanyAnalysis, InnovationScore
        from datetime import datetime
        
        analyzer = AIInnovationAnalyzer()
        
        # Create a test analysis
        test_score = InnovationScore()
        test_score.rd_investment_score = 3
        test_score.new_products_score = 2
        test_score.patents_score = 2
        test_score.tech_adoption_score = 3
        test_score.strategic_vision_score = 2
        test_score.partnerships_score = 1
        test_score.calculate_total()
        
        test_analysis = CompanyAnalysis(
            symbol="TEST",
            name="Test Company",
            market_cap="N/A",
            innovation_score=test_score,
            rd_percentage=12.5,
            new_products_count=5,
            patents_count=25,
            tech_mentions=["AI", "machine learning"],
            innovation_summary="Leading AI innovation company",
            competitive_differentiation="Strong AI platform and partnerships",
            analysis_date=datetime.now().strftime("%Y-%m-%d")
        )
        
        # Export test data
        csv_path = analyzer.export_to_csv([test_analysis], "test_output.csv")
        
        print(f"✅ CSV export successful: {csv_path}")
        
        # Verify file exists
        if os.path.exists(csv_path):
            file_size = os.path.getsize(csv_path)
            print(f"✅ File created: {file_size} bytes")
            return True
        else:
            print("❌ File not created")
            return False
            
    except Exception as e:
        print(f"❌ CSV export test failed: {e}")
        return False

def main():
    """Run all tests."""
    print("🧪 AI Innovation Analyzer Test Suite")
    print("=" * 60)
    
    tests_passed = 0
    total_tests = 6
    
    # Run tests
    if test_imports():
        tests_passed += 1
    
    if test_configuration():
        tests_passed += 1
    
    if test_api_key():
        tests_passed += 1
    
    if test_analyzer_initialization():
        tests_passed += 1
    
    if test_document_fetcher():
        tests_passed += 1
    
    if test_csv_export():
        tests_passed += 1
    
    # Optional: Test single company analysis (requires API key)
    if os.getenv("GOOGLE_API_KEY"):
        print("\n🚀 Running optional API test...")
        if test_single_company_analysis():
            print("✅ API test passed")
        else:
            print("⚠️  API test failed (but this is optional)")
    
    # Summary
    print(f"\n📊 Test Results: {tests_passed}/{total_tests} passed")
    
    if tests_passed == total_tests:
        print("🎉 All tests passed! The AI Innovation Analyzer is ready to use.")
        print("\n🚀 Next steps:")
        print("  1. Set your GOOGLE_API_KEY in the .env file")
        print("  2. Run: python run_ai_analysis.py --test")
        print("  3. For full analysis: python run_ai_analysis.py")
        return 0
    else:
        print("❌ Some tests failed. Please check the setup.")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
