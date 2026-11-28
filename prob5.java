//supplied java code snipppet

String username = request.getParameter("username"); //retrieve user input
String query = "SELECT * FROM users WHERE username = '" + username + "'"; //constructs the query
Statement stmt = connection.createStatement(); //database statement
ResultSet rs = stmt.executeQuery(query); // executes the query

//---------------------------------------------------
//Whats wrong with this code:
// - It accepts user input directly for the query
// - no input validation
// other minor issues:
//  - missing exception handling
//  - resource cleanup
//  - possible returns more than neccessary 



// ~~~~Solution Code~~~~

//imports
import java.sql.PreparedStatement;
import java.sql.SQLException;
import java.util.logging.Logger; //introduce some error logging 
import java.util.logging.Level;

Logger logger = Logger.getLogger("UserLookup")// <-- init db logger


String username = request.getParameter("username"); // <-- retireves user input
String query = "SELECT * FROM users WHERE username = ?"; // use parameterized query
PreparedStatement stmt = connection.prepareStatement(query); //replace with a secureStatement
stmt.setString(1, username); //binding parameter

ResultSet rs = stmt.executeQuery(); // execute the prepared statement

//input validation
if (username == null || username.isBlank()) {
  response.sendError(400, "Invalid isername");
  return;
}

// DB resource clean up
try (PreparedStatement stmt = connection.prepareStatement(query)) {
  stmt.setString(1, username); //<-- user input now data
  try (ResultSet rs = stmt.executeQuery()) { //<-- execute query and manage db resources
    //check if user exists
    if (!rs.next()) {
      response.sendError(404, "User not found");
      return;
    }
    //process user info here

    } catch (SQLException err) {
    //db error handler
    logger.log(Level.SEVER, "Database query failed", err); // <-- records DB failure internally

    //return generic error msg to client
    response.sendError(500, "Internal Server Error");
    return;

  }
}
  
