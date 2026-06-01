from lib.var import mime, headers
import mimetypes
import os 

def serve_static(request):
    path = request.get("path", "")
    if not path.startswith("/staticf"):
        return None
    
    file_path = path.lstrip("/")
    full_path = os.path.join(os.getcwd(), file_path)
    
    if not os.path.exists(full_path) or not os.path.isfile(full_path):
        return "404 Not Found"

    with open(full_path, "rb") as f: 
        content = f.read()
    mime_type, = mimetypes.guess_type(full_Path)
    return {
      "status": 200,
      "headers": {headers['ctype']: mime_type or mime['byte']}
    }

