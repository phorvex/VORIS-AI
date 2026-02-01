import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../services/voris_api_service.dart';

class MediaScreen extends StatefulWidget {
  const MediaScreen({super.key});

  @override
  State<MediaScreen> createState() => _MediaScreenState();
}

class _MediaScreenState extends State<MediaScreen> {
  final TextEditingController _sourceController = TextEditingController();
  bool _isPlaying = false;
  double _volume = 50;
  double _position = 0;

  @override
  void dispose() {
    _sourceController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Media Player'),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            _buildMediaCard(),
            const SizedBox(height: 24),
            _buildPlaybackControls(),
            const SizedBox(height: 24),
            _buildVolumeControl(),
            const SizedBox(height: 24),
            _buildSourceInput(),
            const SizedBox(height: 24),
            _buildQuickAccess(),
          ],
        ),
      ),
    );
  }

  Widget _buildMediaCard() {
    return Card(
      child: Container(
        height: 200,
        decoration: BoxDecoration(
          gradient: LinearGradient(
            begin: Alignment.topLeft,
            end: Alignment.bottomRight,
            colors: [
              Theme.of(context).colorScheme.primaryContainer,
              Theme.of(context).colorScheme.secondaryContainer,
            ],
          ),
          borderRadius: BorderRadius.circular(12),
        ),
        child: Center(
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Icon(
                _isPlaying ? Icons.music_note : Icons.music_off,
                size: 64,
                color: Theme.of(context).colorScheme.onPrimaryContainer,
              ),
              const SizedBox(height: 16),
              Text(
                _isPlaying ? 'Now Playing' : 'No Media',
                style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                      color: Theme.of(context).colorScheme.onPrimaryContainer,
                    ),
              ),
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildPlaybackControls() {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          children: [
            Slider(
              value: _position,
              max: 100,
              onChanged: (value) {
                setState(() => _position = value);
              },
              onChangeEnd: (value) {
                final api = Provider.of<VorisApiService>(context, listen: false);
                api.seekMedia(value);
              },
            ),
            Row(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                IconButton(
                  icon: const Icon(Icons.skip_previous),
                  iconSize: 40,
                  onPressed: () {
                    // Previous track
                  },
                ),
                const SizedBox(width: 16),
                IconButton(
                  icon: Icon(_isPlaying ? Icons.pause_circle : Icons.play_circle),
                  iconSize: 64,
                  onPressed: _togglePlayback,
                ),
                const SizedBox(width: 16),
                IconButton(
                  icon: const Icon(Icons.skip_next),
                  iconSize: 40,
                  onPressed: () {
                    // Next track
                  },
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildVolumeControl() {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              'Volume',
              style: Theme.of(context).textTheme.titleMedium,
            ),
            Row(
              children: [
                const Icon(Icons.volume_down),
                Expanded(
                  child: Slider(
                    value: _volume,
                    max: 100,
                    divisions: 20,
                    label: _volume.round().toString(),
                    onChanged: (value) {
                      setState(() => _volume = value);
                    },
                    onChangeEnd: (value) {
                      final api = Provider.of<VorisApiService>(context, listen: false);
                      api.setVolume(value.round());
                    },
                  ),
                ),
                const Icon(Icons.volume_up),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildSourceInput() {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              'Media Source',
              style: Theme.of(context).textTheme.titleMedium,
            ),
            const SizedBox(height: 12),
            TextField(
              controller: _sourceController,
              decoration: InputDecoration(
                hintText: 'Enter file path or URL',
                border: const OutlineInputBorder(),
                suffixIcon: IconButton(
                  icon: const Icon(Icons.play_arrow),
                  onPressed: _playSource,
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildQuickAccess() {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          'Quick Access',
          style: Theme.of(context).textTheme.titleMedium,
        ),
        const SizedBox(height: 12),
        Wrap(
          spacing: 8,
          runSpacing: 8,
          children: [
            ActionChip(
              avatar: const Icon(Icons.folder),
              label: const Text('Browse Files'),
              onPressed: () {
                // File picker
              },
            ),
            ActionChip(
              avatar: const Icon(Icons.library_music),
              label: const Text('Music Library'),
              onPressed: () {
                // Music library
              },
            ),
            ActionChip(
              avatar: const Icon(Icons.video_library),
              label: const Text('Video Library'),
              onPressed: () {
                // Video library
              },
            ),
          ],
        ),
      ],
    );
  }

  void _togglePlayback() async {
    final api = Provider.of<VorisApiService>(context, listen: false);
    
    if (_isPlaying) {
      await api.pauseMedia();
      setState(() => _isPlaying = false);
    } else {
      if (_sourceController.text.isNotEmpty) {
        final success = await api.playMedia(_sourceController.text);
        setState(() => _isPlaying = success);
      }
    }
  }

  void _playSource() async {
    if (_sourceController.text.isEmpty) return;
    
    final api = Provider.of<VorisApiService>(context, listen: false);
    final success = await api.playMedia(_sourceController.text);
    
    setState(() => _isPlaying = success);
    
    if (mounted) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(success ? 'Playing media' : 'Failed to play media'),
        ),
      );
    }
  }
}
