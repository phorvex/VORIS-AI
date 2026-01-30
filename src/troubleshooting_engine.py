"""
VORIS - Troubleshooting Engine
Automatic detection, diagnosis, and resolution of system issues.
"""

import logging
import subprocess
import os
import re
import hashlib
from datetime import datetime
from typing import Dict, List, Optional, Any, Tuple
from enum import Enum
import json

logger = logging.getLogger(__name__)


class IssueSeverity(Enum):
    """Severity levels for detected issues."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class IssueType(Enum):
    """Types of issues that can be detected."""
    PACKAGE_CORRUPTED = "package_corrupted"
    PACKAGE_MISSING = "package_missing"
    DEPENDENCY_CONFLICT = "dependency_conflict"
    SERVICE_DOWN = "service_down"
    CONFIG_ERROR = "config_error"
    RESOURCE_EXHAUSTED = "resource_exhausted"
    PERMISSION_ERROR = "permission_error"
    DISK_ERROR = "disk_error"
    NETWORK_ERROR = "network_error"
    UNKNOWN = "unknown"


class Issue:
    """Represents a detected system issue."""
    
    def __init__(
        self,
        issue_type: IssueType,
        severity: IssueSeverity,
        description: str,
        details: Dict[str, Any],
        affected_component: str
    ):
        self.id = self._generate_id()
        self.issue_type = issue_type
        self.severity = severity
        self.description = description
        self.details = details
        self.affected_component = affected_component
        self.detected_at = datetime.now()
        self.resolved = False
        self.resolution_steps = []
    
    def _generate_id(self) -> str:
        """Generate unique issue ID."""
        timestamp = datetime.now().isoformat()
        return hashlib.md5(timestamp.encode()).hexdigest()[:12]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert issue to dictionary."""
        return {
            'id': self.id,
            'type': self.issue_type.value,
            'severity': self.severity.value,
            'description': self.description,
            'details': self.details,
            'affected_component': self.affected_component,
            'detected_at': self.detected_at.isoformat(),
            'resolved': self.resolved,
            'resolution_steps': self.resolution_steps
        }


