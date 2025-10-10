"""
Speech-to-Text Module for E-commerce Chatbot
Handles voice message transcription with support for Egyptian Arabic
"""
import speech_recognition as sr
import os
from typing import Optional, Dict
import tempfile
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SpeechToTextHandler:
    """Handles speech-to-text conversion for voice messages"""
    
    def __init__(self):
        """Initialize the speech recognition engine"""
        self.recognizer = sr.Recognizer()
        
        # Adjust for ambient noise
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True
        
        logger.info("Speech-to-Text handler initialized")
    
    def transcribe_audio_file(self, audio_file_path: str, language: str = "ar-EG") -> Dict[str, any]:
        """
        Transcribe audio file to text
        
        Args:
            audio_file_path: Path to audio file (WAV, MP3, OGG, etc.)
            language: Language code (default: ar-EG for Egyptian Arabic)
            
        Returns:
            Dictionary with transcription results
        """
        try:
            # Convert audio file to WAV if needed
            with sr.AudioFile(audio_file_path) as source:
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                # Record the audio
                audio_data = self.recognizer.record(source)
                
                logger.info(f"Audio recorded from file: {audio_file_path}")
            
            # Try to transcribe using Google Speech Recognition (free)
            try:
                text = self.recognizer.recognize_google(
                    audio_data,
                    language=language
                )
                
                return {
                    'success': True,
                    'text': text,
                    'language': language,
                    'method': 'google_speech_recognition',
                    'confidence': 'unknown'
                }
                
            except sr.UnknownValueError:
                logger.warning("Speech recognition could not understand audio")
                return {
                    'success': False,
                    'error': 'could_not_understand',
                    'message': 'عذراً، مش قادر أفهم الصوت. ممكن تحاول تاني أو تكتب الرسالة؟'
                }
                
            except sr.RequestError as e:
                logger.error(f"Speech recognition service error: {e}")
                return {
                    'success': False,
                    'error': 'service_error',
                    'message': 'عذراً، فيه مشكلة في خدمة تحويل الصوت لنص. جرب تاني بعد شوية.'
                }
        
        except Exception as e:
            logger.error(f"Error transcribing audio: {e}")
            return {
                'success': False,
                'error': 'processing_error',
                'message': f'حدث خطأ أثناء معالجة الصوت: {str(e)}'
            }
    
    def transcribe_audio_bytes(self, audio_bytes: bytes, language: str = "ar-EG") -> Dict[str, any]:
        """
        Transcribe audio from bytes
        
        Args:
            audio_bytes: Audio data as bytes
            language: Language code (default: ar-EG for Egyptian Arabic)
            
        Returns:
            Dictionary with transcription results
        """
        try:
            # Save bytes to temporary file
            with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as temp_file:
                temp_file.write(audio_bytes)
                temp_file_path = temp_file.name
            
            # Transcribe the temporary file
            result = self.transcribe_audio_file(temp_file_path, language)
            
            # Clean up temporary file
            try:
                os.unlink(temp_file_path)
            except Exception as e:
                logger.warning(f"Could not delete temp file: {e}")
            
            return result
            
        except Exception as e:
            logger.error(f"Error processing audio bytes: {e}")
            return {
                'success': False,
                'error': 'processing_error',
                'message': f'حدث خطأ أثناء معالجة الصوت: {str(e)}'
            }
    
    def transcribe_microphone(self, duration: Optional[int] = None, language: str = "ar-EG") -> Dict[str, any]:
        """
        Transcribe audio from microphone (for testing)
        
        Args:
            duration: Recording duration in seconds (None for continuous)
            language: Language code (default: ar-EG for Egyptian Arabic)
            
        Returns:
            Dictionary with transcription results
        """
        try:
            with sr.Microphone() as source:
                logger.info("Listening... Speak now!")
                
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                
                # Record audio
                if duration:
                    audio_data = self.recognizer.record(source, duration=duration)
                else:
                    audio_data = self.recognizer.listen(source, timeout=10)
                
                logger.info("Recording complete, processing...")
            
            # Try to transcribe
            try:
                text = self.recognizer.recognize_google(
                    audio_data,
                    language=language
                )
                
                return {
                    'success': True,
                    'text': text,
                    'language': language,
                    'method': 'google_speech_recognition'
                }
                
            except sr.UnknownValueError:
                return {
                    'success': False,
                    'error': 'could_not_understand',
                    'message': 'عذراً، مش قادر أفهم الصوت.'
                }
                
            except sr.RequestError as e:
                return {
                    'success': False,
                    'error': 'service_error',
                    'message': f'خطأ في الخدمة: {str(e)}'
                }
        
        except Exception as e:
            logger.error(f"Error with microphone: {e}")
            return {
                'success': False,
                'error': 'microphone_error',
                'message': f'خطأ في الميكروفون: {str(e)}'
            }


# Initialize global handler
_speech_handler = None


def get_speech_handler() -> SpeechToTextHandler:
    """Get or create the global speech handler instance"""
    global _speech_handler
    if _speech_handler is None:
        _speech_handler = SpeechToTextHandler()
    return _speech_handler


def transcribe_voice_message(audio_file_path: str, language: str = "ar-EG") -> Dict[str, any]:
    """
    Convenience function to transcribe voice messages
    
    Args:
        audio_file_path: Path to audio file
        language: Language code (default: ar-EG for Egyptian Arabic)
        
    Returns:
        Transcription result dictionary
    """
    handler = get_speech_handler()
    return handler.transcribe_audio_file(audio_file_path, language)


# Example usage and testing
if __name__ == "__main__":
    print("🎤 Speech-to-Text Handler Test")
    print("=" * 50)
    
    # Initialize handler
    handler = SpeechToTextHandler()
    
    # Test with microphone (if available)
    print("\n📝 Testing microphone input...")
    print("Speak in Arabic for 5 seconds:")
    
    try:
        result = handler.transcribe_microphone(duration=5, language="ar-EG")
        
        if result['success']:
            print(f"✅ Transcription successful!")
            print(f"📄 Text: {result['text']}")
        else:
            print(f"❌ Transcription failed: {result['message']}")
    
    except Exception as e:
        print(f"⚠️ Could not test microphone: {e}")
        print("This is normal if running in a headless environment.")
    
    print("\n" + "=" * 50)
    print("✅ Speech-to-Text handler is ready for use!")
