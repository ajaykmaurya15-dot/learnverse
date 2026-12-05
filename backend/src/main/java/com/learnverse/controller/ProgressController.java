package com.learnverse.controller;

import com.learnverse.dto.Dtos.ProgressDto;
import com.learnverse.dto.Dtos.ProgressUpdate;
import com.learnverse.service.AuthService;
import com.learnverse.service.ProgressService;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/progress")
public class ProgressController {

    private final AuthService auth;
    private final ProgressService progress;

    public ProgressController(AuthService auth, ProgressService progress) {
        this.auth = auth;
        this.progress = progress;
    }

    /** Every checkpoint of the logged-in user */
    @GetMapping
    public List<ProgressDto> mine(@RequestHeader(value = "X-Auth-Token", required = false) String token) {
        return progress.all(auth.requireUser(token));
    }

    /** Save the checkpoint for one book */
    @PutMapping("/{slug}")
    public ProgressDto save(@RequestHeader(value = "X-Auth-Token", required = false) String token,
                            @PathVariable String slug,
                            @RequestBody ProgressUpdate update) {
        return progress.save(auth.requireUser(token), slug, update);
    }
}
