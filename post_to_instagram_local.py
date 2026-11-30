#!/usr/bin/env python3
"""
Desktop App: Local Image Server for Instagram Posting
----------------------------------------------------
Starts a local HTTP server to serve your image.
Provides the URL for you to use with Instagram posting.

Note: Instagram requires HTTPS URLs. Localhost HTTP URLs 
may not work directly with Instagram's API.

Prerequisites:
- Python 3.x
- pip install requests

Usage:
1. Run: python post_to_instagram_local.py
2. The app starts a local server
3. Get the URL and use it with Instagram manually or via Composio
"""
import os
import sys
import webbrowser
import threading
import time
from http.server import HTTPServer, BaseHTTPRequestHandler
import requests
import json

LOCAL_IMAGE_PATH = r"C:\\Users\\Kemal Eren Altın\\Desktop\\Gmzhca\\Apple Color Challenge.png"
INSTAGRAM_CAPTION = "Apple Color Challenge"
SERVER_PORT = 8000
"