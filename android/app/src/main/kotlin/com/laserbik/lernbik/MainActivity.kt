package com.laserbik.lernbik

import android.content.Intent
import android.speech.tts.TextToSpeech
import io.flutter.embedding.android.FlutterActivity
import io.flutter.embedding.engine.FlutterEngine
import io.flutter.plugin.common.MethodChannel
import java.util.Locale

/** German text to speech for the word games (channel "lernbik/tts") and Google Translate ("lernbik/translate"). */
class MainActivity : FlutterActivity() {
    private var tts: TextToSpeech? = null
    private var ready = false

    override fun configureFlutterEngine(flutterEngine: FlutterEngine) {
        super.configureFlutterEngine(flutterEngine)
        MethodChannel(flutterEngine.dartExecutor.binaryMessenger, "lernbik/tts").setMethodCallHandler { call, result ->
            when (call.method) {
                "init" -> {
                    if (tts != null) {
                        result.success(ready)
                        return@setMethodCallHandler
                    }
                    var answered = false
                    tts = TextToSpeech(this) { status ->
                        if (status == TextToSpeech.SUCCESS) {
                            val r = tts?.setLanguage(Locale.GERMANY) ?: TextToSpeech.LANG_NOT_SUPPORTED
                            ready = r != TextToSpeech.LANG_MISSING_DATA && r != TextToSpeech.LANG_NOT_SUPPORTED
                            tts?.setSpeechRate(0.95f)
                        }
                        if (!answered) {
                            answered = true
                            result.success(ready)
                        }
                    }
                }
                "say" -> {
                    val text = call.argument<String>("text") ?: ""
                    val slow = call.argument<Boolean>("slow") ?: false
                    if (ready && text.isNotBlank()) {
                        tts?.setSpeechRate(if (slow) 0.55f else 0.95f)
                        tts?.speak(text, TextToSpeech.QUEUE_FLUSH, null, "lb")
                    }
                    result.success(null)
                }
                else -> result.notImplemented()
            }
        }
        MethodChannel(flutterEngine.dartExecutor.binaryMessenger, "lernbik/translate").setMethodCallHandler { call, result ->
            if (call.method == "open") result.success(translate(call.argument<String>("text") ?: "")) else result.notImplemented()
        }
    }

    /** Opens the Google Translate app with the text filled in; false if the app is missing. */
    private fun translate(text: String): Boolean {
        val pkg = "com.google.android.apps.translate"
        val tries = listOf(
            Intent(Intent.ACTION_PROCESS_TEXT).setType("text/plain").putExtra(Intent.EXTRA_PROCESS_TEXT, text)
                .putExtra(Intent.EXTRA_PROCESS_TEXT_READONLY, true),
            Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, text),
        )
        for (i in tries) {
            try {
                startActivity(i.setPackage(pkg))
                return true
            } catch (_: Exception) {
            }
        }
        return false
    }

    override fun onDestroy() {
        tts?.shutdown()
        tts = null
        super.onDestroy()
    }
}
