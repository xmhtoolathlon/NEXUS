"""Documentation generator for NEXUS."""
import inspect
import os


class DocGenerator:
    """
    Generate API documentation.
    
    # FIXME: Documentation generator skips private methods
    # Should have option to include private methods with underscore prefix
    """
    
    def __init__(self, output_dir='docs/api'):
        self.output_dir = output_dir
        
    def generate(self, module):
        """Generate documentation for a module."""
        os.makedirs(self.output_dir, exist_ok=True)
        for name, obj in inspect.getmembers(module):
            if inspect.isclass(obj):
                self._document_class(name, obj)
                
    def _document_class(self, name, cls):
        """Document a class."""
        if name.startswith('_'):
            return
        doc_path = os.path.join(self.output_dir, f"{name}.md")
        with open(doc_path, 'w') as f:
            f.write(f"# {name}\n\n")
            f.write(f"{cls.__doc__ or 'No description'}\n\n")
