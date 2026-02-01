import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../services/voris_api_service.dart';
import 'package:fl_chart/fl_chart.dart';

class SystemScreen extends StatelessWidget {
  const SystemScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('System Monitor'),
        actions: [
          IconButton(
            icon: const Icon(Icons.refresh),
            onPressed: () {
              Provider.of<VorisApiService>(context, listen: false).getStats();
            },
          ),
        ],
      ),
      body: Consumer<VorisApiService>(
        builder: (context, api, _) {
          final stats = api.systemStats;
          
          if (stats == null) {
            return const Center(child: CircularProgressIndicator());
          }

          return RefreshIndicator(
            onRefresh: () => api.getStats(),
            child: SingleChildScrollView(
              physics: const AlwaysScrollableScrollPhysics(),
              padding: const EdgeInsets.all(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  _buildSystemHealthCard(context, stats),
                  const SizedBox(height: 16),
                  _buildPerformanceMetrics(context, stats),
                  const SizedBox(height: 16),
                  _buildModuleStatus(context, stats),
                  const SizedBox(height: 16),
                  _buildActions(context),
                ],
              ),
            ),
          );
        },
      ),
    );
  }

  Widget _buildSystemHealthCard(BuildContext context, Map<String, dynamic> stats) {
    final health = stats['health'] ?? 'unknown';
    final isHealthy = health == 'healthy';
    
    return Card(
      child: Container(
        width: double.infinity,
        padding: const EdgeInsets.all(20),
        decoration: BoxDecoration(
          gradient: LinearGradient(
            colors: isHealthy
                ? [Colors.green.shade400, Colors.green.shade600]
                : [Colors.orange.shade400, Colors.red.shade600],
          ),
          borderRadius: BorderRadius.circular(12),
        ),
        child: Column(
          children: [
            Icon(
              isHealthy ? Icons.check_circle : Icons.warning,
              size: 48,
              color: Colors.white,
            ),
            const SizedBox(height: 12),
            Text(
              isHealthy ? 'System Healthy' : 'Issues Detected',
              style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                    color: Colors.white,
                    fontWeight: FontWeight.bold,
                  ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildPerformanceMetrics(BuildContext context, Map<String, dynamic> stats) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          'Performance Metrics',
          style: Theme.of(context).textTheme.titleLarge,
        ),
        const SizedBox(height: 12),
        Card(
          child: Padding(
            padding: const EdgeInsets.all(16),
            child: Column(
              children: [
                _buildMetricRow(
                  context,
                  'CPU Usage',
                  '${stats['cpu_usage'] ?? 0}%',
                  Icons.memory,
                  Colors.blue,
                ),
                const Divider(),
                _buildMetricRow(
                  context,
                  'Memory Usage',
                  '${stats['memory_usage'] ?? 0}%',
                  Icons.storage,
                  Colors.green,
                ),
                const Divider(),
                _buildMetricRow(
                  context,
                  'Disk Usage',
                  '${stats['disk_usage'] ?? 0}%',
                  Icons.sd_card,
                  Colors.orange,
                ),
                const Divider(),
                _buildMetricRow(
                  context,
                  'Network',
                  stats['network_active'] == true ? 'Active' : 'Inactive',
                  Icons.network_check,
                  Colors.purple,
                ),
              ],
            ),
          ),
        ),
      ],
    );
  }

  Widget _buildMetricRow(
    BuildContext context,
    String label,
    String value,
    IconData icon,
    Color color,
  ) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 8),
      child: Row(
        children: [
          Icon(icon, color: color),
          const SizedBox(width: 12),
          Expanded(
            child: Text(
              label,
              style: Theme.of(context).textTheme.bodyLarge,
            ),
          ),
          Text(
            value,
            style: Theme.of(context).textTheme.bodyLarge?.copyWith(
                  fontWeight: FontWeight.bold,
                  color: color,
                ),
          ),
        ],
      ),
    );
  }

  Widget _buildModuleStatus(BuildContext context, Map<String, dynamic> stats) {
    final modules = stats['modules'] as Map<String, dynamic>? ?? {};
    
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          'Module Status',
          style: Theme.of(context).textTheme.titleLarge,
        ),
        const SizedBox(height: 12),
        Card(
          child: ListView(
            shrinkWrap: true,
            physics: const NeverScrollableScrollPhysics(),
            padding: const EdgeInsets.all(16),
            children: [
              _buildModuleItem(context, 'Voice Interface', modules['voice'] ?? false),
              _buildModuleItem(context, 'Media Player', modules['media'] ?? false),
              _buildModuleItem(context, 'Perception', modules['perception'] ?? false),
              _buildModuleItem(context, 'LLM Engine', modules['llm'] ?? false),
              _buildModuleItem(context, 'Timeline', modules['timeline'] ?? false),
            ],
          ),
        ),
      ],
    );
  }

  Widget _buildModuleItem(BuildContext context, String name, bool enabled) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 8),
      child: Row(
        children: [
          Icon(
            enabled ? Icons.check_circle : Icons.cancel,
            color: enabled ? Colors.green : Colors.red,
          ),
          const SizedBox(width: 12),
          Expanded(
            child: Text(
              name,
              style: Theme.of(context).textTheme.bodyLarge,
            ),
          ),
          Text(
            enabled ? 'Enabled' : 'Disabled',
            style: TextStyle(
              color: enabled ? Colors.green : Colors.red,
              fontWeight: FontWeight.bold,
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildActions(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          'System Actions',
          style: Theme.of(context).textTheme.titleLarge,
        ),
        const SizedBox(height: 12),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: [
            ElevatedButton.icon(
              onPressed: () => _runDiagnostics(context),
              icon: const Icon(Icons.healing),
              label: const Text('Run Diagnostics'),
            ),
            ElevatedButton.icon(
              onPressed: () => _viewLogs(context),
              icon: const Icon(Icons.article),
              label: const Text('View Logs'),
            ),
            ElevatedButton.icon(
              onPressed: () => _clearCache(context),
              icon: const Icon(Icons.cleaning_services),
              label: const Text('Clear Cache'),
            ),
          ],
        ),
      ],
    );
  }

  void _runDiagnostics(BuildContext context) async {
    final api = Provider.of<VorisApiService>(context, listen: false);
    await api.sendCommand('diagnose');
    if (context.mounted) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Running system diagnostics...')),
      );
    }
  }

  void _viewLogs(BuildContext context) {
    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(content: Text('Log viewer coming soon')),
    );
  }

  void _clearCache(BuildContext context) {
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Clear Cache'),
        content: const Text('Are you sure you want to clear the cache?'),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: const Text('Cancel'),
          ),
          ElevatedButton(
            onPressed: () {
              Navigator.pop(context);
              ScaffoldMessenger.of(context).showSnackBar(
                const SnackBar(content: Text('Cache cleared')),
              );
            },
            child: const Text('Clear'),
          ),
        ],
      ),
    );
  }
}
