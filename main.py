"""
PCAP Certification Toolkit
Demonstrates all PCAP requirements in the simplest possible way.
"""

# Import aliasing - Section 1.1: Import Built-In Modules
import pandas as pd
import sys as sys_module
import platform as plat
import random as rand
import math
import csv

# Import custom class
from founder_focus import FounderFocus


def load_and_clean_data():
    """Exception handling with try/except/else/finally"""
    try:
        # load data
        df = pd.read_csv("data/investments_VC.csv", encoding='iso-8859-1')
        
        # Clean data
        df_clean = df.dropna()
        print(f"Loaded {len(df_clean)} records")
        
    except FileNotFoundError:
        print("File not found")
        raise
    except Exception as e:
        print(f"Error: {e}")
        raise
    else:
        print("Data loaded successfully") 
    finally:
        print("Load operation completed")
    
    return df_clean


def analyze_funding(df):
    """Built-in modules usage with exception handling"""
    try:
        # Get funding data
        funding_col = ' funding_total_usd '  # Column has spaces
        if funding_col in df.columns:
            funding_data = pd.to_numeric(df[funding_col], errors='coerce').dropna()
            
            if len(funding_data) == 0:
                raise ValueError("No valid funding data")
            
            # Use math.fsum for precise calculation
            avg_funding = math.fsum(funding_data) / len(funding_data)
            max_funding = max(funding_data)
            
            print(f"Average funding: ${avg_funding:,.2f}")
            print(f"Max funding: ${max_funding:,.2f}")
            print(f"Companies with funding: {len(funding_data)}")
            
    except ValueError as e:
        print(f"Funding analysis error: {e}")
    except ZeroDivisionError:
        print("Division by zero error")


def get_company_safe(df, index):
    """Graceful CLI function with IndexError handling"""
    result = {'success': False, 'message': '', 'data': None}
    
    try:
        if isinstance(index, str):
            index = int(index)
        
        company = df.iloc[index] # Get company data
        
        result['success'] = True
        result['data'] = {'name': company.get('name', 'Unknown'), 'index': index}
        result['message'] = f"Found company at index {index}"
        
    except IndexError:
        result['message'] = f"Index {index} out of range (0-{len(df)-1})"
    except ValueError:
        result['message'] = f"Invalid index format: {index}"
    except Exception as e:
        result['message'] = f"Error: {e}"
    
    return result


def score_buzzwords(company_name):
    """IF statements for buzzword scoring"""
    buzzwords = ['ai', 'data', 'cloud', 'mobile', 'platform']
    text = company_name.lower()
    score = 0
    
    # Use if statements to tally buzzwords
    if 'ai' in text:
        score += 1
    if 'data' in text:
        score += 1
    if 'cloud' in text:
        score += 1
    if 'mobile' in text:
        score += 1
    if 'platform' in text:
        score += 1
    
    return score


def categorize_funding_stage(funding):
    """IF-ELIF-ELSE logic"""
    # Convert to number
    if isinstance(funding, str):
        try:
            funding = float(funding.replace(',', ''))
        except:
            funding = 0
    
    # Conditional branching
    if funding <= 0:
        return "unfunded"
    elif funding < 1000000:
        return "seed"
    elif funding < 5000000:
        return "series_a"
    else:
        return "late_stage"


def evaluate_startup(name, funding):
    """Combined logical operators and conditionals"""
    buzz_score = score_buzzwords(name)
    stage = categorize_funding_stage(funding)
    
    # Convert funding to number for comparisons
    if isinstance(funding, str):
        try:
            funding = float(funding.replace(',', ''))
        except:
            funding = 0
    
    # Logical operators (and, or)
    if funding > 1000000 and buzz_score >= 2:
        return "BUY"
    elif funding > 0 or buzz_score >= 3:
        return "CONSIDER" 
    else:
        return "PASS"


def analyze_startup_names(df):
    """String methods and slicing"""
    print("\n=== STRING ANALYSIS ===")
    
    if 'name' not in df.columns:
        return
    
    # Sample 10 companies for demo
    companies = df['name'].dropna().head(10)
    
    ai_companies = []
    abbreviations = []
    
    for name in companies:
        # Check for "AI" using .lower() method
        name_lower = name.lower()
        has_ai_lower = 'ai' in name_lower
        
        # Check for "AI" using 'in' operator
        has_ai_direct = 'AI' in name or 'ai' in name
        
        is_ai_related = has_ai_lower or has_ai_direct
        
        # String slicing - first 3 + last 2 characters
        if len(name) >= 5:
            first_3 = name[:3]   # First 3 chars
            last_2 = name[-2:]   # Last 2 chars
            abbrev = first_3 + last_2  # Concatenate
        else:
            abbrev = name[:3].upper()  # Short names
        
        abbreviations.append(abbrev)
        
        if is_ai_related:
            ai_companies.append(name)
        
        print(f"{name} -> {abbrev} {'(AI)' if is_ai_related else ''}")
    
    print(f"\nAI companies found: {len(ai_companies)}")
    print(f"Total analyzed: {len(companies)}")


