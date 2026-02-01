import 'dart:async';
import 'dart:convert';
import 'package:flutter/foundation.dart';
import 'package:http/http.dart' as http;

class VorisApiService extends ChangeNotifier {
  String baseUrl;
  bool _isConnected = false;
  Map<String, dynamic>? _systemStats;
  Timer? _pollTimer;

  VorisApiService({required this.baseUrl}) {
    _startPolling();
  }

  bool get isConnected => _isConnected;
  Map<String, dynamic>? get systemStats => _systemStats;

  void updateBaseUrl(String newUrl) {
    baseUrl = newUrl;
    notifyListeners();
  }

  void _startPolling() {
    _pollTimer = Timer.periodic(const Duration(seconds: 5), (_) {
      checkHealth();
      getStats();
    });
  }

  @override
  void dispose() {
    _pollTimer?.cancel();
    super.dispose();
  }

  // Health Check
  Future<bool> checkHealth() async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/health'),
      ).timeout(const Duration(seconds: 3));
      
      _isConnected = response.statusCode == 200;
      notifyListeners();
      return _isConnected;
    } catch (e) {
      _isConnected = false;
      notifyListeners();
      return false;
    }
  }

  // Get System Stats
  Future<Map<String, dynamic>?> getStats() async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/stats'),
      ).timeout(const Duration(seconds: 5));
      
      if (response.statusCode == 200) {
        _systemStats = json.decode(response.body);
        notifyListeners();
        return _systemStats;
      }
    } catch (e) {
      debugPrint('Error getting stats: $e');
    }
    return null;
  }

  // Send Command
  Future<Map<String, dynamic>?> sendCommand(String text) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/command'),
        headers: {'Content-Type': 'application/json'},
        body: json.encode({'text': text}),
      ).timeout(const Duration(seconds: 10));
      
      if (response.statusCode == 200) {
        return json.decode(response.body);
      }
    } catch (e) {
      debugPrint('Error sending command: $e');
    }
    return null;
  }

  // Media Controls
  Future<bool> playMedia(String source) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/media/play'),
        headers: {'Content-Type': 'application/json'},
        body: json.encode({'source': source}),
      ).timeout(const Duration(seconds: 5));
      
      return response.statusCode == 200;
    } catch (e) {
      debugPrint('Error playing media: $e');
      return false;
    }
  }

  Future<bool> pauseMedia() async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/media/pause'),
      ).timeout(const Duration(seconds: 3));
      
      return response.statusCode == 200;
    } catch (e) {
      debugPrint('Error pausing media: $e');
      return false;
    }
  }

  Future<bool> stopMedia() async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/media/stop'),
      ).timeout(const Duration(seconds: 3));
      
      return response.statusCode == 200;
    } catch (e) {
      debugPrint('Error stopping media: $e');
      return false;
    }
  }

  Future<bool> seekMedia(double seconds) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/media/seek'),
        headers: {'Content-Type': 'application/json'},
        body: json.encode({'seconds': seconds}),
      ).timeout(const Duration(seconds: 3));
      
      return response.statusCode == 200;
    } catch (e) {
      debugPrint('Error seeking media: $e');
      return false;
    }
  }

  Future<bool> setVolume(int volume) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/media/volume'),
        headers: {'Content-Type': 'application/json'},
        body: json.encode({'volume': volume}),
      ).timeout(const Duration(seconds: 3));
      
      return response.statusCode == 200;
    } catch (e) {
      debugPrint('Error setting volume: $e');
      return false;
    }
  }
}
