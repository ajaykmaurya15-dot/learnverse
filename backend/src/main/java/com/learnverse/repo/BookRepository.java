package com.learnverse.repo;

import com.learnverse.model.Book;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;
import java.util.Optional;

public interface BookRepository extends JpaRepository<Book, Long> {
    Optional<Book> findBySlug(String slug);
    List<Book> findAllByOrderBySortOrderAsc();
}
