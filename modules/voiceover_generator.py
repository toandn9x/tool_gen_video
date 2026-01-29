import os
import asyncio
import edge_tts

def generate_voiceovers(scenes, use_mock=False):
    audios = []
    
    async def _run_tts(text, output_file):
        # Rate +100% means 2x speed
        communicate = edge_tts.Communicate(text, "vi-VN-HoaiMyNeural", rate="+100%")
        await communicate.save(output_file)

    for idx, scene in enumerate(scenes):
        audio_path = f"audio_{idx}.mp3"
        # Fallback to 'voiceover' if 'voiceover_vi' missing (backward compatibility)
        text = scene.get('voiceover_vi', scene.get('voiceover', ''))
        
        print(f"[*] Generating 2x speed audio for scene {idx}...")
        try:
            # Run async function in synchronous loop
            asyncio.run(_run_tts(text, audio_path))
            audios.append(audio_path)
        except Exception as e:
            print(f"Edge-TTS error: {e}")
            # Fallback to empty if fails
            with open(audio_path, 'wb') as f: f.write(b'')
            audios.append(audio_path)
                
    return audios
