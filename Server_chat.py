from flask import Flask, request
from flask_cors import CORS
server = Flask(__name__)
CORS(server)

isi_pesan = []

@server.route("/")
def html():
    return """
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>aplikasi chat antarrouter saja</title>
    <meta charset="UTF-8">
</head>
<body>
    <h1>Chat ke teman</h1>
    <input type="text" id="nama" placeholder="Tulis nama kamu">
    <button type="button" onclick="ke_pesan()">Klik untuk berpesan</button>
    <script>
        function ke_pesan() {
            try {
               var nama = document.getElementById("nama").value
               if (nama) {
                    window.location.href = window.location.href + "berpesan/" + nama
                    document.body.innerHTML += (nama + window.location.href)}
            }
            catch (error) {document.body.innerHTML += "error: " + error + "<br>"}}

    </script>
</body>
</html>
"""

@server.route("/berpesan/<nama>")
def chat(nama):
    return f"""
<!DOCTYPE html>
<html>
<head>
  <title>tempat chatting</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta charset="UTF-8">
</head>
<body>
  <h1>Isi chat:</h1>
  <p id="pesannya"></p>
  <footer>
    <input type="text" id="pesan" placeholder="Isi chat disini">
    <button type="button" onclick="kirim_pesan()">kirim pesan</button>
  </footer>
  <script>
   const key_detect = document.getElementById("pesan")
   key_detect.addEventListener("keydown", function(event) {{
    if (event.key == "Enter") {{
        kirim_pesan();
    }}
    }})
    
   var pesan_terakhir = ""
   function kirim_pesan() {{
      try {{
        var nama = "{nama}"
        var chat = document.getElementById("pesan").value
        fetch("/kirim", {{
        method: "POST",
        headers: {{"Content-Type": "text/plain"}},
        body: nama + ": " + chat
        }})
      }}
      catch (error) {{
        alert("terjadi error karena " + error) 
      }}
    }}
    function minta_pesan() {{
      try {{
        fetch("/isi_pesan")
        .then(respon => respon.text())
        .then(data => {{
          if (!(data == pesan_terakhir)) {{
            document.getElementById("pesannya").innerHTML = data
          }}
          pesan_terakhir = data
        }})
      }}
      catch (error) {{
        alert("error karena " + error)
      }}
    }}
    setInterval(minta_pesan, 3000)
  </script>
</body>
</html>
"""

@server.route("/isi_pesan", methods=["GET"])
def isi_chat():
    global isi_pesan
    return "<br>".join(isi_pesan)

@server.route("/kirim", methods=["POST"])
def kirim_pesan():
    global isi_pesan
    isi_pesan.append(request.data.decode("utf-8"))
    return "bisa"

server.config["SERVER_NAME"] = "http://chatting.id"
server.run(host="0.0.0.0", port=2000)
