package com.learnverse.controller;

import com.learnverse.dto.Dtos.AccessRequestDto;
import com.learnverse.dto.Dtos.AdminDecision;
import com.learnverse.dto.Dtos.ExpertUserDto;
import com.learnverse.model.AppUser;
import com.learnverse.service.AccessService;
import com.learnverse.service.AuthService;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/** Admin-only: review Expert access requests and manage Expert users. */
@RestController
@RequestMapping("/api/admin")
public class AdminController {

    private final AuthService auth;
    private final AccessService access;

    public AdminController(AuthService auth, AccessService access) {
        this.auth = auth;
        this.access = access;
    }

    /** status = PENDING (default), APPROVED, REJECTED or ALL */
    @GetMapping("/requests")
    public List<AccessRequestDto> requests(@RequestHeader(value = "X-Auth-Token", required = false) String token,
                                           @RequestParam(defaultValue = "PENDING") String status) {
        auth.requireAdmin(token);
        return access.list(status);
    }

    @PostMapping("/requests/{id}/approve")
    public AccessRequestDto approve(@RequestHeader(value = "X-Auth-Token", required = false) String token,
                                    @PathVariable Long id,
                                    @Valid @RequestBody(required = false) AdminDecision body) {
        AppUser admin = auth.requireAdmin(token);
        return access.decide(id, true, body == null ? null : body.note(), admin);
    }

    @PostMapping("/requests/{id}/reject")
    public AccessRequestDto reject(@RequestHeader(value = "X-Auth-Token", required = false) String token,
                                   @PathVariable Long id,
                                   @Valid @RequestBody(required = false) AdminDecision body) {
        AppUser admin = auth.requireAdmin(token);
        return access.decide(id, false, body == null ? null : body.note(), admin);
    }

    @GetMapping("/experts")
    public List<ExpertUserDto> experts(@RequestHeader(value = "X-Auth-Token", required = false) String token) {
        auth.requireAdmin(token);
        return access.experts();
    }

    @PostMapping("/users/{id}/revoke")
    public void revoke(@RequestHeader(value = "X-Auth-Token", required = false) String token,
                       @PathVariable Long id) {
        auth.requireAdmin(token);
        access.revoke(id);
    }
}
