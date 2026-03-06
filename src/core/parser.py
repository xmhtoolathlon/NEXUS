"""Parser module for NEXUS framework."""
import codecs


class DataParser:
    """Parse various data formats."""
    
    def __init__(self, encoding='utf-8'):
        self.encoding = encoding
        
    def parse_text(self, text):
        """
        Parse text data.
        
        Unicode handling fixed - now properly handles BOM and special characters.
        """
        # Handle BOM if present
        if text.startswith(codecs.BOM_UTF8.decode('utf-8')):
            text = text[1:]
        lines = text.split('\n')
        return [line.strip() for line in lines if line.strip()]
        
    def parse_csv(self, content, delimiter=','):
        """Parse CSV formatted content."""
        rows = []
        for line in content.split('\n'):
            if line.strip():
                rows.append(line.split(delimiter))
        return rows
