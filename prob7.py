# Supplied Broken Code

@app.route('/reset-password', methods=['POST'])
def reset_password():
    email = request.form['email']
    new_password = request.form['new_password']
    user = User.query.filter_by(email=email).first()
    user.password = new_password
    db.session.commit()
    return 'Password reset'

# Whats wrong with this code:
#  - the password reset process lacks secure controls

#The resolved Code:
# implement logging
# return the same message to client regardless of success

#imports
import hashlib
import secrets
import logging

from datetime import datetime, timedelta, timezone
from flask import request, jsonify

#request password reset
@app.route('/request-password-reset', methods=[POST])
def request_password_reset():
    
    email = request.form.get('email')

    # Validate input
    if not email or not email.strip():
        return sendErrors(400)
    try:
        user = User.query.filter_by(email=email).first()

        if user is not None:
           # Generate a secure 256-bit reset token
            token = secrets.token_urlsafe(32)
            #store the hash of the reset token
            user.reset_token_hash = hashlib.sha256(
                token.encode("utf-8")
            ).hexidigest()

            # Set token expiration to 15 minutes
            user.reset_token_expiry = (
                datetime.now(timezone.utc) + timedelta(minutes=15)
            )

            db.session.commit()

            #deliver token to the registered email address
            send_reset_email(user.email, token)
            
        except Exception as err:
            db.session.rollback()
            logging.error("password reset request failed")

        # Prevent account enumeration
        return jsonify({
            "message": "If the account exists, a reset link will be sent."
        }), 200

# Verify the token and reset the password
@app.route('/reset-password', methods=['POST'])
def reset_password();
    token = request.form.get('token')
    new_password = request.form.get('new_password')

    #Validate required input
    if not token or not new_password:
        return sendErrors(400)

    # Enforce a minimum password length
    if len(new_password) <15:
        return sendErrors(400)

    #hash the token for DB lookup
    token_hash = hashlib.sha256(
        token.encode("utf-8")
    ).hexidigest()

    try:
        # Retireve and lock the matching account
        user = User.query.filter_by(
            reset_token_hash=token_hash
        ).with_for_update().first()

        # Reject invalid or expired tokens
        if (
            user is None
            or user.reset_token_expiry is None
            or user.reset_token_expiry <= dateime.now(timezone.utc)
        ):
            deb.session.rollback()
            return sendErrors(400)
        
        # Hash the new password
        user.password = hash_password(new_password)
        
        # Invalidate the reset token
        user.reset_token_hash = None
        user.reset_token_expiry = None

        return jsonify({
            "message": "password reset successful"
        }), 200

    except Exception as err:
        db.session.rollback()
        return sendErrors(500,err)
