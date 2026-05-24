import subprocess
import glob
import os

def render_animation(code_input, scene_name):

    try:

        # Save user code
        with open("temp_animation.py", "w") as f:
            f.write(code_input)

        command = [
            "manim",
            "-pql",
            "temp_animation.py",
            scene_name
        ]

        result = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        # Find generated video
        video_files = glob.glob(
            f"media/videos/temp_animation/480p15/*.mp4"
        )

        if len(video_files) == 0:
            return None, result.stderr

        latest_video = max(
            video_files,
            key=os.path.getctime
        )

        return latest_video, result.stdout

    except Exception as e:
        return None, str(e)