//provided code snippet that is intentionally flawed

public String hashPassword(String password) throws NoSuchAlgorithmException {
    MessageDigest md = MessageDigest.getInstance("MD5");
    md.update(password.getBytes());
    byte[] digest = md.digest();
    return DatatypeConverter.printHexBinary(digest);
}
//____________________________________________________________________________


// The problem with this code snippet is a weak hashing algo (md5)
// according to owasp, Argon2id is the prefferred pssword hashing
// algo and a work factor of at least 600,000 iterations for PBKDF2-HMAC-SHA256
// when FIPS comliance is required

//imports
import java.security.SecureRandom;
import javax.crypto.spec.PBEKeySpec;
import javax.crypto.SecretKeyFactory;
import java.util.Arrays;
import java.util.Base64;

public class PasswordHasher {
  public String hashPassword(char[] password) // password input is now mutable array of char
    throws NoSuchAlgorithmException, InvalidKeySpecException {
      //configure iteration count and key length
      final int iterations = 600_000; // define work factor
      final int keyLength = 256; // output in bits not bytes
      final String algorithm = "PBKDF2WithHmacSHA256"; //decalre the algo

      PBEKeySpec Spec = null;
      
      try {
        // generate random salt
        SecureRandom random = new SecureRandom(); //create instance of the class
        byte[] salt = new byte[16]; // allocate array to hold 16 bytes of rand data
        random.nextBytes(salt); //fill array
       
        //password hashing parameters
        spec = new PBEKeySpec(
          password,
          salt,
          iterations,
          keyLenght
        );
        // introduce pass hashing
        SecretKeyFactory factory = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256");
        byte[] hash = factory.generateSecret(spec).getEncoded();

        //encode salt and hash for storage
        String encodedSalt = Base64.getEncoder().encodeToString(salt);
        String encodedHash = Base64.getEncoder().encodeToString(hash);

        // Return algo, iterations, salt, and hash 
        return algorithm + "$" + iterations + "$" + encodedSalt + "$" + encodedHash;
      } finally {
        // clean up operations to perpetuate security
          if (spec != null) {
            spec.clearPassword();
          }
          Arrays.fill(password, '\0'); //overwrite memory
    }
  }
}



