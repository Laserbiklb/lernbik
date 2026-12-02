import 'tts_io.dart' if (dart.library.js_interop) 'tts_web.dart' as impl;

/// German text to speech: the browser's voices on the web, Android TextToSpeech in the app.
abstract final class Tts {
  static Future<void> init() => impl.init();
  static bool get available => impl.available();

  static String _last = '';
  static bool _lastSlow = false;
  static DateTime _lastAt = DateTime(2000);

  /// Speaks at normal speed (what the app says by itself).
  static void say(String text) => _say(text, false);

  /// The learner pressed a speaker button: hearing the same text again right away plays it slowly,
  /// the press after that at normal speed again.
  static void tap(String text) {
    final again = text == _last && !_lastSlow && DateTime.now().difference(_lastAt) < const Duration(seconds: 20);
    _say(text, again);
  }

  static void _say(String text, bool slow) {
    if (text.trim().isEmpty) return;
    _last = text;
    _lastSlow = slow;
    _lastAt = DateTime.now();
    impl.say(text, slow);
  }
}
