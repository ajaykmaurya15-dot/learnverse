package com.learnverse.controller;

import com.learnverse.dto.Dtos.AccessRequestCreate;
import com.learnverse.dto.Dtos.AccessRequestDto;
import com.learnverse.service.AccessService;
import com.learnverse.service.AuthService;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;

/** A logged-in user asks for Expert access. */
@RestController
@RequestMapping("/api/access")
public class AccessController {

    private final AuthService auth;
    private final AccessService access;

    public AccessController(AuthService auth, AccessService access) {
        this.auth = auth;
        this.access = access;
    }

    @PostMapping("/request")
    public AccessRequestDto request(@RequestHeader(value = "X-Auth-Token", required = false) String token,
                                    @Valid @RequestBody(required = false) AccessRequestCreate body) {
        return access.request(auth.requireUser(token), body == null ? null : body.message());
    }
}
