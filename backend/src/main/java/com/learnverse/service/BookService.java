package com.learnverse.service;

import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.learnverse.dto.Dtos.*;
import com.learnverse.model.AppUser;
import com.learnverse.model.Book;
import com.learnverse.model.Page;
import com.learnverse.repo.BookRepository;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.server.ResponseStatusException;

import java.util.Arrays;
import java.util.List;
import java.util.Optional;

@Service
public class BookService {

    private final BookRepository books;
    private final ObjectMapper mapper;

    public BookService(BookRepository books, ObjectMapper mapper) {
        this.books = books;
        this.mapper = mapper;
    }

    @Transactional(readOnly = true)
    public List<BookSummary> list() {
        return books.findAllByOrderBySortOrderAsc().stream()
                .map(b -> new BookSummary(b.getSlug(), b.getTitle(), b.getSubtitle(), b.getColor(),
                        b.getAccent(), b.getIcon(), b.getLanguage(), b.getPages().size(),
                        count(b, "basic"), count(b, "advanced"), count(b, "expert")))
                .toList();
    }

    /**
     * A book with every page. Pages above the visitor's level are returned "locked":
     * title, level and version only, so the content never leaves the server.
     * Guests: basic. Logged-in users: basic + advanced. Approved users and admins: everything.
     */
    @Transactional(readOnly = true)
    public BookDetail get(String slug, Optional<AppUser> user) {
        Book b = find(slug);
        String access = accessOf(user);
        List<PageDto> pages = b.getPages().stream().map(p -> toDto(p, canRead(access, p.getLevel()))).toList();
        return new BookDetail(b.getSlug(), b.getTitle(), b.getSubtitle(), b.getColor(),
                b.getAccent(), b.getIcon(), b.getLanguage(), access, pages);
    }

    public Book find(String slug) {
        return books.findBySlug(slug)
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "No book: " + slug));
    }

    /** "guest", "member" or "expert" */
    public static String accessOf(Optional<AppUser> user) {
        if (user.isEmpty()) return "guest";
        return user.get().hasExpertAccess() ? "expert" : "member";
    }

    static boolean canRead(String access, String level) {
        return switch (level) {
            case "expert" -> access.equals("expert");
            case "advanced" -> !access.equals("guest");
            default -> true;
        };
    }

    private static int count(Book b, String level) {
        return (int) b.getPages().stream().filter(p -> level.equals(p.getLevel())).count();
    }

    private PageDto toDto(Page p, boolean readable) {
        List<String> flow = p.getFlow() == null || p.getFlow().isBlank()
                ? List.of()
                : Arrays.stream(p.getFlow().split("\\s*\\|\\s*")).toList();
        if (!readable) {
            return new PageDto(p.getPageNumber(), p.getTitle(), p.getVersion(), p.getLevel(), true,
                    null, List.of(), p.getLanguage(), null, null, p.getOutputType(), List.of());
        }
        return new PageDto(p.getPageNumber(), p.getTitle(), p.getVersion(), p.getLevel(), false,
                p.getConcept(), flow, p.getLanguage(), p.getCode(), p.getOutput(), p.getOutputType(),
                parseRefs(p.getRefs()));
    }

    private List<Ref> parseRefs(String json) {
        if (json == null || json.isBlank()) return List.of();
        try {
            return mapper.readValue(json, new TypeReference<List<Ref>>() {});
        } catch (Exception e) {
            return List.of();
        }
    }
}
