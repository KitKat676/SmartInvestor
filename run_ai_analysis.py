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
        
        # Investment recommendations with flexible thresholds
        print(f"\n💰 Investment Recommendations:")
        print("=" * 70)
        
        if not analyses:
            print("❌ No analysis data available for recommendations")
            return 0
        
        # Calculate flexible thresholds based on statistical distribution
        scores = [a.innovation_score.total_score for a in analyses]
        max_score = max(scores)
        min_score = min(scores)
        avg_score = sum(scores) / len(scores)
        
        # Calculate quartiles for more nuanced categorization
        sorted_scores = sorted(scores, reverse=True)
        q1_index = len(sorted_scores) // 4
        q3_index = 3 * len(sorted_scores) // 4
        
        q1_score = sorted_scores[q1_index] if q1_index < len(sorted_scores) else max_score
        q3_score = sorted_scores[q3_index] if q3_index < len(sorted_scores) else min_score
        
        # Flexible threshold calculation
        if max_score >= 10:
            # High-scoring environment - use stricter thresholds
            excellent_threshold = max(10, int(avg_score + 3))
            good_threshold = max(7, int(avg_score + 1))
            watch_threshold = max(4, int(avg_score - 1))
        elif max_score >= 7:
            # Medium-scoring environment - moderate thresholds
            excellent_threshold = max(7, int(avg_score + 2))
            good_threshold = max(5, int(avg_score))
            watch_threshold = max(3, int(avg_score - 2))
        else:
            # Low-scoring environment - use relative performance
            excellent_threshold = max_score
            good_threshold = max(3, int(avg_score + 0.5))
            watch_threshold = max(2, int(avg_score - 1))
        
        print(f"📊 Score Distribution Analysis:")
        print(f"   Range: {min_score} - {max_score} | Average: {avg_score:.1f} | Companies: {len(analyses)}")
        print(f"   Top Quartile (Q1): {q1_score} | Bottom Quartile (Q3): {q3_score}")
        
        # Categorize companies using flexible thresholds
        excellent_performers = [a for a in analyses if a.innovation_score.total_score >= excellent_threshold]
        good_performers = [a for a in analyses if good_threshold <= a.innovation_score.total_score < excellent_threshold]
        watch_list = [a for a in analyses if watch_threshold <= a.innovation_score.total_score < good_threshold]
        underperformers = [a for a in analyses if a.innovation_score.total_score < watch_threshold]
        
        # Display recommendations based on flexible categories
        if excellent_performers:
            print(f"\n🏆 Excellent Innovation Leaders (≥{excellent_threshold}) - {len(excellent_performers)} companies:")
            for i, analysis in enumerate(excellent_performers[:10], 1):  # Show top 10 instead of 5
                score_pct = (analysis.innovation_score.total_score / 14) * 100
                relative_performance = ((analysis.innovation_score.total_score - avg_score) / avg_score * 100) if avg_score > 0 else 0
                print(f"   {i}. {analysis.company_name} ({analysis.symbol})")
                print(f"      Score: {analysis.innovation_score.total_score}/14 ({score_pct:.1f}%) | {relative_performance:+.0f}% vs avg")
                print(f"      Strengths: R&D:{analysis.innovation_score.rd_investment_score}/3, Tech:{analysis.innovation_score.tech_adoption_score}/3, Patents:{analysis.innovation_score.patents_score}/2")
        
        if good_performers:
            print(f"\n🚀 Strong Innovation Potential ({good_threshold}-{excellent_threshold-1}) - {len(good_performers)} companies:")
            for i, analysis in enumerate(good_performers[:5], 1):
                score_pct = (analysis.innovation_score.total_score / 14) * 100
                print(f"   {i}. {analysis.company_name} ({analysis.symbol}) - {analysis.innovation_score.total_score}/14 ({score_pct:.1f}%)")
        
        if watch_list:
            print(f"\n� Innovation Watch List ({watch_threshold}-{good_threshold-1}) - {len(watch_list)} companies:")
            for i, analysis in enumerate(watch_list[:3], 1):
                score_pct = (analysis.innovation_score.total_score / 14) * 100
                print(f"   {i}. {analysis.company_name} ({analysis.symbol}) - {analysis.innovation_score.total_score}/14 ({score_pct:.1f}%)")
        
        if underperformers:
            print(f"\n⚠️  Limited Innovation Data (<{watch_threshold}) - {len(underperformers)} companies:")
            print(f"   Consider fundamental analysis beyond innovation metrics")
        
        # Adaptive investment strategy based on score distribution
        print(f"\n💡 Adaptive Investment Strategy:")
        
        if max_score >= 10:
            print("   🎯 High Innovation Environment:")
            print("      → Focus on top 2-3 excellent performers")
            print("      → Diversify across different AI sectors within top tier")
            print("      → Monitor for continued innovation leadership")
        elif max_score >= 7:
            print("   � Moderate Innovation Environment:")
            print("      → Build portfolio from excellent + strong performers")
            print("      → 60% in excellent, 40% in strong performers")
            print("      → Monitor watch list for emerging opportunities")
        else:
            print("   🔍 Early-Stage/Emerging Innovation Environment:")
            print("      → Focus on relative leaders (top 25-50% of analyzed companies)")
            print("      → Higher risk/reward - consider smaller position sizes")
            print("      → Emphasize companies with strong tech adoption scores")
            print("      → Look for improving trends in R&D investment")
        
        # Portfolio construction recommendations
        print(f"\n💼 Portfolio Construction (Based on {len(analyses)} companies analyzed):")
        
        if excellent_performers:
            print(f"   🏆 Core Holdings (40-60%): Top {min(3, len(excellent_performers))} excellent performers")
        if good_performers:
            print(f"   🚀 Growth Holdings (25-35%): Select {min(2, len(good_performers))} from strong performers")
        if watch_list and len(watch_list) >= 2:
            print(f"   👀 Speculative Holdings (10-15%): 1-2 watch list companies with specific catalysts")
        
        # Risk-adjusted recommendations
        total_strong = len(excellent_performers) + len(good_performers)
        if total_strong >= 5:
            print(f"   ✅ Good diversification opportunity with {total_strong} quality options")
        elif total_strong >= 3:
            print(f"   ⚖️  Moderate diversification with {total_strong} quality options - consider broader analysis")
        else:
            print(f"   ⚠️  Limited quality options ({total_strong}) - consider expanding company universe")
        
        # Market context and timing
        print(f"\n⏰ Market Context Considerations:")
        if avg_score < 5:
            print("   📊 Scores suggest early innovation cycle or limited data availability")
            print("   💡 Focus on companies showing improving innovation trends")
            print("   🔬 Prioritize those with measurable R&D increases or new product launches")
        else:
            print("   📊 Innovation metrics show mature development in analyzed companies")
            print("   � Compare scores against historical performance and sector peers")
        
        print(f"\n📋 Key Investment Criteria Priority (based on current environment):")
        if max_score <= 5:
            print("   1. Tech Adoption Score (most reliable indicator)")
            print("   2. R&D Investment Trajectory (growth over time)")
            print("   3. New Product Pipeline Visibility")
            print("   4. Strategic Partnerships and Acquisitions")
        else:
            print("   1. Total Innovation Score Ranking")
            print("   2. R&D Investment Percentage")
            print("   3. Patent Portfolio Strength")
            print("   4. Market Position and Competitive Moats")
        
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
