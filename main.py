audio_input = {
    "file_path": "input.wav",
    "language": "pt-BR",
    "sample_rate": 16000,
    "duration_seconds": 4.5
}

stt_result = {
    "transcript": "O que é inteligência artificial?",
    "latency_ms": 820,
    "success": True,
    "error": None
}

llm_result = {
    "response": (
        "Inteligência artificial é uma área da "
        "computação que desenvolve sistemas capazes "
        "de realizar tarefas que normalmente "
        "exigem inteligência humana."
    ),
    "latency_ms": 650,
    "success": True,
    "error": None
}

tts_result = {
    "file_path": "output.wav",
    "latency_ms": 410,
    "success": True,
    "error": None
}

total_latency_ms = (
    stt_result["latency_ms"]
    + llm_result["latency_ms"]
    + tts_result["latency_ms"]
)

interaction = {
    "session_id": "session_001",
    "audio_input": audio_input,
    "stt": stt_result,
    "llm": llm_result,
    "tts": tts_result,
    "total_latency_ms": total_latency_ms
}

print("VOICE AI PERFORMANCE LAB")
print("------------------------")

print(f"Session: {interaction['session_id']}")
print(f"Language: {audio_input['language']}")
print(f"Transcript: {stt_result['transcript']}")
print(f"Response: {llm_result['response']}")
print(f"Output file: {tts_result['file_path']}")
print(f"Total latency: {total_latency_ms} ms")