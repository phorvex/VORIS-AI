import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

class SettingsService extends ChangeNotifier {
  static const String _keyServerUrl = 'server_url';
  static const String _keyDarkMode = 'dark_mode';
  static const String _keyVoiceEnabled = 'voice_enabled';
  static const String _keyNotifications = 'notifications_enabled';
  
  String _serverUrl = 'http://localhost:8080';
  bool _darkMode = true;
  bool _voiceEnabled = true;
  bool _notificationsEnabled = true;
  
  String get serverUrl => _serverUrl;
  bool get darkMode => _darkMode;
  bool get voiceEnabled => _voiceEnabled;
  bool get notificationsEnabled => _notificationsEnabled;

  Future<void> loadSettings() async {
    try {
      final prefs = await SharedPreferences.getInstance();
      _serverUrl = prefs.getString(_keyServerUrl) ?? _serverUrl;
      _darkMode = prefs.getBool(_keyDarkMode) ?? _darkMode;
      _voiceEnabled = prefs.getBool(_keyVoiceEnabled) ?? _voiceEnabled;
      _notificationsEnabled = prefs.getBool(_keyNotifications) ?? _notificationsEnabled;
      notifyListeners();
    } catch (e) {
      debugPrint('Error loading settings: $e');
    }
  }

  Future<void> setServerUrl(String url) async {
    _serverUrl = url;
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString(_keyServerUrl, url);
    notifyListeners();
  }

  Future<void> setDarkMode(bool enabled) async {
    _darkMode = enabled;
    final prefs = await SharedPreferences.getInstance();
    await prefs.setBool(_keyDarkMode, enabled);
    notifyListeners();
  }

  Future<void> setVoiceEnabled(bool enabled) async {
    _voiceEnabled = enabled;
    final prefs = await SharedPreferences.getInstance();
    await prefs.setBool(_keyVoiceEnabled, enabled);
    notifyListeners();
  }

  Future<void> setNotificationsEnabled(bool enabled) async {
    _notificationsEnabled = enabled;
    final prefs = await SharedPreferences.getInstance();
    await prefs.setBool(_keyNotifications, enabled);
    notifyListeners();
  }
}
