#!/usr/bin/env python3
"""
Interactive AI Innovation Analyzer
Allows selection of specific company types for analysis.
"""

import sys
import os
from datetime import datetime
from ai_innovation_analyzer import AIInnovationAnalyzer
from config.ai_innovation_config import (
    get_available_company_types, 
    get_companies_by_type,
    get_company_type_description,
    print_company_filter_options,
    COMPANY_FILTER_CONFIG
)

def print_banner():
    """Print application banner."""
    print("=" * 60)
    print("🤖 AI Innovation Analyzer - Company Type Selector")
    print("=" * 60)
    print()

def select_company_types():
    """Interactive company type selection."""
    print_company_filter_options()
    print("\n" + "=" * 40)
    print("Select Company Types to Analyze:")
    print("Enter numbers separated by commas (e.g., 1,3,5)")
    print("Or press Enter for default selection")
    print("=" * 40)
    
    available_types = get_available_company_types()
    
    while True:
        try:
            user_input = input("\nYour selection: ").strip()
            
            # Use default if empty
            if not user_input:
                selected_types = COMPANY_FILTER_CONFIG["default_types"]
                print(f"Using default types: {', '.join(selected_types)}")
                break
            
            # Parse selections
            selections = [int(x.strip()) for x in user_input.split(",")]
            
            # Validate selections
            if all(1 <= sel <= len(available_types) for sel in selections):
                selected_types = [available_types[sel-1] for sel in selections]
                print(f"Selected types: {', '.join(selected_types)}")
                break
            else:
                print(f"❌ Invalid selection. Please enter numbers between 1 and {len(available_types)}")
                
        except ValueError:
            print("❌ Invalid input. Please enter numbers separated by commas.")
        except KeyboardInterrupt:
            print("\n👋 Analysis cancelled.")
            sys.exit(0)
    
    return selected_types

def preview_selected_companies(company_types):
    """Show which companies will be analyzed."""
    companies = get_companies_by_type(company_types)
    
    print(f"\n📋 Companies to be analyzed ({len(companies)} total):")
    print("-" * 50)
    
    # Group by type for better display
    by_type = {}
    for company in companies:
        comp_type = company.get('type', 'Unknown')
        if comp_type not in by_type:
            by_type[comp_type] = []
        by_type[comp_type].append(company)
    
    for comp_type in company_types:
        if comp_type in by_type:
            print(f"\n{comp_type} ({len(by_type[comp_type])} companies):")
            for company in by_type[comp_type]:
                print(f"  • {company['name']} ({company['symbol']}) - {company['category']}")
    
    print("\n" + "=" * 50)
    return companies

def confirm_analysis():
    """Confirm before starting analysis."""
    while True:
        try:
            response = input("Proceed with analysis? (y/n): ").strip().lower()
            if response in ['y', 'yes']:
                return True
            elif response in ['n', 'no']:
                return False
            else:
                print("Please enter 'y' for yes or 'n' for no.")
        except KeyboardInterrupt:
            print("\n👋 Analysis cancelled.")
            sys.exit(0)

def main():
    """Main interactive analysis function."""
    try:
        print_banner()
        
        # Check for Google API key
        if not os.getenv("GOOGLE_API_KEY"):
            print("❌ Error: GOOGLE_API_KEY not found in environment variables.")
            print("Please set your Google API key in a .env file.")
            sys.exit(1)
        
        # Step 1: Select company types
        selected_types = select_company_types()
        
        # Step 2: Preview selected companies
        companies = preview_selected_companies(selected_types)
        
        # Step 3: Confirm analysis
        if not confirm_analysis():
            print("👋 Analysis cancelled. Goodbye!")
            sys.exit(0)
        
        # Step 4: Run analysis
        print("\n🚀 Starting AI Innovation Analysis...")
        print(f"⏱️  This may take a few minutes for {len(companies)} companies...")
        
        analyzer = AIInnovationAnalyzer()
        results = analyzer.analyze_all_companies(company_types=selected_types)
        
        if not results:
            print("❌ No analysis results generated.")
            sys.exit(1)
        
        # Step 5: Display results
        print("\n" + "=" * 60)
        print("🏆 AI INNOVATION RANKINGS")
        print("=" * 60)
        
        for i, analysis in enumerate(results, 1):
            score = analysis.innovation_score.total_score
            percentage = (score / 14) * 100
            
            print(f"\n{i:2d}. {analysis.company_name} ({analysis.symbol})")
            print(f"    Innovation Score: {score}/14 ({percentage:.1f}%)")
            print(f"    Category: {analysis.category}")
            
            # Show score breakdown
            scores = analysis.innovation_score
            print(f"    R&D: {scores.rd_investment_score}, Products: {scores.new_products_score}, "
                  f"Patents: {scores.patents_score}, Tech: {scores.tech_adoption_score}")
        
        # Step 6: Export results
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_filename = f"ai_innovation_rankings_selective_{timestamp}.csv"
        json_filename = f"ai_innovation_data_selective_{timestamp}.json"
        
        analyzer.export_to_csv(results, csv_filename)
        analyzer.export_to_json(results, json_filename)
        
        print(f"\n💾 Results exported to:")
        print(f"   📄 CSV: output/{csv_filename}")
        print(f"   📄 JSON: output/{json_filename}")
        
        # Show summary statistics
        print(f"\n📊 Analysis Summary:")
        print(f"   Companies Analyzed: {len(results)}")
        print(f"   Company Types: {', '.join(selected_types)}")
        print(f"   Average Score: {sum(r.innovation_score.total_score for r in results) / len(results):.1f}/14")
        print(f"   Top Score: {results[0].innovation_score.total_score}/14 ({results[0].company_name})")
        
        print("\n🎉 Analysis complete! Happy investing! 📈")
        
    except Exception as e:
        print(f"\n❌ Analysis failed: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
