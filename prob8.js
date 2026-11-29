// Supplied Code Snippet
<script src="https://cdn.example.com/lib.js"></script>

// WHy this code is a security risk:
// - it introduces 3rd party code without
//    verifying it's integrity
//    to solve this:
//      implement a browser feature called 
//      Subresource Integrity
//
// Resolve Code:

<script
  src="https://cdn.example.com/lib.js"
  integrity="sha384-EXPECTED_BASE64_HASH"
  crossorigin="anonymous"
>
</script>    
