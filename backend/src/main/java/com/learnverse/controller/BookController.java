package com.learnverse.controller;

import com.learnverse.dto.Dtos.BookDetail;
import com.learnverse.dto.Dtos.BookSummary;
import com.learnverse.service.AuthService;
import com.learnverse.service.BookService;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/books")
public class BookController {

    private final BookService books;
    private final AuthService auth;

    public BookController(BookService books, AuthService auth) {
        this.books = books;
        this.auth = auth;
    }

    /** All notebooks on the shelf */
    @GetMapping
    public List<BookSummary> list() {
        return books.list();
    }

    /** One notebook; pages above the visitor's level come back locked (no content) */
    @GetMapping("/{slug}")
    public BookDetail get(@PathVariable String slug,
                          @RequestHeader(value = "X-Auth-Token", required = false) String token) {
        return books.get(slug, auth.optionalUser(token));
    }
}
