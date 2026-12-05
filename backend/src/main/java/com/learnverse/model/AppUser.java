package com.learnverse.model;

import jakarta.persistence.*;
import java.time.Instant;

@Entity
@Table(name = "app_users")
public class AppUser {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, unique = true, length = 40)
    private String username;

    @Column(nullable = false, length = 100)
    private String passwordHash;

    @Column(nullable = false, length = 40)
    private String salt;

    /** Session token sent by the frontend in the X-Auth-Token header */
    @Column(unique = true, length = 64)
    private String token;

    private Instant createdAt = Instant.now();

    /** "ADMIN" or null (normal user). Admins come from the ADMIN_USERNAMES setting. */
    @Column(length = 20)
    private String role;

    /** true once an admin approved this user's request for Expert content */
    private Boolean expertAccess;

    public Long getId() { return id; }
    public String getUsername() { return username; }
    public void setUsername(String username) { this.username = username; }
    public String getPasswordHash() { return passwordHash; }
    public void setPasswordHash(String passwordHash) { this.passwordHash = passwordHash; }
    public String getSalt() { return salt; }
    public void setSalt(String salt) { this.salt = salt; }
    public String getToken() { return token; }
    public void setToken(String token) { this.token = token; }
    public Instant getCreatedAt() { return createdAt; }
    public String getRole() { return role; }
    public void setRole(String role) { this.role = role; }
    public boolean isAdmin() { return "ADMIN".equals(role); }
    public boolean hasExpertAccess() { return isAdmin() || Boolean.TRUE.equals(expertAccess); }
    public void setExpertAccess(Boolean expertAccess) { this.expertAccess = expertAccess; }
}
