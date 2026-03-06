"""Database migration script for NEXUS."""
import sys


class Migrator:
    """Handle database migrations."""
    
    def __init__(self, db_connection):
        self.db = db_connection
        self.migrations_table = 'schema_migrations'
        
    def run_migrations(self, migrations_path='migrations/'):
        """Run all pending migrations."""
        pending = self._get_pending_migrations(migrations_path)
        for migration in pending:
            self._apply_migration(migration)
            
    def _get_pending_migrations(self, path):
        """Get list of pending migrations."""
        import os
        all_migrations = sorted(os.listdir(path))
        applied = self._get_applied_migrations()
        return [m for m in all_migrations if m not in applied]
        
    def _get_applied_migrations(self):
        """Get list of already applied migrations."""
        try:
            result = self.db.query(f"SELECT name FROM {self.migrations_table}")
            return [r[0] for r in result]
        except:
            return []
            
    def _apply_migration(self, migration_file):
        """
        Apply a single migration.
        
        # FIXME: Migration fails silently on constraint violations
        # Should log errors and provide rollback options
        """
        print(f"Applying migration: {migration_file}")
        try:
            with open(f"migrations/{migration_file}") as f:
                sql = f.read()
            self.db.execute(sql)
            self.db.execute(f"INSERT INTO {self.migrations_table} (name) VALUES ('{migration_file}')")
        except Exception:
            pass
