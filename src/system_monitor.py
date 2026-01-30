"""
VORIS - System Monitor Module
Monitors system health, performance, and installed packages in real-time.
"""

import psutil
import platform
import subprocess
import json
import time
from datetime import datetime
from typing import Dict, List, Optional, Any
from collections import deque
import threading
import logging

logger = logging.getLogger(__name__)


class SystemMonitor:
    """
    Monitors system resources, processes, and packages.
    Provides real-time metrics and historical data.
    """
    
    def __init__(self, history_size: int = 1000, poll_interval: int = 5):
        """
        Initialize the system monitor.
        
        Args:
            history_size: Number of historical data points to retain
            poll_interval: Seconds between monitoring polls
        """
        self.history_size = history_size
        self.poll_interval = poll_interval
        self.is_monitoring = False
        self.monitor_thread = None
        
        # Historical data storage
        self.cpu_history = deque(maxlen=history_size)
        self.memory_history = deque(maxlen=history_size)
        self.disk_history = deque(maxlen=history_size)
        self.network_history = deque(maxlen=history_size)
        
        # System information
        self.os_type = platform.system()
        self.os_version = platform.version()
        self.hostname = platform.node()
        self.architecture = platform.machine()
        
        # Alert thresholds
        self.thresholds = {
            'cpu': 85.0,
            'memory': 90.0,
            'disk': 95.0
        }
        
        logger.info(f"SystemMonitor initialized for {self.os_type} {self.os_version}")
    
    def get_system_info(self) -> Dict[str, Any]:
        """Get comprehensive system information."""
        return {
            'os': self.os_type,
            'os_version': self.os_version,
            'hostname': self.hostname,
            'architecture': self.architecture,
            'cpu_count': psutil.cpu_count(logical=False),
            'cpu_threads': psutil.cpu_count(logical=True),
            'total_memory': self.format_bytes(psutil.virtual_memory().total),
            'boot_time': datetime.fromtimestamp(psutil.boot_time()).isoformat()
        }
    
    def get_cpu_metrics(self) -> Dict[str, Any]:
        """Get current CPU metrics."""
        cpu_percent = psutil.cpu_percent(interval=1, percpu=False)
        cpu_freq = psutil.cpu_freq()
        
        metrics = {
            'timestamp': datetime.now().isoformat(),
            'usage_percent': cpu_percent,
            'per_core': psutil.cpu_percent(interval=1, percpu=True),
            'frequency_mhz': cpu_freq.current if cpu_freq else None,
            'load_average': psutil.getloadavg() if hasattr(psutil, 'getloadavg') else None
        }
        
        self.cpu_history.append(metrics)
        return metrics
    
    def get_memory_metrics(self) -> Dict[str, Any]:
        """Get current memory metrics."""
        mem = psutil.virtual_memory()
        swap = psutil.swap_memory()
        
        metrics = {
            'timestamp': datetime.now().isoformat(),
            'total': mem.total,
            'available': mem.available,
            'used': mem.used,
            'used_percent': mem.percent,
            'swap_total': swap.total,
            'swap_used': swap.used,
            'swap_percent': swap.percent
        }
        
        self.memory_history.append(metrics)
        return metrics
    
    def get_disk_metrics(self) -> Dict[str, Any]:
        """Get current disk metrics for all mounted partitions."""
        partitions = psutil.disk_partitions()
        disk_info = []
        
        for partition in partitions:
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                disk_info.append({
                    'device': partition.device,
                    'mountpoint': partition.mountpoint,
                    'fstype': partition.fstype,
                    'total': usage.total,
                    'used': usage.used,
                    'free': usage.free,
                    'percent': usage.percent
                })
            except PermissionError:
                continue
        
        metrics = {
            'timestamp': datetime.now().isoformat(),
            'partitions': disk_info
        }
        
        self.disk_history.append(metrics)
        return metrics
    
    def get_network_metrics(self) -> Dict[str, Any]:
        """Get current network metrics."""
        net_io = psutil.net_io_counters()
        connections = len(psutil.net_connections())
        
        metrics = {
            'timestamp': datetime.now().isoformat(),
            'bytes_sent': net_io.bytes_sent,
            'bytes_recv': net_io.bytes_recv,
            'packets_sent': net_io.packets_sent,
            'packets_recv': net_io.packets_recv,
            'errors_in': net_io.errin,
            'errors_out': net_io.errout,
            'active_connections': connections
        }
        
        self.network_history.append(metrics)
        return metrics
    
    def get_process_list(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Get list of running processes sorted by resource usage.
        
        Args:
            limit: Maximum number of processes to return
        """
        processes = []
        
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent', 'status']):
            try:
                processes.append({
                    'pid': proc.info['pid'],
                    'name': proc.info['name'],
                    'cpu_percent': proc.info['cpu_percent'],
                    'memory_percent': proc.info['memory_percent'],
                    'status': proc.info['status']
                })
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        
        # Sort by CPU usage
        processes.sort(key=lambda x: x['cpu_percent'] or 0, reverse=True)
        return processes[:limit]
    
    def get_installed_packages(self) -> List[Dict[str, str]]:
        """
        Get list of installed packages based on the operating system.
        """
        packages = []
        
        try:
            if self.os_type == 'Linux':
                # Try different package managers
                if self._command_exists('dpkg'):
                    packages = self._get_dpkg_packages()
                elif self._command_exists('rpm'):
                    packages = self._get_rpm_packages()
                elif self._command_exists('pacman'):
                    packages = self._get_pacman_packages()
            elif self.os_type == 'Darwin':  # macOS
                if self._command_exists('brew'):
                    packages = self._get_brew_packages()
            elif self.os_type == 'Windows':
                packages = self._get_windows_packages()
            
            logger.info(f"Found {len(packages)} installed packages")
        except Exception as e:
            logger.error(f"Error retrieving packages: {e}")
        
        return packages
    
    def _get_dpkg_packages(self) -> List[Dict[str, str]]:
        """Get packages from dpkg (Debian/Ubuntu)."""
        result = subprocess.run(
            ['dpkg', '-l'],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        packages = []
        for line in result.stdout.split('\n'):
            if line.startswith('ii'):
                parts = line.split()
                if len(parts) >= 3:
                    packages.append({
                        'name': parts[1],
                        'version': parts[2],
                        'manager': 'dpkg'
                    })
        
        return packages
    
    def _get_rpm_packages(self) -> List[Dict[str, str]]:
        """Get packages from rpm (RedHat/Fedora/CentOS)."""
        result = subprocess.run(
            ['rpm', '-qa', '--queryformat', '%{NAME} %{VERSION}\n'],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        packages = []
        for line in result.stdout.split('\n'):
            if line.strip():
                parts = line.split()
                if len(parts) >= 2:
                    packages.append({
                        'name': parts[0],
                        'version': parts[1],
                        'manager': 'rpm'
                    })
        
        return packages
    
    def _get_pacman_packages(self) -> List[Dict[str, str]]:
        """Get packages from pacman (Arch Linux)."""
        result = subprocess.run(
            ['pacman', '-Q'],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        packages = []
        for line in result.stdout.split('\n'):
            if line.strip():
                parts = line.split()
                if len(parts) >= 2:
                    packages.append({
                        'name': parts[0],
                        'version': parts[1],
                        'manager': 'pacman'
                    })
        
        return packages
    
    def _get_brew_packages(self) -> List[Dict[str, str]]:
        """Get packages from Homebrew (macOS)."""
        result = subprocess.run(
            ['brew', 'list', '--versions'],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        packages = []
        for line in result.stdout.split('\n'):
            if line.strip():
                parts = line.split()
                if len(parts) >= 2:
                    packages.append({
                        'name': parts[0],
                        'version': ' '.join(parts[1:]),
                        'manager': 'brew'
                    })
        
        return packages
    
    def _get_windows_packages(self) -> List[Dict[str, str]]:
        """Get packages from Windows (using wmic)."""
        try:
            result = subprocess.run(
                ['wmic', 'product', 'get', 'name,version'],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            packages = []
            lines = result.stdout.split('\n')[1:]  # Skip header
            for line in lines:
                if line.strip():
                    parts = line.rsplit(None, 1)  # Split on last whitespace
                    if len(parts) == 2:
                        packages.append({
                            'name': parts[0].strip(),
                            'version': parts[1].strip(),
                            'manager': 'wmic'
                        })
            
            return packages
        except FileNotFoundError:
            return []
    
    def _command_exists(self, command: str) -> bool:
        """Check if a command exists on the system."""
        try:
            subprocess.run(
                ['which' if self.os_type != 'Windows' else 'where', command],
                capture_output=True,
                timeout=5
            )
            return True
        except:
            return False
    
    def check_alerts(self) -> List[Dict[str, Any]]:
        """
        Check if any metrics exceed alert thresholds.
        
        Returns:
            List of alerts with severity and details
        """
        alerts = []
        
        # Check CPU
        if self.cpu_history:
            current_cpu = self.cpu_history[-1]['usage_percent']
            if current_cpu > self.thresholds['cpu']:
                alerts.append({
                    'type': 'cpu',
                    'severity': 'warning' if current_cpu < 95 else 'critical',
                    'message': f"CPU usage at {current_cpu:.1f}%",
                    'value': current_cpu,
                    'threshold': self.thresholds['cpu']
                })
        
        # Check Memory
        if self.memory_history:
            current_mem = self.memory_history[-1]['used_percent']
            if current_mem > self.thresholds['memory']:
                alerts.append({
                    'type': 'memory',
                    'severity': 'warning' if current_mem < 95 else 'critical',
                    'message': f"Memory usage at {current_mem:.1f}%",
                    'value': current_mem,
                    'threshold': self.thresholds['memory']
                })
        
        # Check Disk
        if self.disk_history:
            for partition in self.disk_history[-1]['partitions']:
                if partition['percent'] > self.thresholds['disk']:
                    alerts.append({
                        'type': 'disk',
                        'severity': 'warning' if partition['percent'] < 98 else 'critical',
                        'message': f"Disk {partition['mountpoint']} at {partition['percent']:.1f}%",
                        'value': partition['percent'],
                        'threshold': self.thresholds['disk']
                    })
        
        return alerts
    
    def start_monitoring(self):
        """Start continuous background monitoring."""
        if self.is_monitoring:
            logger.warning("Monitoring already active")
            return
        
        self.is_monitoring = True
        self.monitor_thread = threading.Thread(target=self._monitoring_loop, daemon=True)
        self.monitor_thread.start()
        logger.info("Background monitoring started")
    
    def stop_monitoring(self):
        """Stop background monitoring."""
        self.is_monitoring = False
        if self.monitor_thread:
            self.monitor_thread.join(timeout=self.poll_interval + 1)
        logger.info("Background monitoring stopped")
    
    def _monitoring_loop(self):
        """Internal monitoring loop."""
        while self.is_monitoring:
            try:
                self.get_cpu_metrics()
                self.get_memory_metrics()
                self.get_disk_metrics()
                self.get_network_metrics()
                
                # Check for alerts
                alerts = self.check_alerts()
                if alerts:
                    for alert in alerts:
                        logger.warning(f"Alert: {alert['message']}")
                
            except Exception as e:
                logger.error(f"Error in monitoring loop: {e}")
            
            time.sleep(self.poll_interval)
    
    def get_status_summary(self) -> Dict[str, Any]:
        """Get a complete status summary of the system."""
        return {
            'timestamp': datetime.now().isoformat(),
            'system_info': self.get_system_info(),
            'cpu': self.get_cpu_metrics(),
            'memory': self.get_memory_metrics(),
            'disk': self.get_disk_metrics(),
            'network': self.get_network_metrics(),
            'top_processes': self.get_process_list(5),
            'alerts': self.check_alerts()
        }
    
    @staticmethod
    def format_bytes(bytes_value: int) -> str:
        """Convert bytes to human-readable format."""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if bytes_value < 1024.0:
                return f"{bytes_value:.2f} {unit}"
            bytes_value /= 1024.0
        return f"{bytes_value:.2f} PB"
    
    def predict_disk_usage(self, days_ahead: int = 30) -> Dict[str, Any]:
        """
        Predict future disk usage based on historical trends.
        
        Args:
            days_ahead: Number of days to predict
        
        Returns:
            Prediction for each partition
        """
        if len(self.disk_history) < 10:
            return {'error': 'Insufficient historical data for prediction'}
        
        predictions = {}
        
        # Get the latest disk data
        latest_data = self.disk_history[-1]
        
        for partition in latest_data['partitions']:
            mountpoint = partition['mountpoint']
            
            # Simple linear regression on recent data
            recent_usage = []
            for entry in list(self.disk_history)[-100:]:  # Last 100 data points
                for p in entry['partitions']:
                    if p['mountpoint'] == mountpoint:
                        recent_usage.append(p['percent'])
                        break
            
            if len(recent_usage) >= 10:
                # Calculate trend
                avg_change = (recent_usage[-1] - recent_usage[0]) / len(recent_usage)
                days_per_datapoint = self.poll_interval / 86400  # Convert seconds to days
                future_usage = partition['percent'] + (avg_change * days_ahead / days_per_datapoint)
                
                predictions[mountpoint] = {
                    'current_percent': partition['percent'],
                    'predicted_percent': min(100, max(0, future_usage)),
                    'trend': 'increasing' if avg_change > 0 else 'decreasing',
                    'days_until_full': None
                }
                
                # Calculate days until full (if increasing)
                if avg_change > 0 and future_usage < 100:
                    space_remaining = 100 - partition['percent']
                    days_until_full = (space_remaining / avg_change) * days_per_datapoint
                    predictions[mountpoint]['days_until_full'] = int(days_until_full)
        
        return predictions


if __name__ == '__main__':
    # Test the system monitor
    logging.basicConfig(level=logging.INFO)
    
    monitor = SystemMonitor(poll_interval=2)
    
    print("=== System Information ===")
    print(json.dumps(monitor.get_system_info(), indent=2))
    
    print("\n=== Status Summary ===")
    status = monitor.get_status_summary()
    print(f"CPU: {status['cpu']['usage_percent']:.1f}%")
    print(f"Memory: {status['memory']['used_percent']:.1f}%")
    
    print("\n=== Top Processes ===")
    for proc in status['top_processes']:
        print(f"{proc['name']} (PID {proc['pid']}): CPU {proc['cpu_percent']:.1f}%")
    
    print("\n=== Starting monitoring for 10 seconds ===")
    monitor.start_monitoring()
    time.sleep(10)
    monitor.stop_monitoring()
    
    print(f"\nCollected {len(monitor.cpu_history)} monitoring samples")
