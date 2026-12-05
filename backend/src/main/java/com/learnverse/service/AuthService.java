package com.learnverse.service;

import com.learnverse.dto.Dtos.AuthRequest;
import com.learnverse.dto.Dtos.AuthResponse;
import com.learnverse.model.AppUser;
import com.learnverse.repo.UserRepository;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.server.ResponseStatusException;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.security.SecureRandom;
import java.util.HexFormat;

@Service
public class AuthService {

    private static final SecureRandom RANDOM = new SecureRandom();
    private static final int HASH_ROUNDS = 50_000;

    private final UserRepository users;

    public AuthService(UserRepository users) {
        this.users = users;
    }

    @Transactional
    public AuthResponse register(AuthRequest req) {
        if (users.findByUsernameIgnoreCase(req.username()).isPresent()) {
            throw new ResponseStatusException(HttpStatus.CONFLICT, "Username already taken");
        }
        AppUser u = new AppUser();
        u.setUsername(req.username());
        u.setSalt(randomHex(16));
        u.setPasswordHash(hash(req.password(), u.getSalt()));
        u.setToken(randomHex(32));
        users.save(u);
        return new AuthResponse(u.getToken(), u.getUsername());
    }

    @Transactional
    public AuthResponse login(AuthRequest req) {
        AppUser u = users.findByUsernameIgnoreCase(req.username())
                .filter(x -> MessageDigest.isEqual(
                        x.getPasswordHash().getBytes(StandardCharsets.UTF_8),
                        hash(req.password(), x.getSalt()).getBytes(StandardCharsets.UTF_8)))
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.UNAUTHORIZED, "Wrong username or password"));
        u.setToken(randomHex(32));
        return new AuthResponse(u.getToken(), u.getUsername());
    }

    @Transactional
    public void logout(String token) {
        users.findByToken(token).ifPresent(u -> u.setToken(null));
    }

    /** Resolve the X-Auth-Token header to a user, or reply 401. */
    public AppUser requireUser(String token) {
        if (token == null || token.isBlank()) {
            throw new ResponseStatusException(HttpStatus.UNAUTHORIZED, "Login required");
        }
        return users.findByToken(token)
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.UNAUTHORIZED, "Session expired"));
    }

    private static String hash(String password, String salt) {
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            byte[] bytes = (salt + ":" + password).getBytes(StandardCharsets.UTF_8);
            for (int i = 0; i < HASH_ROUNDS; i++) {
                bytes = md.digest(bytes);
            }
            return HexFormat.of().formatHex(bytes);
        } catch (NoSuchAlgorithmException e) {
            throw new IllegalStateException(e);
        }
    }

    private static String randomHex(int bytes) {
        byte[] b = new byte[bytes];
        RANDOM.nextBytes(b);
        return HexFormat.of().formatHex(b);
    }
}
