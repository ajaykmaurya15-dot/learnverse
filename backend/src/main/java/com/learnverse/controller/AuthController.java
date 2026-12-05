package com.learnverse.controller;

import com.learnverse.dto.Dtos.AuthRequest;
import com.learnverse.dto.Dtos.AuthResponse;
import com.learnverse.service.AuthService;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/auth")
public class AuthController {

    private final AuthService auth;

    public AuthController(AuthService auth) {
        this.auth = auth;
    }

    @PostMapping("/register")
    public AuthResponse register(@Valid @RequestBody AuthRequest req) {
        return auth.register(req);
    }

    @PostMapping("/login")
    public AuthResponse login(@Valid @RequestBody AuthRequest req) {
        return auth.login(req);
    }

    @GetMapping("/me")
    public Map<String, String> me(@RequestHeader(value = "X-Auth-Token", required = false) String token) {
        return Map.of("username", auth.requireUser(token).getUsername());
    }

    @PostMapping("/logout")
    public void logout(@RequestHeader(value = "X-Auth-Token", required = false) String token) {
        if (token != null) auth.logout(token);
    }
}
