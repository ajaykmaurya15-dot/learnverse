package com.learnverse.controller;

import com.learnverse.dto.Dtos.BookDetail;
import com.learnverse.dto.Dtos.BookSummary;
import com.learnverse.service.BookService;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/books")
public class BookController {

    private final BookService books;

    public BookController(BookService books) {
        this.books = books;
    }

    /** All notebooks on the shelf */
    @GetMapping
    public List<BookSummary> list() {
        return books.list();
    }

    /** One notebook with every page */
    @GetMapping("/{slug}")
    public BookDetail get(@PathVariable String slug) {
        return books.get(slug);
    }
}