def filter_ai_companies(df):
    """Filter DataFrame using string logic"""
    print("\n=== AI COMPANY FILTER ===")
    
    # Filter using str.contains() with case=False and na=False
    ai_companies = df[df['name'].str.contains('AI', case=False, na=False)]
    
    # Show count and preview
    print(f"AI companies found: {len(ai_companies)}")
    
    if len(ai_companies) > 0:
        print(f"\nPreview of AI companies:")
        for i in range(min(5, len(ai_companies))):
            name = ai_companies.iloc[i]['name']
            print(f"   {i+1}. {name}")
    else:
        print("No AI companies found in dataset")
    
    return ai_companies


def demonstrate_oop():
    """Demonstrate class instantiation and usage"""
    print("\n=== OOP DEMONSTRATION ===")
    
    # Instantiate class object
    ff = FounderFocus("AcquiCheck")
    
    # Use methods to set attributes
    ff.set_sector("Fintech")
    ff.set_funding(2500000)
    
    # Display object info
    ff.get_info()
    
    # Conditional block using is_acquisition_ready() method
    if ff.is_acquisition_ready():
        print("   ACQUISITION READY")
    else:
        print("   NOT READY FOR ACQUISITION")
    
    # Create another instance with different conditions
    ff2 = FounderFocus("StartupX")
    ff2.set_sector("Gaming")
    ff2.set_funding(300000)
    
    print()
    ff2.get_info()
    
    # Conditional decision logic
    if ff2.is_acquisition_ready():
        print("   ACQUISITION READY")
    else:
        print("   NOT READY FOR ACQUISITION")
    
    # Call summary() method using f-strings
    print("\n--- OBJECT SUMMARIES ---")
    ff.summary()
    ff2.summary()


def evaluate_startup_potential(df):
    """Simple startup evaluation"""
    print("\n=== STARTUP EVALUATION ===")
    
    # Sample 5 companies
    for i in range(5):
        try:
            name = df.iloc[i]['name']
            funding = df.iloc[i][' funding_total_usd ']
            
            buzz_score = score_buzzwords(name)
            stage = categorize_funding_stage(funding)
            recommendation = evaluate_startup(name, funding)
            
            print(f"{name}")
            print(f"   Stage: {stage}")
            print(f"   Buzz: {buzz_score}")
            print(f"   Recommendation: {recommendation}")
            
        except:
            print(f"Error with company {i}")
            continue


def validate_data(df):
    """Raise and assert statements"""
    print("\n=== DATA VALIDATION ===")
    
    # Assert for assumptions
    assert df is not None, "DataFrame cannot be None"
    assert len(df) > 0, "DataFrame cannot be empty"
    
    # Raise for business rules
    if len(df) < 10:
        raise ValueError(f"Dataset too small: {len(df)} rows (minimum: 10)")
    
    if 'name' not in df.columns:
        raise ValueError("Required 'name' column missing")
    
    print(f"Validation passed: {len(df)} rows, {len(df.columns)} columns")


def show_system_info():
    """Built-in modules and aliasing"""
    print(f"\n=== SYSTEM INFO ===")
    print(f"OS: {plat.system()}")
    print(f"Python: {plat.python_version()}")
    print(f"Script: {sys_module.argv[0]}")
    print(f"Random number: {rand.randint(1, 100)}")


def export_to_csv(cli_obj, filename):
    """Export CLI data to CSV using csv module"""
    try:
        # Use csv module to write data
        with open(filename, 'w', newline='') as csvfile:
            # Create CSV writer
            writer = csv.writer(csvfile)
            
            # Write headers
            headers = ['name', 'sector', 'funding', 'is_acquisition_ready']
            writer.writerow(headers)
            
            # Write single row with CLI object values
            row = [
                cli_obj.name,
                cli_obj.sector,
                cli_obj.funding,
                cli_obj.is_acquisition_ready()
            ]
            writer.writerow(row)
            
        print(f"CSV exported to: {filename}")
        return filename
        
    except Exception as e:
        print(f"CSV export failed: {e}")
        return None


def explore_modules():
    """Section 1.1: Explore built-in modules using dir()"""
    print("\n=== SECTION 1.1: MODULE EXPLORATION ===")
    
    # Use dir() to explore module functions
    print("Math module functions (sample):")
    math_functions = [f for f in dir(math) if not f.startswith('_')][:10]
    print(f"   {math_functions}")
    
    print("Random module functions (sample):")
    random_functions = [f for f in dir(rand) if not f.startswith('_')][:10]
    print(f"   {random_functions}")


