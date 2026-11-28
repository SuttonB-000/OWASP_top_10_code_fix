// Supplied Code Snippet
app.get('/user', (req, res) => {
    // Directly trusting query parameters can lead to NoSQL injection
    db.collection('users').findOne({ username: req.query.username }, (err, user) => {
        if (err) throw err;
        res.json(user);
    });
});
// __________________________________________________

// Issue with code:
// Subject to sql injection attacks


const username = req.query.username; // parameterizing user input

const errorMessages = {
  400: "Invalid Request",
  401: "Authentication Required",
  403: "Access Denied",
  404: "User not found",
  500: "Internal Server error"
};

function sendErrpr(res,status, err=Null) {
  if (err) {
    console.error(`HTTP ${status}:`, err);
  } else {
    console.warn(`HTTP ${status}: ${errorMessages[status]}`);
  }
  
  return res.status(status).json({
    message: errorMessages[status]
  });
}
app.get('/user', (req, res) => {

    // Retrieve user-controlled input.
    const username = req.query.username;

    // Validate input to prevent NoSQL injection.
    if (typeof username !== "string" || username.trim() === "") {
        return sendError(res, 400);
    }

    // Construct a controlled query using validated input.
    db.collection('users').findOne(
        { username: username },
        (err, user) => {

            // Handle database errors securely.
            if (err) {
                return sendError(res, 500, err);
            }

            // Handle nonexistent users.
            if (user === null) {
                return sendError(res, 404);
            }

            // Allowlist permitted public information.
            return res.status(200).json({
                username: user.username
            });
        }
    );
});
