import pymongo
from gridfs import GridFSBucket
from bson import ObjectId

# MongoDB Connection
client = pymongo.MongoClient(
    "mongodb://localhost:27017/"
)

db = client["manim_videos"]

fs = GridFSBucket(db)

# ======================================
# SAVE VIDEO

def save_video_to_mongodb(video_path):

    with open(video_path, "rb") as video_file:

        file_id = fs.upload_from_stream(
            video_path.split("/")[-1],
            video_file,
            metadata={
                "description": "Manim animation"
            }
        )

    return file_id

# ======================================
# GET ALL VIDEOS

def get_all_videos():

    return list(db.fs.files.find())

# ======================================
# LOAD VIDEO FROM DB
def load_video_from_mongodb(file_id):

    stream = fs.open_download_stream(
        ObjectId(file_id)
    )

    video_bytes = stream.read()

    return video_bytes

# ======================================
# DELETE VIDEO
def delete_video(file_id):

    fs.delete(ObjectId(file_id))