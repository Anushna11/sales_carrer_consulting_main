video_links = {
    "Counselor": "https://www.youtube.com/watch?v=EtV8yIqYLw4",
    "Pharmacist": "https://www.youtube.com/watch?v=89LNJ1USO3w",
    "Teacher": "https://www.youtube.com/watch?v=omf9mPTHP9M",
    "Artist": "https://www.youtube.com/watch?v=gsDDaTOs5Cs",
    "Graphic Designer": "https://www.youtube.com/watch?v=wpozoI6XbFo",
    "AI Engineer": "https://www.youtube.com/watch?v=4AcBxSVVdlI",
    "Therapist": "https://www.youtube.com/watch?v=NEtLrJqQ4O8",
    "Professor": "https://www.youtube.com/watch?v=yyxCRZt_V7Y",
    "Designer": "https://www.youtube.com/watch?v=NG8Qt0EfK18",  # <-- comma added here
    "Nurse": "https://www.youtube.com/watch?v=nn1pA6zqGmA",  
    "Engineer": "https://www.youtube.com/watch?v=owHF9iLyxic",
    "Animator": "https://www.youtube.com/watch?v=kL6dYhZyK0k",
    "Trainer": "https://www.youtube.com/watch?v=iyuVzvB4JN8",
    "Software Developer": "https://www.youtube.com/watch?v=8OKTAedgFYg",
    "Data Scientist": "https://www.youtube.com/watch?v=xC-c7E5PK0Y"
}

def get_video_link(mood):
    return video_links.get(mood)