class TroubleshootingEngine:
    """
    Automatic troubleshooting and repair system.
    Detects, diagnoses, and resolves system issues.
    """
    
    def __init__(self, system_monitor, timeline_manager):
        """
        Initialize troubleshooting engine.
        
        Args:
            system_monitor: SystemMonitor instance
            timeline_manager: TimelineManager instance
        """
        self.system_monitor = system_monitor
        self.timeline_manager = timeline_manager
        self.knowledge_base = KnowledgeBase()
        self.active_issues = []
        self.resolved_issues = []
        
        logger.info("TroubleshootingEngine initialized")
    
    def run_diagnostics(self) -> List[Issue]:
        """
        Run comprehensive system diagnostics.
        
        Returns:
            List of detected issues
        """
        logger.info("Running system diagnostics...")
        issues = []
        
        # Check system resources
        issues.extend(self._check_resource_issues())
        
        # Check for package issues
        issues.extend(self._check_package_issues())
        
        # Check system logs
        issues.extend(self._check_system_logs())
        
        # Check disk health
        issues.extend(self._check_disk_health())
        
        # Update active issues
        self.active_issues = [i for i in issues if not i.resolved]
        
        logger.info(f"Diagnostics complete: found {len(issues)} issues")
        return issues
    
    def _check_resource_issues(self) -> List[Issue]:
        """Check for resource exhaustion issues."""
        issues = []
        status = self.system_monitor.get_status_summary()
        
        # Check CPU
        cpu_usage = status['cpu']['usage_percent']
        if cpu_usage > 95:
            issues.append(Issue(
                issue_type=IssueType.RESOURCE_EXHAUSTED,
                severity=IssueSeverity.HIGH,
                description=f"CPU usage critically high at {cpu_usage:.1f}%",
                details={'cpu_percent': cpu_usage, 'top_processes': status['top_processes']},
                affected_component='cpu'
            ))
        elif cpu_usage > 85:
            issues.append(Issue(
                issue_type=IssueType.RESOURCE_EXHAUSTED,
                severity=IssueSeverity.MEDIUM,
                description=f"CPU usage elevated at {cpu_usage:.1f}%",
                details={'cpu_percent': cpu_usage},
                affected_component='cpu'
            ))
        
        # Check Memory
        mem_usage = status['memory']['used_percent']
        if mem_usage > 95:
            issues.append(Issue(
                issue_type=IssueType.RESOURCE_EXHAUSTED,
                severity=IssueSeverity.CRITICAL,
                description=f"Memory critically low at {mem_usage:.1f}% used",
                details={'memory_percent': mem_usage},
                affected_component='memory'
            ))
        elif mem_usage > 85:
            issues.append(Issue(
                issue_type=IssueType.RESOURCE_EXHAUSTED,
                severity=IssueSeverity.HIGH,
                description=f"Memory usage high at {mem_usage:.1f}%",
                details={'memory_percent': mem_usage},
                affected_component='memory'
            ))
        
        # Check Disk
        for partition in status['disk']['partitions']:
            disk_usage = partition['percent']
            mountpoint = partition['mountpoint']
            if disk_usage > 98:
                issues.append(Issue(
                    issue_type=IssueType.RESOURCE_EXHAUSTED,
                    severity=IssueSeverity.CRITICAL,
                    description=f"Disk {mountpoint} critically full at {disk_usage:.1f}%",
                    details={'partition': partition},
                    affected_component=f'disk_{mountpoint}'
                ))
            elif disk_usage > 90:
                issues.append(Issue(
                    issue_type=IssueType.RESOURCE_EXHAUSTED,
                    severity=IssueSeverity.HIGH,
                    description=f"Disk {mountpoint} nearly full at {disk_usage:.1f}%",
                    details={'partition': partition},
                    affected_component=f'disk_{mountpoint}'
                ))
        
        return issues
    
    def _check_package_issues(self) -> List[Issue]:
        """Check for package-related issues."""
        issues = []
        
        try:
            os_type = self.system_monitor.os_type
            
            if os_type == 'Linux':
                # Check for broken packages (dpkg)
                if self.system_monitor._command_exists('dpkg'):
                    result = subprocess.run(
                        ['dpkg', '--audit'],
                        capture_output=True,
                        text=True,
                        timeout=30
                    )
                    if result.stdout.strip():
                        issues.append(Issue(
                            issue_type=IssueType.PACKAGE_CORRUPTED,
                            severity=IssueSeverity.MEDIUM,
                            description="Broken packages detected",
                            details={'audit_output': result.stdout},
                            affected_component='package_manager'
                        ))
                
                # Check for upgradeable packages with security fixes
                if self.system_monitor._command_exists('apt'):
                    result = subprocess.run(
                        ['apt', 'list', '--upgradable'],
                        capture_output=True,
                        text=True,
                        timeout=30
                    )
                    upgradable_count = len([l for l in result.stdout.split('\n') if '/' in l])
                    if upgradable_count > 20:
                        issues.append(Issue(
                            issue_type=IssueType.PACKAGE_MISSING,
                            severity=IssueSeverity.LOW,
                            description=f"{upgradable_count} packages have updates available",
                            details={'count': upgradable_count},
                            affected_component='package_manager'
                        ))
        
        except Exception as e:
            logger.error(f"Error checking packages: {e}")
        
        return issues
    
    def _check_system_logs(self) -> List[Issue]:
        """Analyze system logs for errors."""
        issues = []
        
        try:
            os_type = self.system_monitor.os_type
            
            if os_type == 'Linux':
                # Check journalctl for recent errors
                if self.system_monitor._command_exists('journalctl'):
                    result = subprocess.run(
                        ['journalctl', '-p', 'err', '-n', '50', '--no-pager'],
                        capture_output=True,
                        text=True,
                        timeout=10
                    )
                    
                    error_lines = [l for l in result.stdout.split('\n') if l.strip()]
                    if len(error_lines) > 10:
                        issues.append(Issue(
                            issue_type=IssueType.UNKNOWN,
                            severity=IssueSeverity.MEDIUM,
                            description=f"High number of system errors detected ({len(error_lines)} in recent logs)",
                            details={'error_count': len(error_lines), 'sample': error_lines[:5]},
                            affected_component='system'
                        ))
        
        except Exception as e:
            logger.error(f"Error checking logs: {e}")
        
        return issues
    
    def _check_disk_health(self) -> List[Issue]:
        """Check disk health using SMART data if available."""
        issues = []
        
        try:
            if self.system_monitor._command_exists('smartctl'):
                # Get list of disks
                result = subprocess.run(
                    ['lsblk', '-d', '-n', '-o', 'NAME,TYPE'],
                    capture_output=True,
                    text=True,
                    timeout=10
                )
                
                for line in result.stdout.split('\n'):
                    if 'disk' in line:
                        disk_name = line.split()[0]
                        disk_path = f'/dev/{disk_name}'
                        
                        # Check SMART status
                        smart_result = subprocess.run(
                            ['sudo', 'smartctl', '-H', disk_path],
                            capture_output=True,
                            text=True,
                            timeout=10
                        )
                        
                        if 'PASSED' not in smart_result.stdout:
                            issues.append(Issue(
                                issue_type=IssueType.DISK_ERROR,
                                severity=IssueSeverity.HIGH,
                                description=f"Disk {disk_name} may be failing",
                                details={'disk': disk_name, 'smart_output': smart_result.stdout},
                                affected_component=f'disk_{disk_name}'
                            ))
        
        except Exception as e:
            logger.debug(f"Could not check disk health: {e}")
        
        return issues
    
    def troubleshoot_issue(self, issue: Issue) -> bool:
        """
        Attempt to troubleshoot and resolve a specific issue.
        
        Args:
            issue: Issue to troubleshoot
        
        Returns:
            True if issue was resolved, False otherwise
        """
        logger.info(f"Troubleshooting issue: {issue.description}")
        
        # Check knowledge base for known solutions
        solution = self.knowledge_base.find_solution(issue)
        
        if solution:
            logger.info(f"Found known solution: {solution['name']}")
            return self._apply_solution(issue, solution)
        
        # Try automatic resolution based on issue type
        if issue.issue_type == IssueType.PACKAGE_CORRUPTED:
            return self._fix_package_issue(issue)
        elif issue.issue_type == IssueType.RESOURCE_EXHAUSTED:
            return self._fix_resource_issue(issue)
        elif issue.issue_type == IssueType.SERVICE_DOWN:
            return self._fix_service_issue(issue)
        elif issue.issue_type == IssueType.CONFIG_ERROR:
            return self._fix_config_issue(issue)
        
        logger.warning(f"No automatic solution available for issue type: {issue.issue_type.value}")
        return False
    
    def _apply_solution(self, issue: Issue, solution: Dict[str, Any]) -> bool:
        """Apply a known solution from the knowledge base."""
        try:
            for step in solution['steps']:
                issue.resolution_steps.append(step['description'])
                
                if step['type'] == 'command':
                    result = subprocess.run(
                        step['command'],
                        shell=True,
                        capture_output=True,
                        text=True,
                        timeout=60
                    )
                    
                    if result.returncode != 0:
                        logger.error(f"Command failed: {step['command']}")
                        return False
                
                elif step['type'] == 'restart':
                    logger.info(f"Restart required: {step['target']}")
            
            issue.resolved = True
            self.resolved_issues.append(issue)
            
            # Update knowledge base success rate
            self.knowledge_base.update_success(solution['id'])
            
            return True
        
        except Exception as e:
            logger.error(f"Error applying solution: {e}")
            return False
    
    def _fix_package_issue(self, issue: Issue) -> bool:
        """Fix package-related issues."""
        logger.info("Attempting package repair...")
        
        try:
            os_type = self.system_monitor.os_type
            
            if os_type == 'Linux':
                if self.system_monitor._command_exists('apt'):
                    # Fix broken packages
                    issue.resolution_steps.append("Running apt --fix-broken install")
                    result = subprocess.run(
                        ['sudo', 'apt', '--fix-broken', 'install', '-y'],
                        capture_output=True,
                        text=True,
                        timeout=300
                    )
                    
                    if result.returncode == 0:
                        issue.resolved = True
                        self.resolved_issues.append(issue)
                        logger.info("Package issue resolved")
                        return True
        
        except Exception as e:
            logger.error(f"Error fixing package issue: {e}")
        
        return False
    
    def _fix_resource_issue(self, issue: Issue) -> bool:
        """Attempt to resolve resource exhaustion issues."""
        logger.info("Attempting resource optimization...")
        
        try:
            if 'memory' in issue.affected_component:
                # Clear caches
                issue.resolution_steps.append("Clearing system caches")
                subprocess.run(
                    ['sync'],
                    timeout=10
                )
                subprocess.run(
                    ['sudo', 'sh', '-c', 'echo 3 > /proc/sys/vm/drop_caches'],
                    timeout=10
                )
                
                logger.info("Memory caches cleared")
                return True
            
            elif 'disk' in issue.affected_component:
                # Suggest cleanup actions
                issue.resolution_steps.append("Disk cleanup recommended")
                logger.info("Disk cleanup needed - manual intervention suggested")
                return False
        
        except Exception as e:
            logger.error(f"Error fixing resource issue: {e}")
        
        return False
    
    def _fix_service_issue(self, issue: Issue) -> bool:
        """Restart failed services."""
        logger.info("Attempting service restart...")
        
        try:
            service_name = issue.details.get('service_name')
            if not service_name:
                return False
            
            issue.resolution_steps.append(f"Restarting service: {service_name}")
            result = subprocess.run(
                ['sudo', 'systemctl', 'restart', service_name],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode == 0:
                issue.resolved = True
                self.resolved_issues.append(issue)
                logger.info(f"Service {service_name} restarted successfully")
                return True
        
        except Exception as e:
            logger.error(f"Error restarting service: {e}")
        
        return False
    
    def _fix_config_issue(self, issue: Issue) -> bool:
        """Fix configuration issues."""
        logger.info("Attempting configuration fix...")
        
        # Configuration fixes are typically application-specific
        # This would require a more sophisticated approach
        
        return False
    
    def auto_troubleshoot(self) -> Dict[str, Any]:
        """
        Run automatic troubleshooting cycle.
        Detects issues and attempts to resolve them.
        
        Returns:
            Summary of troubleshooting results
        """
        logger.info("Starting automatic troubleshooting...")
        
        # Run diagnostics
        issues = self.run_diagnostics()
        
        resolved_count = 0
        unresolved_count = 0
        
        # Attempt to resolve each issue
        for issue in issues:
            if self.troubleshoot_issue(issue):
                resolved_count += 1
            else:
                unresolved_count += 1
        
        result = {
            'timestamp': datetime.now().isoformat(),
            'total_issues': len(issues),
            'resolved': resolved_count,
            'unresolved': unresolved_count,
            'issues': [issue.to_dict() for issue in issues]
        }
        
        logger.info(f"Troubleshooting complete: {resolved_count} resolved, {unresolved_count} unresolved")
        
        return result


class KnowledgeBase:
    """
    Knowledge base of known issues and solutions.
    Stores patterns and fixes that have worked before.
    """
    
    def __init__(self):
        self.solutions = self._load_default_solutions()
        logger.info(f"KnowledgeBase initialized with {len(self.solutions)} solutions")
    
    def _load_default_solutions(self) -> List[Dict[str, Any]]:
        """Load default known solutions."""
        return [
            {
                'id': 'dpkg_broken_packages',
                'pattern': r'broken.*package',
                'issue_type': IssueType.PACKAGE_CORRUPTED,
                'name': 'Fix broken dpkg packages',
                'steps': [
                    {
                        'type': 'command',
                        'command': 'sudo dpkg --configure -a',
                        'description': 'Configure pending packages'
                    },
                    {
                        'type': 'command',
                        'command': 'sudo apt-get install -f',
                        'description': 'Fix broken dependencies'
                    }
                ],
                'success_count': 0,
                'total_attempts': 0
            },
            {
                'id': 'high_memory_usage',
                'pattern': r'memory.*high|memory.*critical',
                'issue_type': IssueType.RESOURCE_EXHAUSTED,
                'name': 'Clear memory caches',
                'steps': [
                    {
                        'type': 'command',
                        'command': 'sync',
                        'description': 'Sync filesystems'
                    },
                    {
                        'type': 'command',
                        'command': 'sudo sh -c "echo 3 > /proc/sys/vm/drop_caches"',
                        'description': 'Drop caches'
                    }
                ],
                'success_count': 0,
                'total_attempts': 0
            },
            {
                'id': 'service_failed',
                'pattern': r'service.*failed|service.*down',
                'issue_type': IssueType.SERVICE_DOWN,
                'name': 'Restart failed service',
                'steps': [
                    {
                        'type': 'restart',
                        'target': 'service',
                        'description': 'Restart the failed service'
                    }
                ],
                'success_count': 0,
                'total_attempts': 0
            }
        ]
    
    def find_solution(self, issue: Issue) -> Optional[Dict[str, Any]]:
        """
        Find a solution for the given issue.
        
        Args:
            issue: Issue to find solution for
        
        Returns:
            Solution dictionary or None
        """
        for solution in self.solutions:
            # Match by issue type
            if solution['issue_type'] == issue.issue_type:
                # Check pattern match
                if re.search(solution['pattern'], issue.description, re.IGNORECASE):
                    solution['total_attempts'] += 1
                    return solution
        
        return None
    
    def update_success(self, solution_id: str):
        """Update success count for a solution."""
        for solution in self.solutions:
            if solution['id'] == solution_id:
                solution['success_count'] += 1
                break
    
    def add_solution(self, solution: Dict[str, Any]):
        """Add a new solution to the knowledge base."""
        self.solutions.append(solution)
        logger.info(f"Added new solution: {solution['name']}")
    
    def get_success_rate(self, solution_id: str) -> float:
        """Get success rate for a solution."""
        for solution in self.solutions:
            if solution['id'] == solution_id:
                if solution['total_attempts'] == 0:
                    return 0.0
                return solution['success_count'] / solution['total_attempts']
        return 0.0


if __name__ == '__main__':
    # Test the troubleshooting engine
    logging.basicConfig(level=logging.INFO)
    
    from system_monitor import SystemMonitor
    
    class MockTimelineManager:
        def add_event(self, *args, **kwargs):
            pass
    
    monitor = SystemMonitor()
    timeline = MockTimelineManager()
    engine = TroubleshootingEngine(monitor, timeline)
    
    print("=== Running Diagnostics ===")
    results = engine.auto_troubleshoot()
    
    print(f"\nFound {results['total_issues']} issues")
    print(f"Resolved: {results['resolved']}")
    print(f"Unresolved: {results['unresolved']}")
    
    for issue in results['issues']:
        print(f"\n[{issue['severity'].upper()}] {issue['description']}")
        if issue['resolution_steps']:
            print("  Resolution steps:")
            for step in issue['resolution_steps']:
                print(f"    - {step}")
