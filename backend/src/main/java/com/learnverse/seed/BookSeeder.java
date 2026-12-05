package com.learnverse.seed;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.learnverse.model.Book;
import com.learnverse.model.Page;
import com.learnverse.repo.BookRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.ApplicationArguments;
import org.springframework.boot.ApplicationRunner;
import org.springframework.core.io.Resource;
import org.springframework.core.io.support.PathMatchingResourcePatternResolver;
import org.springframework.stereotype.Component;
import org.springframework.transaction.annotation.Transactional;

import java.io.InputStream;
import java.util.ArrayList;
import java.util.List;

/**
 * Loads every notebook from src/main/resources/books/*.json into the database at startup.
 * To add a new book (Python, C++...), just drop another JSON file in that folder.
 * Existing books are updated in place, so user progress (linked by book id) is kept.
 */
@Component
public class BookSeeder implements ApplicationRunner {

    private static final Logger log = LoggerFactory.getLogger(BookSeeder.class);

    private final BookRepository books;
    private final ObjectMapper mapper;

    public BookSeeder(BookRepository books, ObjectMapper mapper) {
        this.books = books;
        this.mapper = mapper;
    }

    @Override
    @Transactional
    public void run(ApplicationArguments args) throws Exception {
        Resource[] files = new PathMatchingResourcePatternResolver().getResources("classpath:books/*.json");
        for (Resource file : files) {
            try (InputStream in = file.getInputStream()) {
                seed(mapper.readTree(in));
            }
        }
    }

    private void seed(JsonNode json) {
        String slug = json.get("slug").asText();
        Book book = books.findBySlug(slug).orElseGet(Book::new);
        book.setSlug(slug);
        book.setTitle(json.path("title").asText());
        book.setSubtitle(json.path("subtitle").asText(null));
        book.setColor(json.path("color").asText("#888888"));
        book.setAccent(json.path("accent").asText("#333333"));
        book.setIcon(json.path("icon").asText("📘"));
        book.setLanguage(json.path("language").asText("text"));
        book.setSortOrder(json.path("sortOrder").asInt(99));

        // remove old pages first (flush so the unique constraint is free), then add fresh ones
        book.getPages().clear();
        books.saveAndFlush(book);

        int n = 0;
        for (JsonNode p : json.path("pages")) {
            Page page = new Page();
            page.setBook(book);
            page.setPageNumber(n++);
            page.setTitle(p.path("title").asText());
            page.setVersion(p.path("version").asText(null));
            page.setConcept(p.path("concept").asText(null));
            List<String> flow = new ArrayList<>();
            p.path("flow").forEach(f -> flow.add(f.asText()));
            page.setFlow(String.join(" | ", flow));
            page.setLanguage(p.path("language").asText(book.getLanguage()));
            page.setCode(p.path("code").asText(""));
            page.setOutput(p.path("output").asText(""));
            page.setOutputType(p.path("outputType").asText("terminal"));
            String level = p.path("level").asText("basic");
            page.setLevel(level.equals("advanced") || level.equals("expert") ? level : "basic");
            JsonNode refs = p.path("refs");
            page.setRefs(refs.isArray() && refs.size() > 0 ? refs.toString() : null);
            book.getPages().add(page);
        }
        books.save(book);
        log.info("📚 Loaded book '{}' with {} pages", slug, n);
    }
}
