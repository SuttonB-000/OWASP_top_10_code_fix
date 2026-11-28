//Error Code, intentionally not secure
app.get('/profile/:userId', (req, res) => {
    User.findById(req.params.userId, (err, user) => {
        if (err) return res.status(500).send(err);
        res.json(user);
    });
});

//What can be assumed from the code snippet
// - application most likely uses express or similar
// - User.findById() retrieves user information 
// *** Assumptions for simplicity ***
// - probs uses mongoose
// - probs uses MongoDB
// - and user ids are probs 24 character ObjectIds
//    because thats kinda common with MongoDB


//What is wrong with the above code snippet:
// - it lacks any for form of verification for the user 
// - it also accepts querries from the user
// these 2 together enable any user to access verified user records
// to resolve this, authorization has to be implemented. 
// 1 - make sure the user is legit
// 2 - can that user make this request
// 3 - can that user access that info


// Resolving the error code:
// - added a JS object to handle error messages
//    see `const errorMessages`
// - added a function to send errors and provide logging
//    see function sendErrors
// - inside `apt.get.....` implmented several authentication methods
//    including an allow list to prevent sensitive information from 
//    reaching client, this makes assumptions that the User object 
//    contains sensitive data such as password hash, reset token, and more
//    to prevent unnncessacery exposure, an allow list is implemented
//
const mongoose = require('mongoose');

//define client facing error messages
const errorMessages = {
  400: "Invalid Request",
  401: "Authentication Required",
  403: "Access Denied",
  404: "User not found",
  500: "Internal Server Error"
};

// Log errors internally and return predefined messages
// to prevent informaiton disclosure
function sendErrors(res, status, err = null) {
  if (err){
    console.error(`HTTP ${status}:`, err);
  } else {
    console.warn(`HTTP ${status}: ${errorMessages[status]}`);
  }

  return res.status(status).json({
    message: errorMessages[status]
  });
} 

// Assumes authentication middleware verifies the user's
// identity, rejects unauthenticated requests,
// and populates req.user.id.
app.get('/profile/:userId', authenticate, (req, res) => {

    // Validate the supplied user ID.
    if (!mongoose.isObjectIdOrHexString(req.params.userId)) {
        return sendError(res, 400);
    }

    // Verify the authenticated user is authorized
    // to access the requested profile.
    if (req.user.id !== req.params.userId) {
        return sendError(res, 403);
    }

    // Retrieve the authorized user's profile.
    User.findById(req.params.userId, (err, user) => {

        // Handle database errors without exposing
        // internal error information to the client.
        if (err) {
            return sendError(res, 500, err);
        }

        // Handle nonexistent user records.
        if (user === null) {
            return sendError(res, 404);
        }

        // Allowlist permitted fields to prevent
        // sensitive data exposure.
        return res.status(200).json({
            id: user.id,
            username: user.username,
            email: user.email
        });
    });
});
