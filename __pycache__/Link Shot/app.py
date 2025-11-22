from flask import Flask,redirect,request,url_for,render_template
'''flask: Flask is a lightweight web framework in Python that helps you build websites
 and web applications easily.'''
#Flask: This is the main class used to create a Flask application.
#request: Used to read data sent by the user (form data, URL parameters, JSON).
#url_for: Creates URLs dynamically.
#redirect: Sends the user to a different URL.
#render_template: Used to load HTML files from the templates folder.
import string 
"""
It contains sets of characters like:
string.ascii_letters → a-z, A-Z
string.digits → 0-9
string.punctuation → ! @ # $ etc
"""
import random #used for generating random values.

app=Flask(__name__) # creating an app object.

url_db = {} # {short_code: original_url} 
clicks = {} # {short_code: count}

def gen_code(length=6):
    char=string.ascii_letters+string.digits
    return ''.join(random.choice(char) for _ in range(length)) #print([5 for i in range(5)]) - [5, 5, 5, 5, 5]

"""
app.route() is a decorator in Flask used to define a URL path (a route) and allows http methods for your web application.
Dynamic Routes (with < >)

"""

@app.route("/", methods=["GET","POST"])
def home():
  if request.method== "POST":
   ourl=request.form.get("url") # “Get the value of the field named url.”
   short=gen_code()
   url_db[short]=ourl
   clicks[short]=0
   
   comp_url=request.host_url + short

   return render_template("shortened.html",
                          short_code=short,    # key=value , same key use in html page
                          shortened_url=comp_url
                          )
  return render_template("index.html")

@app.route("/<short>")
def find(short):
  if short  in url_db:
    clicks[short]+=1
    return redirect(url_db[short]) # when /short enters it trigger and this redirect to value of that link
  else:
    return render_template("not_found.html"), 404


@app.route("/stats/<short>")
def details(short):
  if short not in url_db:
   return render_template("not_found.html"), 404
  
  return {
    "original_url": url_db[short],
    "clicks": clicks[short]
  }

"""
__name__ -  Shows the name of the module.
here __name__=__main__
To prevent the Flask server from starting automatically when the file is imported somewhere else.
debug=true - auto-reload
"""

if __name__ == "__main__":
  app.run(debug=True)






 
    

 

 
 