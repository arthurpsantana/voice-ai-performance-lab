def transcribe_audio(file_path, language="pt-BR"):
    supported_languages = {"pt-BR", "en-US", "es-ES"}

    if not file_path:
        return {
            "transcript": None,
            "latency_ms": 0,
            "success": False,
            "error": "No audio file specified"
        }

    if language not in supported_languages:
        return {
            "transcript": None,
            "latency_ms": 0,
            "success": False,
            "error": "Unsupported language"
        }

    return {
        "transcript": "O que é inteligência artificial?",
        "latency_ms": 820,
        "success": True,
        "error": None
    }

def generate_response(transcript):
    if not transcript or not transcript.strip():
        return {
            "response": None,
            "latency_ms": 0,
            "success": False,
            "error": "Empty or missing transcript"
        }

    if "inteligência artificial" in transcript.lower():
        response = (
            "Inteligência artificial é uma área da "
            "computação que desenvolve sistemas capazes "
            "de realizar tarefas que normalmente "
            "exigem inteligência humana."
        )
    else:
        response = f"Você disse: {transcript}"

    return {
        "response": response,
        "latency_ms": 650,
        "success": True,
        "error": None
    }

def synthesize_speech(text, output_path="output.wav"):
    if not text or not text.strip():
        return {
            "file_path": None,
            "latency_ms": 0,
            "success": False,
            "error": "No text to synthesize"
        }

    return {
        "file_path": output_path,
        "latency_ms": 410,
        "success": True,
        "error": None
    }

def run_pipeline(audio_input):
    stages = {}

    # STT
    stages["STT"] = transcribe_audio(
        file_path=audio_input["file_path"],
        language=audio_input["language"]
    )

    if not stages["STT"]["success"]:
        return {
            "success": False,
            "failed_stage": "STT",
            "stages": stages
        }

    # LLM
    stages["LLM"] = generate_response(
        stages["STT"]["transcript"]
    )

    if not stages["LLM"]["success"]:
        return {
            "success": False,
            "failed_stage": "LLM",
            "stages": stages
        }

    # TTS
    stages["TTS"] = synthesize_speech(
        stages["LLM"]["response"]
    )

    if not stages["TTS"]["success"]:
        return {
            "success": False,
            "failed_stage": "TTS",
            "stages": stages
        }

    return {
        "success": True,
        "failed_stage": None,
        "stages": stages
    }


def print_report(result):
    print("VOICE AI PERFORMANCE LAB")
    print("------------------------")

    total_latency = 0

    for stage, data in result["stages"].items():
        status = "SUCCESS" if data["success"] else "FAILED"

        print(f"{stage}: {status}")
        print(f"Latency: {data['latency_ms']} ms")

        total_latency += data["latency_ms"]

        if not data["success"]:
            print(f"Error: {data['error']}")

    print("------------------------")
    print(f"Total simulated latency: {total_latency} ms")

    if result["success"]:
        print("Pipeline completed successfully")
        print(
            f"Output path: "
            f"{result['stages']['TTS']['file_path']}"
        )
    else:
        print(f"Pipeline failed at {result['failed_stage']}")


audio_input = {
    "file_path": "input.wav",
    "language": "pt-BR",
    "sample_rate": 16000,
    "duration_seconds": 4.5
}

result = run_pipeline(audio_input)

print_report(result)