package com.learnverse.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

import java.util.List;

/** All request/response shapes used by the API. */
public final class Dtos {
    private Dtos() {}

    public record AuthRequest(
            @NotBlank @Size(min = 3, max = 40)
            @Pattern(regexp = "^[A-Za-z0-9_.-]+$", message = "letters, numbers, _ . - only")
            String username,
            @NotBlank @Size(min = 4, max = 100) String password) {}

    public record AuthResponse(String token, String username) {}

    public record BookSummary(String slug, String title, String subtitle, String color,
                              String accent, String icon, String language, int pageCount) {}

    public record PageDto(int pageNumber, String title, String version, String concept,
                          List<String> flow, String language, String code,
                          String output, String outputType) {}

    public record BookDetail(String slug, String title, String subtitle, String color,
                             String accent, String icon, String language, List<PageDto> pages) {}

    public record ProgressDto(String bookSlug, int currentPage, List<Integer> completedPages,
                              int pageCount, int percent, String updatedAt) {}

    public record ProgressUpdate(int currentPage, List<Integer> completedPages) {}
}
