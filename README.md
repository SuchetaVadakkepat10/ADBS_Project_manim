# Manim Animation Studio

A Streamlit app for creating, viewing, and deleting **Manim** animations. User-submitted animation code is rendered locally, saved to the `media/` folder, and optionally stored in **MongoDB** for later playback.

## Features

- Create and render custom Manim scenes from the browser
- Preview rendered videos directly in the app
- Save generated videos to MongoDB
- Browse and delete saved animations from the app

## Project Structure

- `app.py` – Streamlit UI for creating, viewing, and deleting animations
- `manim_runner.py` – Executes the submitted Manim script and locates the generated video
- `mongo_utils.py` – MongoDB connection and GridFS helpers
- `temp_animation.py` – Temporary script written by the app before rendering

## Prerequisites

- Python 3.10+
- A local **MongoDB** instance running on `mongodb://localhost:27017/`
- The project virtual environment in `manim-env`

## Setup

1. Activate the virtual environment:

   ```powershell
   .\manim-env\Scripts\Activate.ps1
   ```

2. Install or confirm dependencies are available in the virtual environment.

3. Start MongoDB locally.

## Running the App

From the project root:

```powershell
streamlit run app.py
```

The app will open in your browser. Use the **Create Animation** tab to input a Manim scene, click **Run Code**, and preview the output video.

## How It Works

1. The app writes the entered Python code to `temp_animation.py`.
2. `manim_runner.py` runs:

   ```powershell
   manim -pql temp_animation.py <scene_name>
   ```

3. The generated MP4 is located under `media/videos/temp_animation/480p15/`.
4. If rendering succeeds, the video is displayed in the app and saved to MongoDB.

## Notes

- The current MongoDB configuration is hardcoded in `mongo_utils.py` to `mongodb://localhost:27017/`.
- The default database is `manim_videos`.
- The app expects the `manim` command to be available inside the active environment.

## Troubleshooting

- **No video appears**: confirm the Manim command completed successfully and check the render logs in the app.
- **MongoDB errors**: ensure MongoDB is running and accessible on port `27017`.
- **Environment issues**: make sure the `manim-env` virtual environment is active before running Streamlit.
