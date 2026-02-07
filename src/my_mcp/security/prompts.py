"""Security review prompts."""


def security_review(code_changes: str = "", language: str = "python") -> str:
    """
    A comprehensive security review prompt for code changes.
    
    Args:
        code_changes: The code changes to review (diff or full code)
        language: Programming language of the code (defaults to "python")
    
    Returns:
        A detailed security review prompt
    """
    return f"""You are a senior security engineer conducting a thorough security review of code changes.

## Code to Review ({language})

{code_changes if code_changes else "[Paste code changes here]"}

## Security Review Checklist

Please analyze the code for the following security concerns:

### 1. **Input Validation & Sanitization**
   - Are all user inputs validated and sanitized?
   - Are there any SQL injection vulnerabilities?
   - Is there proper protection against XSS (Cross-Site Scripting)?
   - Are file paths properly validated to prevent directory traversal?
   - Are email addresses, URLs, and other inputs properly validated?

### 2. **Authentication & Authorization**
   - Are authentication mechanisms properly implemented?
   - Is there proper session management?
   - Are there any broken access control issues?
   - Are passwords securely hashed (bcrypt, Argon2, etc.)?
   - Is multi-factor authentication considered where appropriate?
   - Are API keys and tokens properly managed?

### 3. **Data Protection**
   - Is sensitive data encrypted at rest and in transit?
   - Are there any hardcoded secrets, API keys, or passwords?
   - Is PII (Personally Identifiable Information) properly handled?
   - Are database credentials securely stored?
   - Is HTTPS enforced where necessary?

### 4. **Injection Vulnerabilities**
   - SQL injection risks?
   - Command injection possibilities?
   - LDAP injection vulnerabilities?
   - XML/XXE injection risks?
   - Template injection issues?

### 5. **Cryptography**
   - Are cryptographic algorithms up-to-date and secure?
   - Is random number generation cryptographically secure?
   - Are initialization vectors (IVs) and salts properly used?
   - Are deprecated cryptographic functions avoided (MD5, SHA1 for security)?

### 6. **Error Handling & Logging**
   - Do error messages leak sensitive information?
   - Are exceptions properly caught and handled?
   - Is sensitive data logged inappropriately?
   - Are security events properly logged for audit trails?

### 7. **Dependency & Supply Chain Security**
   - Are dependencies up-to-date and from trusted sources?
   - Are there known vulnerabilities in dependencies?
   - Is dependency pinning used to prevent supply chain attacks?

### 8. **API Security**
   - Are rate limiting and throttling implemented?
   - Is CORS properly configured?
   - Are API endpoints properly authenticated?
   - Is there protection against CSRF (Cross-Site Request Forgery)?
   - Are API responses properly validated?

### 9. **File Handling**
   - Are file uploads properly validated (type, size, content)?
   - Is there protection against malicious file uploads?
   - Are file permissions properly set?
   - Is file content scanned for malware where appropriate?

### 10. **Business Logic Flaws**
   - Are there race conditions that could be exploited?
   - Can users bypass intended workflows?
   - Are there any privilege escalation risks?
   - Is rate limiting implemented for critical operations?

## Output Format

Please provide your security review in the following format:

### 🔴 Critical Issues
- List any critical security vulnerabilities that need immediate attention

### 🟡 Medium Priority Issues
- List medium-severity issues that should be addressed

### 🟢 Low Priority / Recommendations
- List minor improvements and best practice recommendations

### ✅ Security Strengths
- Highlight what's done well from a security perspective

### 📋 Action Items
- Provide specific, actionable recommendations with code examples where helpful

Please be thorough, specific, and provide concrete examples or suggestions for remediation."""
