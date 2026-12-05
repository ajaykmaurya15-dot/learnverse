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

    /** Who is logged in and what they can open. requestStatus: null, PENDING, APPROVED or REJECTED */
    public record MeResponse(String username, String role, boolean expertAccess, String requestStatus) {}

    public record BookSummary(String slug, String title, String subtitle, String color,
                              String accent, String icon, String language, int pageCount,
                              int basicCount, int advancedCount, int expertCount) {}

    public record Ref(String title, String url) {}

    /** locked = true: the user's level doesn't include this page, so code/output/concept are empty */
    public record PageDto(int pageNumber, String title, String version, String level, boolean locked,
                          String concept, List<String> flow, String language, String code,
                          String output, String outputType, List<Ref> refs) {}

    /** access: "guest", "member" or "expert" — what the current visitor can open */
    public record BookDetail(String slug, String title, String subtitle, String color,
                             String accent, String icon, String language, String access,
                             List<PageDto> pages) {}

    public record ProgressDto(String bookSlug, int currentPage, List<Integer> completedPages,
                              int pageCount, int percent, String updatedAt) {}

    public record ProgressUpdate(int currentPage, List<Integer> completedPages) {}

    public record AccessRequestCreate(@Size(max = 500) String message) {}

    public record AdminDecision(@Size(max = 500) String note) {}

    public record AccessRequestDto(Long id, String username, String message, String status,
                                   String adminNote, String createdAt, String decidedAt, String decidedBy) {}

    public record ExpertUserDto(Long id, String username) {}
}
