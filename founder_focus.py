class FounderFocus:
    """PCAP: Python class using OOP"""
    
    def __init__(self, name):
        """PCAP: Constructor with name parameter"""
        self.name = name
        self.sector = None
        self.funding = 0
    
    def set_sector(self, sector):
        """PCAP: Method to set sector"""
        self.sector = sector
    
    def set_funding(self, funding):
        """PCAP: Method to set funding"""
        self.funding = funding
    
    def get_info(self):
        """PCAP: Method to display object info"""
        print(f"Company: {self.name}")
        print(f"   Sector: {self.sector}")
        print(f"   Funding: ${self.funding:,}")
    
    def is_acquisition_ready(self):
        """PCAP: Decision logic using object methods"""
        # Check funding threshold (≥ 500,000)
        funding_ok = self.funding >= 500000
        
        # Check sector membership
        target_sectors = ["AI", "Fintech", "SaaS"]
        sector_ok = self.sector in target_sectors
        
        # Return boolean based on both conditions
        return funding_ok and sector_ok
    
    def summary(self):
        """PCAP: Custom method to summarize object's internal state"""
        ready_status = "READY" if self.is_acquisition_ready() else "NOT READY"
        
        # PCAP: Multi-line report using f-strings
        summary_text = f"""
=== FOUNDER FOCUS SUMMARY ===
Company Name: {self.name}
Sector: {self.sector}
Funding: ${self.funding:,}
Acquisition Status: {ready_status}
================================="""
        
        print(summary_text)
        return summary_text
    
    def export_summary_to_txt(self, filename="founder_summary.txt"):
        """PCAP: Write CLI summary data to .txt file"""
        try:
            # PCAP: File writing with context manager
            with open(filename, "w") as file:
                # Get summary text
                summary_text = self.summary()
                
                # Write to file
                file.write(summary_text)
                file.write(f"\n\nExported on: {filename}")
                
            print(f"\nSummary exported to: {filename}")
            return filename
            
        except Exception as e:
            print(f"Export failed: {e}")
            return None