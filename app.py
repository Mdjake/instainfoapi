from http.server import BaseHTTPRequestHandler
import json
import instaloader
import urllib.parse
import warnings

warnings.filterwarnings("ignore")

def get_join_date_from_user_id(user_id_int):
    if 1 < user_id_int <= 1278889:
        return 2010
    elif 1279000 <= user_id_int <= 17750000:
        return 2011
    elif 17750001 <= user_id_int <= 279760000:
        return 2012
    elif 279760001 <= user_id_int <= 900990000:
        return 2013
    elif 900990001 <= user_id_int <= 1629010000:
        return 2014
    elif 1629010001 <= user_id_int <= 2369359761:
        return 2015
    elif 2369359762 <= user_id_int <= 4239516754:
        return 2016
    elif 4239516755 <= user_id_int <= 6345108209:
        return 2017
    elif 6345108210 <= user_id_int <= 10016232395:
        return 2018
    elif 10016232396 <= user_id_int <= 27238602159:
        return 2019
    elif 27238602160 <= user_id_int <= 43464475395:
        return 2020
    elif 43464475396 <= user_id_int <= 50289297647:
        return 2021
    elif 50289297648 <= user_id_int <= 57464707082:
        return 2022
    elif 57464707083 <= user_id_int <= 63313426938:
        return 2023
    else:
        return "2024 or 2025"

def get_instagram_profile(username):
    try:
        L = instaloader.Instaloader()
        profile = instaloader.Profile.from_username(L.context, username)
        
        if profile.followers < 50:
            return {
                "success": False,
                "error": f"Account has less than 50 followers ({profile.followers} followers)",
                "username": username
            }
        
        estimated_join_date = get_join_date_from_user_id(profile.userid)
        
        response = {
            "success": True,
            "id": profile.userid,
            "username": profile.username,
            "full_name": profile.full_name,
            "bio": profile.biography,
            "external_url": profile.external_url,
            "direct_link": f"https://www.instagram.com/{profile.username}",
            "followers": profile.followers,
            "following": profile.followees,
            "posts": profile.mediacount,
            "profile_image_hd": profile.profile_pic_url,
            "is_private": profile.is_private,
            "is_verified": profile.is_verified,
            "estimated_join_date": estimated_join_date
        }
        
        return response
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "username": username
        }

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)
        query_params = urllib.parse.parse_qs(parsed_path.query)
        
        if parsed_path.path == "/ig":
            username = query_params.get("p", [None])[0]
            
            if not username:
                self.send_response(400)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                response = {"success": False, "error": "Missing username parameter. Use ?p=username"}
                self.wfile.write(json.dumps(response).encode())
                return
            
            result = get_instagram_profile(username)
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(result).encode())
            
        else:
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {
                "endpoints": {
                    "/ig": {
                        "method": "GET",
                        "parameters": {"p": "Instagram username"},
                        "example": "/ig?p=cristiano"
                    }
                },
                "credits": {
                    "dev": "Paras (Aotpy)",
                    "contact": "https://t.me/abbas_devs",
                    "channel": "https://t.me/abkidz",
                    "portfolio": "https://aboutabbas.netlify.app"
                }
            }
            self.wfile.write(json.dumps(response, indent=2).encode())
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
