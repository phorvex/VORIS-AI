"""
VORIS - Self-Repair Module
Version control, rollback capabilities, and automatic system repair.
"""

import os
import shutil
import subprocess
import logging
import json
import hashlib
from datetime import datetime
from typing import Dict, List, Optional, Any, Tuple
from pathlib import Path

logger = logging.getLogger(__name__)


class SelfRepair:
    """
    Self-repair and version control system for VORIS.
    Manages code integrity, rollbacks, and automatic updates.
    """
    
    def __init__(self, voris_root: str, backup_dir: Optional[str] = None):
        """
        Initialize self-repair system.
        
        Args:
            voris_root: Root directory of VORIS installation
            backup_dir: Directory for backups (default: voris_root/backups)
        """
        self.voris_root = voris_root
        self.backup_dir = backup_dir or os.path.join(voris_root, 'backups')
        self.checksum_file = os.path.join(voris_root, 'data', 'checksums.json')
        
        # Ensure directories exist
        os.makedirs(self.backup_dir, exist_ok=True)
        os.makedirs(os.path.dirname(self.checksum_file), exist_ok=True)
        
        # Git integration
        self.git_repo = self._init_git_repo()
        
        # File checksums
        self.checksums = self._load_checksums()
        
        logger.info(f"SelfRepair initialized (root: {self.voris_root})")
    
    def _init_git_repo(self) -> bool:
        """Initialize or verify Git repository."""
        git_dir = os.path.join(self.voris_root, '.git')
        
        if not os.path.exists(git_dir):
            logger.info("Initializing Git repository")
            try:
                subprocess.run(
                    ['git', 'init'],
                    cwd=self.voris_root,
                    capture_output=True,
                    timeout=10
                )
                
                # Create .gitignore
                gitignore_path = os.path.join(self.voris_root, '.gitignore')
                if not os.path.exists(gitignore_path):
                    with open(gitignore_path, 'w') as f:
                        f.write("__pycache__/\n")
                        f.write("*.pyc\n")
                        f.write("*.pyo\n")
                        f.write(".Python\n")
                        f.write("data/*.db\n")
                        f.write("backups/\n")
                        f.write("logs/\n")
                        f.write(".venv/\n")
                        f.write("venv/\n")
                
                # Initial commit
                subprocess.run(
                    ['git', 'add', '.'],
                    cwd=self.voris_root,
                    capture_output=True,
                    timeout=10
                )
                subprocess.run(
                    ['git', 'commit', '-m', 'Initial VORIS commit'],
                    cwd=self.voris_root,
                    capture_output=True,
                    timeout=10
                )
                
                logger.info("Git repository initialized")
                return True
            
            except Exception as e:
                logger.error(f"Failed to initialize Git: {e}")
                return False
        
        return True
    
    def _load_checksums(self) -> Dict[str, str]:
        """Load file checksums."""
        if os.path.exists(self.checksum_file):
            try:
                with open(self.checksum_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                logger.error(f"Failed to load checksums: {e}")
        
        return {}
    
    def _save_checksums(self):
        """Save file checksums."""
        try:
            with open(self.checksum_file, 'w') as f:
                json.dump(self.checksums, f, indent=2)
        except Exception as e:
            logger.error(f"Failed to save checksums: {e}")
    
    def _calculate_checksum(self, filepath: str) -> str:
        """Calculate MD5 checksum of a file."""
        try:
            hasher = hashlib.md5()
            with open(filepath, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b''):
                    hasher.update(chunk)
            return hasher.hexdigest()
        except Exception as e:
            logger.error(f"Failed to calculate checksum for {filepath}: {e}")
            return ""
    
    def verify_integrity(self) -> Dict[str, Any]:
        """
        Verify integrity of VORIS files.
        
        Returns:
            Dictionary with verification results
        """
        logger.info("Verifying VORIS integrity...")
        
        results = {
            'verified': True,
            'total_files': 0,
            'corrupted_files': [],
            'missing_files': [],
            'new_files': []
        }
        
        # Get all Python files in src directory
        src_dir = os.path.join(self.voris_root, 'src')
        if not os.path.exists(src_dir):
            logger.warning(f"Source directory not found: {src_dir}")
            return results
        
        current_files = {}
        for root, dirs, files in os.walk(src_dir):
            for file in files:
                if file.endswith('.py'):
                    filepath = os.path.join(root, file)
                    rel_path = os.path.relpath(filepath, self.voris_root)
                    checksum = self._calculate_checksum(filepath)
                    current_files[rel_path] = checksum
                    results['total_files'] += 1
        
        # Compare with stored checksums
        for filepath, checksum in self.checksums.items():
            if filepath not in current_files:
                results['missing_files'].append(filepath)
                results['verified'] = False
            elif current_files[filepath] != checksum:
                results['corrupted_files'].append(filepath)
                results['verified'] = False
        
        # Check for new files
        for filepath in current_files:
            if filepath not in self.checksums:
                results['new_files'].append(filepath)
        
        logger.info(
            f"Integrity check: {results['total_files']} files, "
            f"{len(results['corrupted_files'])} corrupted, "
            f"{len(results['missing_files'])} missing"
        )
        
        return results
    
    def update_checksums(self):
        """Update checksums for all VORIS files."""
        logger.info("Updating checksums...")
        
        src_dir = os.path.join(self.voris_root, 'src')
        if not os.path.exists(src_dir):
            return
        
        self.checksums = {}
        
        for root, dirs, files in os.walk(src_dir):
            for file in files:
                if file.endswith('.py'):
                    filepath = os.path.join(root, file)
                    rel_path = os.path.relpath(filepath, self.voris_root)
                    checksum = self._calculate_checksum(filepath)
                    self.checksums[rel_path] = checksum
        
        self._save_checksums()
        logger.info(f"Updated checksums for {len(self.checksums)} files")
    
    def create_backup(self, description: str = "") -> str:
        """
        Create a backup of current VORIS state.
        
        Args:
            description: Optional description of backup
        
        Returns:
            Backup ID
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_id = f"backup_{timestamp}"
        backup_path = os.path.join(self.backup_dir, backup_id)
        
        logger.info(f"Creating backup: {backup_id}")
        
        try:
            # Create backup directory
            os.makedirs(backup_path, exist_ok=True)
            
            # Copy source files
            src_dir = os.path.join(self.voris_root, 'src')
            if os.path.exists(src_dir):
                shutil.copytree(
                    src_dir,
                    os.path.join(backup_path, 'src'),
                    dirs_exist_ok=True
                )
            
            # Copy configuration files
            config_files = ['config.yaml', 'config.json']
            for config_file in config_files:
                config_path = os.path.join(self.voris_root, config_file)
                if os.path.exists(config_path):
                    shutil.copy2(config_path, backup_path)
            
            # Save backup metadata
            metadata = {
                'backup_id': backup_id,
                'timestamp': datetime.now().isoformat(),
                'description': description,
                'voris_version': self._get_version(),
                'files_backed_up': self._count_files(backup_path)
            }
            
            metadata_path = os.path.join(backup_path, 'backup_metadata.json')
            with open(metadata_path, 'w') as f:
                json.dump(metadata, f, indent=2)
            
            logger.info(f"Backup created: {backup_id} ({metadata['files_backed_up']} files)")
            return backup_id
        
        except Exception as e:
            logger.error(f"Failed to create backup: {e}")
            raise
    
    def list_backups(self) -> List[Dict[str, Any]]:
        """
        List all available backups.
        
        Returns:
            List of backup metadata
        """
        backups = []
        
        if not os.path.exists(self.backup_dir):
            return backups
        
        for backup_name in os.listdir(self.backup_dir):
            backup_path = os.path.join(self.backup_dir, backup_name)
            metadata_path = os.path.join(backup_path, 'backup_metadata.json')
            
            if os.path.isdir(backup_path) and os.path.exists(metadata_path):
                try:
                    with open(metadata_path, 'r') as f:
                        metadata = json.load(f)
                    backups.append(metadata)
                except Exception as e:
                    logger.error(f"Failed to read backup metadata: {e}")
        
        # Sort by timestamp (newest first)
        backups.sort(key=lambda x: x['timestamp'], reverse=True)
        
        return backups
    
    def restore_backup(self, backup_id: str) -> bool:
        """
        Restore from a backup.
        
        Args:
            backup_id: Backup identifier
        
        Returns:
            True if successful
        """
        backup_path = os.path.join(self.backup_dir, backup_id)
        
        if not os.path.exists(backup_path):
            logger.error(f"Backup not found: {backup_id}")
            return False
        
        logger.info(f"Restoring from backup: {backup_id}")
        
        try:
            # Create a safety backup before restoring
            safety_backup = self.create_backup("Pre-restore safety backup")
            logger.info(f"Created safety backup: {safety_backup}")
            
            # Restore source files
            backup_src = os.path.join(backup_path, 'src')
            if os.path.exists(backup_src):
                target_src = os.path.join(self.voris_root, 'src')
                
                # Remove existing files
                if os.path.exists(target_src):
                    shutil.rmtree(target_src)
                
                # Copy backup files
                shutil.copytree(backup_src, target_src)
            
            # Restore configuration files
            for file in os.listdir(backup_path):
                if file.endswith('.yaml') or file.endswith('.json'):
                    if file != 'backup_metadata.json':
                        src_file = os.path.join(backup_path, file)
                        dst_file = os.path.join(self.voris_root, file)
                        shutil.copy2(src_file, dst_file)
            
            # Update checksums
            self.update_checksums()
            
            # Git commit
            self._git_commit(f"Restored from backup: {backup_id}")
            
            logger.info(f"Successfully restored from backup: {backup_id}")
            return True
        
        except Exception as e:
            logger.error(f"Failed to restore backup: {e}")
            return False
    
    def repair_file(self, filepath: str) -> bool:
        """
        Attempt to repair a corrupted file.
        
        Args:
            filepath: Path to file to repair
        
        Returns:
            True if repaired successfully
        """
        logger.info(f"Attempting to repair: {filepath}")
        
        # Try to restore from Git
        if self.git_repo:
            try:
                result = subprocess.run(
                    ['git', 'checkout', 'HEAD', '--', filepath],
                    cwd=self.voris_root,
                    capture_output=True,
                    text=True,
                    timeout=10
                )
                
                if result.returncode == 0:
                    logger.info(f"Repaired file from Git: {filepath}")
                    return True
            except Exception as e:
                logger.error(f"Git repair failed: {e}")
        
        # Try to restore from most recent backup
        backups = self.list_backups()
        for backup in backups:
            backup_path = os.path.join(self.backup_dir, backup['backup_id'])
            backup_file = os.path.join(backup_path, filepath)
            
            if os.path.exists(backup_file):
                try:
                    target_file = os.path.join(self.voris_root, filepath)
                    shutil.copy2(backup_file, target_file)
                    logger.info(f"Repaired file from backup: {filepath}")
                    return True
                except Exception as e:
                    logger.error(f"Backup repair failed: {e}")
        
        logger.warning(f"Could not repair file: {filepath}")
        return False
    
    def auto_repair(self) -> Dict[str, Any]:
        """
        Automatically detect and repair corrupted files.
        
        Returns:
            Repair results
        """
        logger.info("Running automatic repair...")
        
        # Verify integrity
        integrity = self.verify_integrity()
        
        results = {
            'corrupted_repaired': [],
            'corrupted_failed': [],
            'missing_restored': [],
            'missing_failed': []
        }
        
        # Repair corrupted files
        for filepath in integrity['corrupted_files']:
            if self.repair_file(filepath):
                results['corrupted_repaired'].append(filepath)
            else:
                results['corrupted_failed'].append(filepath)
        
        # Restore missing files
        for filepath in integrity['missing_files']:
            if self.repair_file(filepath):
                results['missing_restored'].append(filepath)
            else:
                results['missing_failed'].append(filepath)
        
        total_fixed = len(results['corrupted_repaired']) + len(results['missing_restored'])
        total_failed = len(results['corrupted_failed']) + len(results['missing_failed'])
        
        logger.info(f"Auto-repair complete: {total_fixed} fixed, {total_failed} failed")
        
        return results
    
    def git_commit(self, message: str) -> bool:
        """
        Create a Git commit.
        
        Args:
            message: Commit message
        
        Returns:
            True if successful
        """
        return self._git_commit(message)
    
    def _git_commit(self, message: str) -> bool:
        """Internal Git commit method."""
        if not self.git_repo:
            return False
        
        try:
            # Add all changes
            subprocess.run(
                ['git', 'add', '-A'],
                cwd=self.voris_root,
                capture_output=True,
                timeout=10
            )
            
            # Commit
            result = subprocess.run(
                ['git', 'commit', '-m', message],
                cwd=self.voris_root,
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                logger.info(f"Git commit created: {message}")
                return True
            else:
                logger.debug(f"Git commit status: {result.stdout}")
                return False
        
        except Exception as e:
            logger.error(f"Git commit failed: {e}")
            return False
    
    def git_rollback(self, commit_hash: Optional[str] = None) -> bool:
        """
        Rollback to a previous Git commit.
        
        Args:
            commit_hash: Commit to rollback to (default: previous commit)
        
        Returns:
            True if successful
        """
        if not self.git_repo:
            logger.error("Git repository not available")
            return False
        
        target = commit_hash or "HEAD~1"
        
        logger.info(f"Rolling back to: {target}")
        
        try:
            # Create safety backup
            self.create_backup("Pre-rollback safety backup")
            
            # Reset to commit
            result = subprocess.run(
                ['git', 'reset', '--hard', target],
                cwd=self.voris_root,
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                logger.info("Git rollback successful")
                self.update_checksums()
                return True
            else:
                logger.error(f"Git rollback failed: {result.stderr}")
                return False
        
        except Exception as e:
            logger.error(f"Git rollback error: {e}")
            return False
    
    def get_git_log(self, limit: int = 10) -> List[Dict[str, str]]:
        """
        Get Git commit history.
        
        Args:
            limit: Number of commits to retrieve
        
        Returns:
            List of commit information
        """
        if not self.git_repo:
            return []
        
        try:
            result = subprocess.run(
                ['git', 'log', f'-{limit}', '--pretty=format:%H|%an|%ad|%s'],
                cwd=self.voris_root,
                capture_output=True,
                text=True,
                timeout=10
            )
            
            commits = []
            for line in result.stdout.split('\n'):
                if line:
                    parts = line.split('|')
                    if len(parts) == 4:
                        commits.append({
                            'hash': parts[0],
                            'author': parts[1],
                            'date': parts[2],
                            'message': parts[3]
                        })
            
            return commits
        
        except Exception as e:
            logger.error(f"Failed to get Git log: {e}")
            return []
    
    def _get_version(self) -> str:
        """Get VORIS version."""
        # Try to read from version file or Git tag
        version_file = os.path.join(self.voris_root, 'VERSION')
        if os.path.exists(version_file):
            try:
                with open(version_file, 'r') as f:
                    return f.read().strip()
            except:
                pass
        
        return "1.0.0"
    
    def _count_files(self, directory: str) -> int:
        """Count files in directory recursively."""
        count = 0
        for root, dirs, files in os.walk(directory):
            count += len(files)
        return count


if __name__ == '__main__':
    # Test self-repair module
    logging.basicConfig(level=logging.INFO)
    
    # Use parent directory for testing
    test_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    repair = SelfRepair(test_root)
    
    print("=== Self-Repair Module Test ===\n")
    
    print("1. Verifying integrity...")
    integrity = repair.verify_integrity()
    print(f"   Total files: {integrity['total_files']}")
    print(f"   Corrupted: {len(integrity['corrupted_files'])}")
    print(f"   Missing: {len(integrity['missing_files'])}")
    print(f"   New: {len(integrity['new_files'])}")
    
    print("\n2. Updating checksums...")
    repair.update_checksums()
    
    print("\n3. Listing backups...")
    backups = repair.list_backups()
    print(f"   Found {len(backups)} backups")
    for backup in backups[:3]:
        print(f"   - {backup['backup_id']}: {backup['description']}")
    
    print("\n4. Git commit log...")
    commits = repair.get_git_log(5)
    print(f"   Recent commits: {len(commits)}")
    for commit in commits:
        print(f"   - {commit['hash'][:8]}: {commit['message']}")
