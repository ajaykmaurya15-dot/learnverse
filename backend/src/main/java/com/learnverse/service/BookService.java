package com.learnverse.service;

import com.learnverse.dto.Dtos.*;
import com.learnverse.model.Book;
import com.learnverse.model.Page;
import com.learnverse.repo.BookRepository;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.server.ResponseStatusException;

import java.util.Arrays;
import java.util.List;

@Service
public class BookService {

    private final BookRepository books;

    public BookService(BookRepository books) {
        this.books = books;
    }

    @Transactional(readOnly = true)
    public List<BookSummary> list() {
        return books.findAllByOrderBySortOrderAsc().stream()
                .map(b -> new BookSummary(b.getSlug(), b.getTitle(), b.getSubtitle(), b.getColor(),
                        b.getAccent(), b.getIcon(), b.getLanguage(), b.getPages().size()))
                .toList();
    }

    @Transactional(readOnly = true)
    public BookDetail get(String slug) {
        Book b = find(slug);
        List<PageDto> pages = b.getPages().stream().map(BookService::toDto).toList();
        return new BookDetail(b.getSlug(), b.getTitle(), b.getSubtitle(), b.getColor(),
                b.getAccent(), b.getIcon(), b.getLanguage(), pages);
    }

    public Book find(String slug) {
        return books.findBySlug(slug)
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "No book: " + slug));
    }

    private static PageDto toDto(Page p) {
        List<String> flow = p.getFlow() == null || p.getFlow().isBlank()
                ? List.of()
                : Arrays.stream(p.getFlow().split("\\s*\\|\\s*")).toList();
        return new PageDto(p.getPageNumber(), p.getTitle(), p.getVersion(), p.getConcept(), flow,
                p.getLanguage(), p.getCode(), p.getOutput(), p.getOutputType());
    }
}
