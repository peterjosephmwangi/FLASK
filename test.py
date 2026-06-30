from   flask  import  *

# initialize  the  application  
app  =   Flask(__name__)

# define  route/endpoint
@app.route("/api/home")
# define the function 
def  home () :
    return  jsonify({ "message" : "welcome home" })

@app.route("/api/services")
def  services() :
    return  jsonify({ "message" : "welcome to services" })

@app.route("/api/addition", methods=["POST"])
def  addition()  :
    number1  = request.form["number1"]
    number2  = request.form["number2"]
    answer  = int(number1) + int(number2)
    return  jsonify({ "Answer " :  answer})

@app.route("/api/subtract", methods =["POST"])
def  subtract() :
    number1  = request.form["number1"]
    number2  = request.form["number2"]
    answer  = number1 - number2
    return  jsonify({ "Answer" : answer })






# run the  application 
app.run(debug=True)