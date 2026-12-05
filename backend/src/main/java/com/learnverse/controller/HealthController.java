package com.learnverse.controller;

import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.Map;

/** Used by Docker health checks and the deploy pipeline: GET /api/health */
@RestController
public class HealthController {

    private final JdbcTemplate jdbc;

    public HealthController(JdbcTemplate jdbc) {
        this.jdbc = jdbc;
    }

    @GetMapping("/api/health")
    public Map<String, String> health() {
        jdbc.queryForObject("SELECT COUNT(*) FROM books", Integer.class);
        return Map.of("status", "UP", "database", "UP");
    }
}
