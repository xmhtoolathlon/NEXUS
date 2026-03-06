"""Parser module for NEXUS framework."""


class DataParser:
    """Parse various data formats."""
    
    def __init__(self, encoding='utf-8'):
        self.encoding = encoding
        
    def parse_text(self, text):
        """
        Parse text data.
        
        # FIXME: Unicode handling breaks on special characters
        # Need to handle BOM and various Unicode escapes
        """
        lines = text.split('\n')
        return [line.strip() for line in lines if line.strip()]
        
    def parse_csv(self, content, delimiter=','):
        """Parse CSV formatted content."""
        rows = []
        for line in content.split('\n'):
            if line.strip():
                rows.append(line.split(delimiter))
        return rows
