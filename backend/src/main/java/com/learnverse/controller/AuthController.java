package com.learnverse.controller;

import com.learnverse.dto.Dtos.AuthRequest;
import com.learnverse.dto.Dtos.AuthResponse;
import com.learnverse.dto.Dtos.MeResponse;
import com.learnverse.service.AccessService;
import com.learnverse.service.AuthService;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/auth")
public class AuthController {

    private final AuthService auth;
    private final AccessService access;

    public AuthController(AuthService auth, AccessService access) {
        this.auth = auth;
        this.access = access;
    }

    @PostMapping("/register")
    public AuthResponse register(@Valid @RequestBody AuthRequest req) {
        return auth.register(req);
    }

    @PostMapping("/login")
    public AuthResponse login(@Valid @RequestBody AuthRequest req) {
        return auth.login(req);
    }

    /** Who am I: username, role (USER/ADMIN), Expert access and the state of my access request */
    @GetMapping("/me")
    public MeResponse me(@RequestHeader(value = "X-Auth-Token", required = false) String token) {
        return access.me(auth.requireUser(token));
    }

    @PostMapping("/logout")
    public void logout(@RequestHeader(value = "X-Auth-Token", required = false) String token) {
        if (token != null) auth.logout(token);
    }
}