def analyze_acquisition_data(df):
    """Section 1.2: Use math.fsum() and math.floor() for calculations"""
    print("\n=== SECTION 1.2: ACQUISITION ANALYSIS ===")
    
    try:
        funding_col = ' funding_total_usd '
        if funding_col in df.columns:
            # Filter out missing and zero values
            funding_data = pd.to_numeric(df[funding_col], errors='coerce').dropna()
            funding_data = funding_data[funding_data > 0]  # Remove zeros
            
            if len(funding_data) > 0:
                # Use math.fsum() for precise calculation
                total_funding = math.fsum(funding_data)
                avg_acquisition = total_funding / len(funding_data)
                
                # Use math.floor() for flooring
                floored_avg = math.floor(avg_acquisition)
                
                print(f"Total funding: ${total_funding:,.2f}")
                print(f"Average acquisition: ${avg_acquisition:,.2f}")
                print(f"Floored average: ${floored_avg:,}")
                print(f"Valid funding entries: {len(funding_data)}")
            else:
                print("No valid funding data found")
                
    except Exception as e:
        print(f"Analysis error: {e}")


def simulate_startup_sectors():
    """Section 1.3: Use random.choice() and random.sample()"""
    print("\n=== SECTION 1.3: STARTUP SECTOR SIMULATION ===")
    
    # Available sectors for simulation
    sectors = ["AI/ML", "Fintech", "HealthTech", "EdTech", "CleanTech", 
               "SaaS", "E-commerce", "Blockchain", "IoT", "Cybersecurity"]
    
    # Use random.choice() for single selection
    random_sector = rand.choice(sectors)
    print(f"Random sector idea: {random_sector}")
    
    # Use random.sample() for multiple selections
    sector_combo = rand.sample(sectors, 3)
    print(f"Sector combination: {sector_combo}")
    
    print("Simulating startup brainstorming...")


def run_diagnostics():
    """Section 1.4: Environment diagnostics using platform module"""
    print("\n=== SECTION 1.4: ENVIRONMENT DIAGNOSTICS ===")
    
    # Use platform module for system info
    print(f"Operating System: {plat.system()}")
    print(f"Architecture: {plat.architecture()[0]}")
    print(f"Python Version: {plat.python_version()}")
    print(f"Machine Type: {plat.machine()}")
    print(f"Node Name: {plat.node()}")
    
    # System compatibility check
    if plat.system() in ['Linux', 'Darwin', 'Windows']:
        print("System compatible for CLI operations")
    else:
        print("Unknown system - may need compatibility testing")


def explain_internals():
    """Python internals"""
    print(f"\n=== PYTHON INTERNALS ===")
    print(f"__name__ = {__name__}")
    print("When __name__ == '__main__', script runs directly")
    print("Import aliasing used: sys as sys_module, platform as plat")


def main():
    """Main function - minimal PCAP demonstration"""
    try:
        print("=== PCAP CERTIFICATION DEMO ===")
        
        # SECTION 1: Market Analyzer — CLI Foundations with Modules
        print("\nSECTION 1: CLI FOUNDATIONS WITH MODULES")
        
        # 1.1: Explore built-in modules
        explore_modules()
        
        # 1.4: Run environment diagnostics  
        run_diagnostics()
        
        # 1.3: Simulate startup sectors
        simulate_startup_sectors()
        
        # Load data with exception handling
        df = load_and_clean_data()
        
        # 1.2: Analyze real investment data
        analyze_acquisition_data(df)
        
        # Validate with assert/raise
        validate_data(df)
        
        # 3. Analyze with built-in modules
        analyze_funding(df)
        
        # 4. Test graceful CLI functions
        print("\n=== CLI FUNCTION TESTS ===")
        for test_idx in [0, 5, 99999, "2", "invalid"]:
            result = get_company_safe(df, test_idx)
            print(f"Index {test_idx}: {result['message']}")
        
        # 5. String methods and slicing
        analyze_startup_names(df)
        
        # 6. Filter data using string logic
        filter_ai_companies(df)
        
        # 7. OOP class demonstration
        demonstrate_oop()
        
        # 8. Test CSV export functionality
        print("\n=== CSV EXPORT TEST ===")
        test_founder = FounderFocus("ExportTest Co")
        test_founder.set_sector("AI")
        test_founder.set_funding(1800000)
        
        # Test both TXT and CSV export
        test_founder.export_summary_to_txt("founder_summary.txt")
        export_to_csv(test_founder, "founder_data.csv")
        
        # 9. Startup potential evaluation with logical operators
        evaluate_startup_potential(df)
        
        # 10. System info with aliased modules
        show_system_info()
        
        # 11. Python internals
        explain_internals()
        
    except Exception as e:
        print(f"Main error: {e}")
        sys_module.exit(1)
    else:
        print("\nAll PCAP requirements demonstrated!")
    finally:
        print("Demo completed")


# __name__ check
if __name__ == "__main__":
    main()