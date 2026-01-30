"""
VORIS - Timeline Manager
Historical tracking and state management system.
"""

import sqlite3
import json
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from pathlib import Path
import os

logger = logging.getLogger(__name__)


class TimelineManager:
    """
    Manages historical timeline of system events and states.
    Provides temporal queries and state restoration capabilities.
    """
    
    def __init__(self, db_path: str = None):
        """
        Initialize timeline manager.
        
        Args:
            db_path: Path to SQLite database file
        """
        if db_path is None:
            db_path = os.path.join(
                os.path.dirname(__file__),
                '../data/voris_timeline.db'
            )
        
        self.db_path = db_path
        self._ensure_db_directory()
        self._init_database()
        
        logger.info(f"TimelineManager initialized with database: {self.db_path}")
    
    def _ensure_db_directory(self):
        """Ensure database directory exists."""
        db_dir = os.path.dirname(self.db_path)
        if db_dir:
            os.makedirs(db_dir, exist_ok=True)
    
    def _init_database(self):
        """Initialize database schema."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Timeline events table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS timeline_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp DATETIME NOT NULL,
                    event_type TEXT NOT NULL,
                    category TEXT NOT NULL,
                    description TEXT NOT NULL,
                    details TEXT,
                    system_state_id TEXT,
                    severity TEXT,
                    user_initiated BOOLEAN DEFAULT 0
                )
            ''')
            
            # System snapshots table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS system_snapshots (
                    id TEXT PRIMARY KEY,
                    timestamp DATETIME NOT NULL,
                    packages TEXT,
                    configurations TEXT,
                    metrics TEXT,
                    disk_usage TEXT,
                    process_list TEXT
                )
            ''')
            
            # Voice commands table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS voice_commands (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp DATETIME NOT NULL,
                    command_text TEXT NOT NULL,
                    intent TEXT,
                    entities TEXT,
                    response TEXT,
                    success BOOLEAN DEFAULT 1,
                    execution_time_ms INTEGER
                )
            ''')
            
            # Calculations table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS calculations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp DATETIME NOT NULL,
                    expression TEXT NOT NULL,
                    result TEXT,
                    calculation_type TEXT,
                    execution_time_ms INTEGER
                )
            ''')
            
            # Troubleshooting history
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS troubleshooting_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp DATETIME NOT NULL,
                    issue_type TEXT NOT NULL,
                    issue_description TEXT NOT NULL,
                    severity TEXT NOT NULL,
                    resolved BOOLEAN DEFAULT 0,
                    resolution_steps TEXT,
                    resolution_time_seconds INTEGER
                )
            ''')
            
            # Create indexes for faster queries
            cursor.execute('''
                CREATE INDEX IF NOT EXISTS idx_events_timestamp 
                ON timeline_events(timestamp)
            ''')
            cursor.execute('''
                CREATE INDEX IF NOT EXISTS idx_events_type 
                ON timeline_events(event_type)
            ''')
            cursor.execute('''
                CREATE INDEX IF NOT EXISTS idx_commands_timestamp 
                ON voice_commands(timestamp)
            ''')
            
            conn.commit()
            logger.debug("Database schema initialized")
    
    def add_event(
        self,
        event_type: str,
        category: str,
        description: str,
        details: Optional[Dict[str, Any]] = None,
        severity: str = 'info',
        user_initiated: bool = False,
        system_state_id: Optional[str] = None
    ) -> int:
        """
        Add an event to the timeline.
        
        Args:
            event_type: Type of event (e.g., 'package_install', 'config_change')
            category: Category (e.g., 'system', 'user', 'troubleshooting')
            description: Human-readable description
            details: Additional details as dictionary
            severity: Event severity ('info', 'warning', 'error', 'critical')
            user_initiated: Whether event was initiated by user
            system_state_id: Reference to system snapshot
        
        Returns:
            Event ID
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO timeline_events 
                (timestamp, event_type, category, description, details, 
                 system_state_id, severity, user_initiated)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                datetime.now().isoformat(),
                event_type,
                category,
                description,
                json.dumps(details) if details else None,
                system_state_id,
                severity,
                user_initiated
            ))
            
            conn.commit()
            event_id = cursor.lastrowid
            
            logger.debug(f"Added event: {event_type} - {description}")
            return event_id
    
    def create_snapshot(
        self,
        packages: List[Dict[str, str]],
        metrics: Dict[str, Any],
        configurations: Optional[Dict[str, Any]] = None,
        disk_usage: Optional[Dict[str, Any]] = None,
        process_list: Optional[List[Dict[str, Any]]] = None
    ) -> str:
        """
        Create a system state snapshot.
        
        Args:
            packages: List of installed packages
            metrics: System metrics (CPU, memory, etc.)
            configurations: System configurations
            disk_usage: Disk usage information
            process_list: Running processes
        
        Returns:
            Snapshot ID
        """
        timestamp = datetime.now()
        snapshot_id = f"snapshot_{timestamp.strftime('%Y%m%d_%H%M%S')}"
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO system_snapshots 
                (id, timestamp, packages, configurations, metrics, disk_usage, process_list)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                snapshot_id,
                timestamp.isoformat(),
                json.dumps(packages),
                json.dumps(configurations) if configurations else None,
                json.dumps(metrics),
                json.dumps(disk_usage) if disk_usage else None,
                json.dumps(process_list) if process_list else None
            ))
            
            conn.commit()
            
            logger.info(f"Created system snapshot: {snapshot_id}")
            return snapshot_id
    
    def get_snapshot(self, snapshot_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve a system snapshot by ID.
        
        Args:
            snapshot_id: Snapshot identifier
        
        Returns:
            Snapshot data or None
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM system_snapshots WHERE id = ?
            ''', (snapshot_id,))
            
            row = cursor.fetchone()
            if row:
                return {
                    'id': row[0],
                    'timestamp': row[1],
                    'packages': json.loads(row[2]) if row[2] else [],
                    'configurations': json.loads(row[3]) if row[3] else {},
                    'metrics': json.loads(row[4]) if row[4] else {},
                    'disk_usage': json.loads(row[5]) if row[5] else {},
                    'process_list': json.loads(row[6]) if row[6] else []
                }
            
            return None
    
    def get_recent_events(
        self,
        limit: int = 100,
        event_type: Optional[str] = None,
        category: Optional[str] = None,
        since: Optional[datetime] = None
    ) -> List[Dict[str, Any]]:
        """
        Get recent timeline events.
        
        Args:
            limit: Maximum number of events to return
            event_type: Filter by event type
            category: Filter by category
            since: Only return events after this time
        
        Returns:
            List of events
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            query = 'SELECT * FROM timeline_events WHERE 1=1'
            params = []
            
            if event_type:
                query += ' AND event_type = ?'
                params.append(event_type)
            
            if category:
                query += ' AND category = ?'
                params.append(category)
            
            if since:
                query += ' AND timestamp >= ?'
                params.append(since.isoformat())
            
            query += ' ORDER BY timestamp DESC LIMIT ?'
            params.append(limit)
            
            cursor.execute(query, params)
            
            events = []
            for row in cursor.fetchall():
                events.append({
                    'id': row[0],
                    'timestamp': row[1],
                    'event_type': row[2],
                    'category': row[3],
                    'description': row[4],
                    'details': json.loads(row[5]) if row[5] else {},
                    'system_state_id': row[6],
                    'severity': row[7],
                    'user_initiated': bool(row[8])
                })
            
            return events
    
    def query_timeline(
        self,
        query: str,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> List[Dict[str, Any]]:
        """
        Natural language-style timeline query.
        
        Args:
            query: Query string (e.g., "what was installed yesterday")
            start_date: Start of time range
            end_date: End of time range
        
        Returns:
            List of matching events
        """
        # Parse query for intent
        query_lower = query.lower()
        
        # Default to last 24 hours if no dates specified
        if not start_date:
            start_date = datetime.now() - timedelta(days=1)
        if not end_date:
            end_date = datetime.now()
        
        # Determine event type based on query
        event_type = None
        if 'install' in query_lower:
            event_type = 'package_install'
        elif 'remove' in query_lower or 'uninstall' in query_lower:
            event_type = 'package_remove'
        elif 'config' in query_lower:
            event_type = 'config_change'
        elif 'error' in query_lower or 'problem' in query_lower:
            event_type = 'error'
        
        # Parse time references
        if 'yesterday' in query_lower:
            start_date = datetime.now() - timedelta(days=1)
            end_date = datetime.now()
        elif 'last week' in query_lower:
            start_date = datetime.now() - timedelta(weeks=1)
            end_date = datetime.now()
        elif 'last month' in query_lower:
            start_date = datetime.now() - timedelta(days=30)
            end_date = datetime.now()
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            query_sql = '''
                SELECT * FROM timeline_events 
                WHERE timestamp BETWEEN ? AND ?
            '''
            params = [start_date.isoformat(), end_date.isoformat()]
            
            if event_type:
                query_sql += ' AND event_type = ?'
                params.append(event_type)
            
            query_sql += ' ORDER BY timestamp DESC'
            
            cursor.execute(query_sql, params)
            
            events = []
            for row in cursor.fetchall():
                events.append({
                    'id': row[0],
                    'timestamp': row[1],
                    'event_type': row[2],
                    'category': row[3],
                    'description': row[4],
                    'details': json.loads(row[5]) if row[5] else {},
                    'system_state_id': row[6],
                    'severity': row[7],
                    'user_initiated': bool(row[8])
                })
            
            return events
    
    def log_voice_command(
        self,
        command_text: str,
        intent: str,
        entities: Dict[str, Any],
        response: str,
        success: bool = True,
        execution_time_ms: int = 0
    ) -> int:
        """
        Log a voice command interaction.
        
        Args:
            command_text: User's spoken command
            intent: Detected intent
            entities: Extracted entities
            response: VORIS's response
            success: Whether command was successful
            execution_time_ms: Execution time in milliseconds
        
        Returns:
            Command ID
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO voice_commands 
                (timestamp, command_text, intent, entities, response, success, execution_time_ms)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                datetime.now().isoformat(),
                command_text,
                intent,
                json.dumps(entities),
                response,
                success,
                execution_time_ms
            ))
            
            conn.commit()
            return cursor.lastrowid
    
    def log_calculation(
        self,
        expression: str,
        result: str,
        calculation_type: str = 'general',
        execution_time_ms: int = 0
    ) -> int:
        """
        Log a calculation.
        
        Args:
            expression: Mathematical expression
            result: Calculation result
            calculation_type: Type of calculation
            execution_time_ms: Execution time in milliseconds
        
        Returns:
            Calculation ID
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO calculations 
                (timestamp, expression, result, calculation_type, execution_time_ms)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                datetime.now().isoformat(),
                expression,
                result,
                calculation_type,
                execution_time_ms
            ))
            
            conn.commit()
            return cursor.lastrowid
    
    def log_troubleshooting(
        self,
        issue_type: str,
        issue_description: str,
        severity: str,
        resolved: bool,
        resolution_steps: List[str],
        resolution_time_seconds: int = 0
    ) -> int:
        """
        Log a troubleshooting event.
        
        Args:
            issue_type: Type of issue
            issue_description: Description of the issue
            severity: Issue severity
            resolved: Whether issue was resolved
            resolution_steps: Steps taken to resolve
            resolution_time_seconds: Time to resolution in seconds
        
        Returns:
            Entry ID
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO troubleshooting_history 
                (timestamp, issue_type, issue_description, severity, 
                 resolved, resolution_steps, resolution_time_seconds)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                datetime.now().isoformat(),
                issue_type,
                issue_description,
                severity,
                resolved,
                json.dumps(resolution_steps),
                resolution_time_seconds
            ))
            
            conn.commit()
            return cursor.lastrowid
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Get timeline statistics.
        
        Returns:
            Dictionary with various statistics
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Count events by type
            cursor.execute('''
                SELECT event_type, COUNT(*) 
                FROM timeline_events 
                GROUP BY event_type
            ''')
            event_counts = dict(cursor.fetchall())
            
            # Count snapshots
            cursor.execute('SELECT COUNT(*) FROM system_snapshots')
            snapshot_count = cursor.fetchone()[0]
            
            # Count voice commands
            cursor.execute('SELECT COUNT(*) FROM voice_commands')
            command_count = cursor.fetchone()[0]
            
            # Count calculations
            cursor.execute('SELECT COUNT(*) FROM calculations')
            calculation_count = cursor.fetchone()[0]
            
            # Troubleshooting stats
            cursor.execute('''
                SELECT 
                    COUNT(*) as total,
                    SUM(CASE WHEN resolved = 1 THEN 1 ELSE 0 END) as resolved
                FROM troubleshooting_history
            ''')
            ts_row = cursor.fetchone()
            troubleshooting_stats = {
                'total': ts_row[0],
                'resolved': ts_row[1],
                'resolution_rate': (ts_row[1] / ts_row[0] * 100) if ts_row[0] > 0 else 0
            }
            
            # Get earliest and latest event
            cursor.execute('''
                SELECT MIN(timestamp), MAX(timestamp) 
                FROM timeline_events
            ''')
            time_range = cursor.fetchone()
            
            return {
                'total_events': sum(event_counts.values()),
                'events_by_type': event_counts,
                'snapshots': snapshot_count,
                'voice_commands': command_count,
                'calculations': calculation_count,
                'troubleshooting': troubleshooting_stats,
                'time_range': {
                    'earliest': time_range[0],
                    'latest': time_range[1]
                }
            }
    
    def compare_snapshots(
        self,
        snapshot_id1: str,
        snapshot_id2: str
    ) -> Dict[str, Any]:
        """
        Compare two system snapshots.
        
        Args:
            snapshot_id1: First snapshot ID
            snapshot_id2: Second snapshot ID
        
        Returns:
            Dictionary with differences
        """
        snap1 = self.get_snapshot(snapshot_id1)
        snap2 = self.get_snapshot(snapshot_id2)
        
        if not snap1 or not snap2:
            return {'error': 'One or both snapshots not found'}
        
        # Compare packages
        packages1 = {p['name']: p['version'] for p in snap1['packages']}
        packages2 = {p['name']: p['version'] for p in snap2['packages']}
        
        added_packages = set(packages2.keys()) - set(packages1.keys())
        removed_packages = set(packages1.keys()) - set(packages2.keys())
        updated_packages = {
            name for name in packages1
            if name in packages2 and packages1[name] != packages2[name]
        }
        
        return {
            'snapshot1': snapshot_id1,
            'snapshot2': snapshot_id2,
            'timestamp1': snap1['timestamp'],
            'timestamp2': snap2['timestamp'],
            'packages': {
                'added': list(added_packages),
                'removed': list(removed_packages),
                'updated': list(updated_packages)
            },
            'metrics_diff': self._calculate_metrics_diff(
                snap1['metrics'],
                snap2['metrics']
            )
        }
    
    def _calculate_metrics_diff(
        self,
        metrics1: Dict[str, Any],
        metrics2: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Calculate difference between two metric snapshots."""
        diff = {}
        
        # Compare numeric metrics
        for key in metrics1:
            if key in metrics2 and isinstance(metrics1[key], (int, float)):
                diff[key] = {
                    'before': metrics1[key],
                    'after': metrics2[key],
                    'change': metrics2[key] - metrics1[key]
                }
        
        return diff
    
    def cleanup_old_data(self, days_to_keep: int = 90):
        """
        Clean up old timeline data.
        
        Args:
            days_to_keep: Number of days of data to retain
        """
        cutoff_date = datetime.now() - timedelta(days=days_to_keep)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Delete old events
            cursor.execute('''
                DELETE FROM timeline_events 
                WHERE timestamp < ?
            ''', (cutoff_date.isoformat(),))
            events_deleted = cursor.rowcount
            
            # Delete old snapshots
            cursor.execute('''
                DELETE FROM system_snapshots 
                WHERE timestamp < ?
            ''', (cutoff_date.isoformat(),))
            snapshots_deleted = cursor.rowcount
            
            # Delete old voice commands
            cursor.execute('''
                DELETE FROM voice_commands 
                WHERE timestamp < ?
            ''', (cutoff_date.isoformat(),))
            commands_deleted = cursor.rowcount
            
            conn.commit()
            
            logger.info(
                f"Cleaned up old data: {events_deleted} events, "
                f"{snapshots_deleted} snapshots, {commands_deleted} commands"
            )
            
            # Vacuum database to reclaim space
            cursor.execute('VACUUM')


if __name__ == '__main__':
    # Test the timeline manager
    logging.basicConfig(level=logging.INFO)
    
    timeline = TimelineManager(':memory:')  # Use in-memory database for testing
    
    print("=== Adding Events ===")
    timeline.add_event(
        event_type='package_install',
        category='system',
        description='Installed vim version 9.0',
        details={'package': 'vim', 'version': '9.0'},
        user_initiated=True
    )
    
    timeline.add_event(
        event_type='system_start',
        category='system',
        description='VORIS system started',
        severity='info'
    )
    
    print("\n=== Creating Snapshot ===")
    snapshot_id = timeline.create_snapshot(
        packages=[
            {'name': 'python3', 'version': '3.9.7'},
            {'name': 'vim', 'version': '9.0'}
        ],
        metrics={'cpu': 25.5, 'memory': 45.2}
    )
    print(f"Created snapshot: {snapshot_id}")
    
    print("\n=== Recent Events ===")
    events = timeline.get_recent_events(limit=10)
    for event in events:
        print(f"[{event['timestamp']}] {event['description']}")
    
    print("\n=== Statistics ===")
    stats = timeline.get_statistics()
    print(json.dumps(stats, indent=2))
