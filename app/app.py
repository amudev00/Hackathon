
from multiprocessing import context
from fastapi import FastAPI, HTTPException   
from app.schemas import PostCreate 
app=FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World"}


text_posts = {
    1: {
        "title": "Fix broken park bench",
        "content": "The wooden bench near the children's playground at Central Park is completely broken. A family tried to sit on it yesterday and it collapsed. Needs immediate repair before someone gets hurt. Wood and screws provided by the city.",
        "address": "Central Park, near the fountain, 123 Park Ave",
        "reward": 45,
        "category": "Parks & Recreation"
    },
    2: {
        "title": "Clear clogged storm drain",
        "content": "The storm drain at the corner of 5th and Main is completely blocked with leaves and debris. Every time it rains, the entire intersection floods and cars can't pass. Needs clearing before the next forecasted rain on Friday.",
        "address": "Corner of 5th St & Main St",
        "reward": 35,
        "category": "Drainage"
    },
    3: {
        "title": "Replace broken street light bulb",
        "content": "Street light #A-42 has been flickering for 3 weeks and now it's completely dead. This is a dark stretch of sidewalk and elderly residents are scared to walk their dogs at night. Replacement bulb will be provided.",
        "address": "42 Oakwood Lane, near the big oak tree",
        "reward": 30,
        "category": "Lighting"
    },
    4: {
        "title": "Patch pothole on residential street",
        "content": "There's a massive pothole (about 2 feet wide and 6 inches deep) in front of 789 Elm Street. Multiple cars have gotten flat tires this week. Cold patch asphalt available at the city yard.",
        "address": "789 Elm Street, between Maple and Birch",
        "reward": 50,
        "category": "Roads"
    },
    5: {
        "title": "Paint over graffiti on community center wall",
        "content": "The back wall of the community center was vandalized with graffiti last night. We have matching paint in the storage room. Need someone to cover it up before the kids' art class tomorrow morning.",
        "address": "Community Center, 456 Pine Street, rear wall",
        "reward": 40,
        "category": "Graffiti Removal"
    },
    6: {
        "title": "Install handrails at library entrance",
        "content": "The library entrance has 5 steps but no handrails. An elderly visitor almost fell yesterday. We have the handrails and brackets in the basement, just need someone with a drill and level to install them.",
        "address": "Public Library, 200 Bookworm Blvd",
        "reward": 65,
        "category": "Accessibility"
    },
    7: {
        "title": "Trim overgrown branches blocking sidewalk",
        "content": "The oak tree at 234 Cedar Ave has massive branches hanging so low that people have to duck under them or walk into the street. Need trimming to clear a 7-foot height for pedestrians.",
        "address": "234 Cedar Avenue, front yard",
        "reward": 55,
        "category": "Tree Maintenance"
    },
    8: {
        "title": "Remove abandoned shopping cart from creek",
        "content": "Someone dumped a shopping cart in the creek behind the shopping plaza. It's collecting trash and blocking water flow. Need someone with waders to pull it out before the next storm causes flooding.",
        "address": "Creek behind Sunset Plaza, 500 Commerce Drive",
        "reward": 60,
        "category": "Litter Removal"
    },
    9: {
        "title": "Fix broken mailbox at apartment complex",
        "content": "The main mailbox cluster at Sunrise Apartments was hit by a car. 4 mailboxes are hanging open and mail keeps getting blown away. Need someone to reattach them and secure the hinges.",
        "address": "Sunrise Apartments, 300 Morning Glory Lane",
        "reward": 35,
        "category": "Maintenance"
    },
    10: {
        "title": "Remove wasp nest from playground slide",
        "content": "There's a large wasp nest under the slide at the elementary school playground. School starts in 3 days and kids can't play safely. Need someone with protective gear to remove it ASAP.",
        "address": "Elementary School, 100 Education Drive, playground area",
        "reward": 70,
        "category": "Pest Control"
    }
}

@app.get("/posts")
def get_all_posts(limit : int = None ):
    if limit :
        return list(text_posts.values())[:limit]
    return text_posts


@app.get("/posts/{id}")
def get_post(id:int) :
    if id not in text_posts:
        raise HTTPException(status_code =404,detail="Post not found ")

    return text_posts.get(id)


@app.post("/posts")
def create_post(post : PostCreate):
    new_post = {"title":post.title , "content" : "post.content"}
    text_posts[max(text_posts.keys())+1]=new_post
    return new_post 
