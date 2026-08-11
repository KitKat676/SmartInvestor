#!/usr/bin/env python3
"""
Company List Management Utility
Helps manage the company_list.json file for the AI Innovation Analyzer.
"""

import json
import os
from datetime import datetime
from pathlib import Path

def load_company_list(json_file="company_list.json"):
    """Load the company list from JSON file."""
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"❌ Error: {json_file} not found")
        return None
    except json.JSONDecodeError as e:
        print(f"❌ Error: Invalid JSON format: {str(e)}")
        return None

def save_company_list(data, json_file="company_list.json", backup=True):
    """Save the company list to JSON file with optional backup."""
    if backup and os.path.exists(json_file):
        backup_name = f"{json_file}.backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        os.rename(json_file, backup_name)
        print(f"📄 Created backup: {backup_name}")
    
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"✅ Saved company list to {json_file}")

def add_company(symbol, name, category, company_type, json_file="company_list.json"):
    """Add a new company to the list."""
    data = load_company_list(json_file)
    if data is None:
        return False
    
    # Check if company already exists
    for company in data['ai_companies']:
        if company['symbol'] == symbol:
            print(f"❌ Company {symbol} already exists")
            return False
    
    # Add new company
    new_company = {
        "symbol": symbol,
        "name": name,
        "category": category,
        "type": company_type
    }
    
    data['ai_companies'].append(new_company)
    data['metadata']['total_companies'] = len(data['ai_companies'])
    data['metadata']['last_updated'] = datetime.now().strftime('%Y-%m-%d')
    
    save_company_list(data, json_file)
    print(f"✅ Added {name} ({symbol}) to the company list")
    return True

def remove_company(symbol, json_file="company_list.json"):
    """Remove a company from the list."""
    data = load_company_list(json_file)
    if data is None:
        return False
    
    # Find and remove company
    original_count = len(data['ai_companies'])
    data['ai_companies'] = [c for c in data['ai_companies'] if c['symbol'] != symbol]
    
    if len(data['ai_companies']) == original_count:
        print(f"❌ Company {symbol} not found")
        return False
    
    data['metadata']['total_companies'] = len(data['ai_companies'])
    data['metadata']['last_updated'] = datetime.now().strftime('%Y-%m-%d')
    
    save_company_list(data, json_file)
    print(f"✅ Removed {symbol} from the company list")
    return True

def list_companies(company_type=None, json_file="company_list.json"):
    """List all companies or companies of a specific type."""
    data = load_company_list(json_file)
    if data is None:
        return
    
    companies = data['ai_companies']
    if company_type:
        companies = [c for c in companies if c.get('type') == company_type]
        print(f"\n📊 {company_type} Companies ({len(companies)}):")
    else:
        print(f"\n📊 All AI Companies ({len(companies)}):")
    
    print("=" * 80)
    print(f"{'Symbol':<8} {'Name':<35} {'Category':<20} {'Type':<12}")
    print("-" * 80)
    
    for company in sorted(companies, key=lambda x: x['symbol']):
        print(f"{company['symbol']:<8} {company['name'][:34]:<35} {company['category'][:19]:<20} {company['type']:<12}")

def show_statistics(json_file="company_list.json"):
    """Show statistics about the company list."""
    data = load_company_list(json_file)
    if data is None:
        return
    
    companies = data['ai_companies']
    metadata = data.get('metadata', {})
    
    print(f"\n📈 Company List Statistics:")
    print("=" * 40)
    print(f"Total Companies: {len(companies)}")
    print(f"Last Updated: {metadata.get('last_updated', 'Unknown')}")
    
    # Count by type
    type_counts = {}
    for company in companies:
        comp_type = company.get('type', 'Unknown')
        type_counts[comp_type] = type_counts.get(comp_type, 0) + 1
    
    print(f"\nBy Company Type:")
    for comp_type, count in sorted(type_counts.items()):
        print(f"  {comp_type}: {count}")
    
    # Count by category
    category_counts = {}
    for company in companies:
        category = company.get('category', 'Unknown')
        category_counts[category] = category_counts.get(category, 0) + 1
    
    print(f"\nBy Category (Top 10):")
    sorted_categories = sorted(category_counts.items(), key=lambda x: x[1], reverse=True)
    for category, count in sorted_categories[:10]:
        print(f"  {category}: {count}")

def validate_company_list(json_file="company_list.json"):
    """Validate the company list for consistency and completeness."""
    data = load_company_list(json_file)
    if data is None:
        return False
    
    companies = data['ai_companies']
    issues = []
    
    # Check for required fields
    required_fields = ['symbol', 'name', 'category', 'type']
    for i, company in enumerate(companies):
        for field in required_fields:
            if field not in company or not company[field]:
                issues.append(f"Company {i+1}: Missing or empty '{field}'")
    
    # Check for duplicate symbols
    symbols = [c['symbol'] for c in companies]
    duplicates = [s for s in set(symbols) if symbols.count(s) > 1]
    for symbol in duplicates:
        issues.append(f"Duplicate symbol: {symbol}")
    
    # Check metadata consistency
    metadata = data.get('metadata', {})
    if metadata.get('total_companies') != len(companies):
        issues.append(f"Metadata total_companies ({metadata.get('total_companies')}) doesn't match actual count ({len(companies)})")
    
    if issues:
        print(f"❌ Found {len(issues)} validation issues:")
        for issue in issues:
            print(f"   • {issue}")
        return False
    else:
        print("✅ Company list validation passed!")
        return True

def main():
    """Main CLI interface."""
    import sys
    
    if len(sys.argv) < 2:
        print("AI Innovation Analyzer - Company List Manager")
        print("=" * 50)
        print("Usage: python manage_companies.py <command> [args...]")
        print("\nCommands:")
        print("  list [type]           - List all companies or companies of specific type")
        print("  add <symbol> <name> <category> <type>  - Add a new company")
        print("  remove <symbol>       - Remove a company")
        print("  stats                 - Show statistics")
        print("  validate              - Validate company list")
        print("\nExamples:")
        print("  python manage_companies.py list")
        print("  python manage_companies.py list 'Large Cap'")
        print("  python manage_companies.py add NVAI 'NVIDIA AI Corp' 'AI Hardware' 'Large Cap'")
        print("  python manage_companies.py remove NVAI")
        print("  python manage_companies.py stats")
        print("  python manage_companies.py validate")
        return
    
    command = sys.argv[1].lower()
    
    if command == "list":
        company_type = sys.argv[2] if len(sys.argv) > 2 else None
        list_companies(company_type)
    
    elif command == "add":
        if len(sys.argv) != 6:
            print("❌ Usage: python manage_companies.py add <symbol> <name> <category> <type>")
            return
        add_company(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
    
    elif command == "remove":
        if len(sys.argv) != 3:
            print("❌ Usage: python manage_companies.py remove <symbol>")
            return
        remove_company(sys.argv[2])
    
    elif command == "stats":
        show_statistics()
    
    elif command == "validate":
        validate_company_list()
    
    else:
        print(f"❌ Unknown command: {command}")

if __name__ == "__main__":
    main()
