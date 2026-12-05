package com.learnverse.repo;

import com.learnverse.model.AppUser;
import com.learnverse.model.Book;
import com.learnverse.model.Progress;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;
import java.util.Optional;

public interface ProgressRepository extends JpaRepository<Progress, Long> {
    List<Progress> findByUser(AppUser user);
    Optional<Progress> findByUserAndBook(AppUser user, Book book);
}
