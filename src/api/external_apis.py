import requests
import json

def talk_with_ai(question):
    url = f"https://princeaiapi.vercel.app/prince/api/v1/ask?key=prince&ask={question}"
    res = requests.get(url)
    if res.status_code == 200:
        data = res.json()
        msg = data["message"]["content"]
        return msg
    else:
        return "Something went wrong."

import requests

def send_likes(uid):
    try:
        likes_api_response = requests.get(
            f"https://narayan-like-umber.vercel.app/{uid}/ind/narayan"
        )
        
        message = ("""
[fd8da3]Like request faild please check your uid and try again latter.
""")
        
        if likes_api_response.status_code == 200:
            api_json_response = likes_api_response.json()
            
            if api_json_response.get('status') != 2:
                player_name = api_json_response.get('PlayerNickname', 'Unknown')
                likes_before = api_json_response.get('LikesbeforeCommand', 0)
                likes_after = api_json_response.get('LikesafterCommand', 0)
                likes_added = api_json_response.get('LikesGivenByAPI', 0)
                
                message = f"""
Hui hui!

Likes Sent Successfully!

Nickname : {player_name}  
Given Likes : {likes_added}  
Previous Count : {likes_before}  
Updated Count : {likes_after} 
                """
            else:
                message = f"""
You have reached your daily limit of likes. Try again in 24 hours.
"""
                
        return message
    except Exception as e:
        return f"Error: {str(e)}"


def check_banned_status(player_id):
    url = f"https://syncstatus.vercel.app/check?uid={player_id}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return data  
        else:
            return {"error": f"Failed to fetch data. Status code: {response.status_code}"}
    except Exception as e:
        return {"error": str(e)}
