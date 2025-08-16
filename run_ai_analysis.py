#!/usr/bin/env python3
"""
Run AI Innovation Analyzer
Execute the complete innovation analysis for AI companies.
"""

import os
import sys
import argparse
from datetime import datetime
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.append(str(project_root))

from ai_innovation_analyzer import AIInnovationAnalyzer
from config.ai_innovation_config import (
    AI_COMPANIES, MAX_INNOVATION_SCORE, get_available_company_types,
    get_companies_by_type, COMPANY_FILTER_CONFIG
)

def main():
    """Main function to run the AI Innovation Analyzer."""
    
    parser = argparse.ArgumentParser(description='AI Innovation Analyzer for Investment Decisions')
    parser.add_argument('--companies', '-c', type=int, default=10, 
                       help='Number of companies to analyze (default: 10)')
    parser.add_argument('--output', '-o', type=str, 
                       default=f"ai_innovation_rankings_{datetime.now().strftime('%Y%m%d')}.csv",
                       help='Output CSV filename')
    parser.add_argument('--test', '-t', action='store_true',
                       help='Run in test mode with limited companies')
    parser.add_argument('--verbose', '-v', action='store_true',
                       help='Enable verbose logging')
    parser.add_argument('--types', '-T', type=str, nargs='+', 
                       choices=get_available_company_types(),
                       help='Company types to analyze (e.g., --types "Small Cap" "Emerging")')
    parser.add_argument('--list-types', action='store_true',
                       help='List available company types and exit')
    
    args = parser.parse_args()
    
    # Handle list-types option
    if args.list_types:
        print("Available Company Types:")
        print("=" * 40)
        for i, comp_type in enumerate(get_available_company_types(), 1):
            count = len([c for c in AI_COMPANIES if c.get("type") == comp_type])
            print(f"{i}. {comp_type} ({count} companies)")
        print(f"\nDefault types: {', '.join(COMPANY_FILTER_CONFIG['default_types'])}")
        return 0
    
    print("🤖 AI Innovation Analyzer for SmartInvestor")
    print("=" * 70)
    print(f"📊 Analyzing innovation criteria for AI companies")
    print(f"📅 Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"🎯 Maximum Innovation Score: {MAX_INNOVATION_SCORE} points")
    print()
    
    # Display scoring criteria
    print("📋 Innovation Scoring Criteria:")
    print("  • R&D Investment >10% of revenue: +3 points")
    print("  • R&D Investment 5-10% of revenue: +2 points")
    print("  • 5+ new product mentions: +2 points")
    print("  • 10+ patent filings: +2 points")
    print("  • AI/emerging tech mentions: +1 point each (max 3)")
    print("  • CEO innovation statements: +1 point each (max 2)")
    print("  • Strategic partnerships/acquisitions: +1 point each (max 2)")
    print()
    
    # Determine companies to analyze based on types or traditional limit
    if args.types:
        companies_to_analyze = get_companies_by_type(args.types)
        print(f"🎯 Company Types Selected: {', '.join(args.types)}")
        print(f"🏢 Companies to Analyze ({len(companies_to_analyze)}):")
    elif args.test:
        # Use default types for test mode but limit to 3 companies
        companies_to_analyze = get_companies_by_type()[:3]
        print(f"🧪 Test Mode: Using default types, limited to {len(companies_to_analyze)} companies")
        print(f"🏢 Companies to Analyze:")
    else:
        # Traditional behavior: use default types with company limit
        companies_to_analyze = get_companies_by_type()[:args.companies]
        print(f"🏢 Companies to Analyze ({len(companies_to_analyze)}, default types):")
    for i, company in enumerate(companies_to_analyze, 1):
        category = company.get('category', 'AI Technology')
        print(f"  {i:2d}. {company['name']} ({company['symbol']}) - {category}")
    print()
    
    # Check API key
    if not os.getenv("GOOGLE_API_KEY"):
        print("❌ Error: GOOGLE_API_KEY not found in environment variables")
        print("💡 Please set your Google Gemini API key in the .env file")
        print("   You can get an API key from: https://makersuite.google.com/app/apikey")
        return 1
    
    try:
        # Initialize analyzer
        print("🚀 Initializing AI Innovation Analyzer...")
        analyzer = AIInnovationAnalyzer()
        
        # Override company list if testing or limited analysis
        if args.test or args.companies != len(AI_COMPANIES):
            analyzer.ai_companies = companies_to_analyze
        
        print("✅ Analyzer initialized successfully")
        print()
        
        # Run analysis
        print("📊 Starting innovation analysis...")
        print("⏳ This may take several minutes depending on the number of companies...")
        print()
        
        # Pass company types if specified, otherwise use default filtering
        if args.types:
            analyses = analyzer.analyze_all_companies(company_types=args.types)
        else:
            analyses = analyzer.analyze_all_companies()  # Uses default types
        
        if not analyses:
            print("❌ No companies were successfully analyzed")
            return 1
        
        # Export results
        print("💾 Exporting results...")
        csv_path = analyzer.export_to_csv(analyses, args.output)
        
        # Display summary results
        print("\n🏆 Top 10 Most Innovative AI Companies:")
        print("=" * 70)
        print(f"{'Rank':>4} {'Symbol':>6} {'Company':30} {'Score':>5} {'R&D%':>6}")
        print("-" * 70)
        
        for i, analysis in enumerate(analyses[:10], 1):
            company_name = analysis.company_name[:28] + "..." if len(analysis.company_name) > 30 else analysis.company_name
            print(f"{i:4d} {analysis.symbol:6} {company_name:30} {analysis.innovation_score.total_score:5d} {analysis.rd_percentage:5.1f}%")
        
        print()
        
        # Detailed breakdown for top 3
        print("🥇 Top 3 Detailed Analysis:")
        print("=" * 70)
        
        for i, analysis in enumerate(analyses[:3], 1):
            icon = "🥇" if i == 1 else "🥈" if i == 2 else "🥉"
            print(f"\n{icon} {i}. {analysis.company_name} ({analysis.symbol})")
            print(f"   Total Innovation Score: {analysis.innovation_score.total_score}/{MAX_INNOVATION_SCORE}")
            print(f"   Score Breakdown:")
            print(f"     • R&D Investment: {analysis.innovation_score.rd_investment_score}/3 ({analysis.rd_percentage:.1f}% of revenue)")
            print(f"     • New Products: {analysis.innovation_score.new_products_score}/2 ({analysis.new_products_count} products)")
            print(f"     • Patents: {analysis.innovation_score.patents_score}/2 ({analysis.patents_count} filings)")
            print(f"     • Tech Adoption: {analysis.innovation_score.tech_adoption_score}/3")
            print(f"     • Strategic Vision: {analysis.innovation_score.strategic_vision_score}/2")
            print(f"     • Partnerships: {analysis.innovation_score.partnerships_score}/2")
            print(f"   Innovation Summary: {analysis.innovation_summary[:100]}...")
            print(f"   Competitive Edge: {analysis.competitive_differentiation[:100]}...")
        
        # Analysis statistics
        print(f"\n📈 Analysis Statistics:")
        print("=" * 70)
        print(f"  • Companies Successfully Analyzed: {len(analyses)}")
        print(f"  • Average Innovation Score: {sum(a.innovation_score.total_score for a in analyses) / len(analyses):.1f}")
        print(f"  • Highest Score: {analyses[0].innovation_score.total_score}")
        print(f"  • Score Range: {analyses[-1].innovation_score.total_score} - {analyses[0].innovation_score.total_score}")
        print(f"  • Companies with Score ≥10: {len([a for a in analyses if a.innovation_score.total_score >= 10])}")
        print(f"  • Companies with R&D >10%: {len([a for a in analyses if a.rd_percentage > 10])}")
        
        print(f"\n📊 Results exported to: {csv_path}")
        print("💡 Use this data to identify the most innovative AI companies for investment!")
        
        # Investment recommendations
        print(f"\n💰 Investment Recommendations:")
        print("=" * 70)
        
        # Adjust thresholds based on actual score distribution
        max_score = analyses[0].innovation_score.total_score if analyses else 0
        avg_score = sum(a.innovation_score.total_score for a in analyses) / len(analyses) if analyses else 0
        
        # Dynamic thresholds based on score distribution
        high_threshold = max(6, int(avg_score + 2))  # At least 6, or 2+ above average
        emerging_threshold = max(3, int(avg_score))   # At least 3, or around average
        
        print(f"📊 Score Analysis (Avg: {avg_score:.1f}, Max: {max_score}):")
        
        high_performers = [a for a in analyses if a.innovation_score.total_score >= high_threshold]
        if high_performers:
            print(f"\n🔥 Top Innovation Performers (Score ≥{high_threshold}) - {len(high_performers)} companies:")
            for analysis in high_performers[:5]:
                score_pct = (analysis.innovation_score.total_score / 14) * 100
                print(f"   • {analysis.company_name} ({analysis.symbol}) - Score: {analysis.innovation_score.total_score}/14 ({score_pct:.1f}%)")
                print(f"     Key Strengths: R&D: {analysis.innovation_score.rd_investment_score}/3, Tech: {analysis.innovation_score.tech_adoption_score}/3")
        else:
            print(f"\n🔥 No companies reached the high threshold of {high_threshold} points")
        
        emerging_innovators = [a for a in analyses 
                             if emerging_threshold <= a.innovation_score.total_score < high_threshold]
        if emerging_innovators:
            print(f"\n🚀 Solid Innovation Base (Score {emerging_threshold}-{high_threshold-1}) - {len(emerging_innovators)} companies:")
            for analysis in emerging_innovators[:5]:
                score_pct = (analysis.innovation_score.total_score / 14) * 100
                print(f"   • {analysis.company_name} ({analysis.symbol}) - Score: {analysis.innovation_score.total_score}/14 ({score_pct:.1f}%)")
        
        # Show all companies if none meet higher thresholds
        if not high_performers and not emerging_innovators and analyses:
            print(f"\n📋 All Analyzed Companies (Building Innovation Foundation):")
            for i, analysis in enumerate(analyses[:8], 1):
                score_pct = (analysis.innovation_score.total_score / 14) * 100
                print(f"   {i}. {analysis.company_name} ({analysis.symbol}) - {analysis.innovation_score.total_score}/14 ({score_pct:.1f}%)")
        
        # Investment strategy guidance
        print(f"\n💡 Investment Strategy Insights:")
        if max_score >= 8:
            print("   🎯 Focus on top performers with strong innovation metrics")
        elif max_score >= 5:
            print("   🔍 Consider diversified approach across multiple emerging innovators")
        else:
            print("   📈 Focus on companies with strongest tech adoption and R&D commitment")
            print("   ⏰ These may be early-stage opportunities with higher growth potential")
        
        print(f"\n💼 Portfolio Recommendations:")
        print("   📊 Diversify across 3-5 companies from different categories")
        print("   🔬 Prioritize companies with strong R&D investment (>5% of revenue)")
        print("   🚀 Consider recent IPOs and small-cap companies for growth potential")
        print("   ⚖️  Balance innovation scores with fundamental financial metrics")
        
        print("\n🎉 Analysis completed successfully!")
        return 0
        
    except KeyboardInterrupt:
        print("\n⏹️  Analysis interrupted by user")
        return 1
    except Exception as e:
        print(f"\n❌ Analysis failed: {str(e)}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
