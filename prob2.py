# Suppplied code snippet, intentionally problematic
@app.route('/account/<user_id>')
def get_account(user_id):
    user = db.query(User).filter_by(id=user_id).first()
    return jsonify(user.to_dict())

# issues with the above code snippet
# - it does not provide any authentication to prevent
#   unauthorized access, this is another example of 
#   broken access control
# - It could also expose to much information from the "to_dict"
# - adding logging is not required but definetly a benefit

# _____________________________________________________________
# *** assumptions ***
#   I will assumer that code snippet is from flask 
#       for ease of understanding
#_____________________________________________________________

#   ----Resolution----
# - define a dictionary of errors, to return both client side,
#   server side for logging
# - implement error handling -- see sendErrors
# - impelemnt authorization and access checks
# _____________________________________________________________

# Define a dictionary of error responses 
errorMessages = {
    400: "Invalid Request",
    401: "Authetntication Required",
    403: "Access Denied",
    404: "User not found",
    500: "Server Error",
}``

# implement error logging
def sendErrors(status, err=None):
    if err is not None:
        logging.error(f"HTTP {status}: {err}")
    else:
        logging.warning(f"HTTP {status}: {errorMessages[status]}")
    return jsonify({
        "message": error_messages[status]
    }), status

# assuming that we are using flask
# this is neccessary for implementing access control
from flask_login import login_required, current_user 

@app.route('/account/<user-id>')
@login_required

def get_account(user_id):
# validate user_id
    if str(current_user.id) != user_id:
        return sendErrors(403)

# Verify authorization
    try:
        user = db.query(User).filter_by(id=user_id).first()
    except Exception as err:
        return sendErrors(500, err)

# Handle non existent users
    if user is None:
        return sendErrors(404)
# Return only permitted account information
    return jsonify({
        "id": user.id,
        "username": user.username,
        "email": user.email
    }), 200
#implemmenting input validation
    if not isinstance(user_id, str) or user_id.strip() == "" :
      return sendError(400)
