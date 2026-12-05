package com.learnverse.service;

import com.learnverse.dto.Dtos.ProgressDto;
import com.learnverse.dto.Dtos.ProgressUpdate;
import com.learnverse.model.AppUser;
import com.learnverse.model.Book;
import com.learnverse.model.Progress;
import com.learnverse.repo.ProgressRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.Instant;
import java.util.*;
import java.util.stream.Collectors;

@Service
public class ProgressService {

    private final ProgressRepository progress;
    private final BookService bookService;

    public ProgressService(ProgressRepository progress, BookService bookService) {
        this.progress = progress;
        this.bookService = bookService;
    }

    @Transactional(readOnly = true)
    public List<ProgressDto> all(AppUser user) {
        return progress.findByUser(user).stream().map(ProgressService::toDto).toList();
    }

    /** Save the checkpoint (insert the first time, update after that). */
    @Transactional
    public ProgressDto save(AppUser user, String slug, ProgressUpdate update) {
        Book book = bookService.find(slug);
        int pageCount = book.getPages().size();

        Progress p = progress.findByUserAndBook(user, book).orElseGet(() -> {
            Progress np = new Progress();
            np.setUser(user);
            np.setBook(book);
            return np;
        });

        int current = Math.max(0, Math.min(update.currentPage(), Math.max(pageCount - 1, 0)));
        // merge: completed pages only ever grow
        SortedSet<Integer> done = new TreeSet<>(parse(p.getCompletedPages()));
        if (update.completedPages() != null) {
            update.completedPages().stream()
                    .filter(i -> i != null && i >= 0 && i < pageCount)
                    .forEach(done::add);
        }
        p.setCurrentPage(current);
        p.setCompletedPages(done.stream().map(String::valueOf).collect(Collectors.joining(",")));
        p.setUpdatedAt(Instant.now());
        return toDto(progress.save(p));
    }

    private static ProgressDto toDto(Progress p) {
        List<Integer> done = parse(p.getCompletedPages());
        int count = p.getBook().getPages().size();
        int pct = count == 0 ? 0 : Math.round(done.size() * 100f / count);
        return new ProgressDto(p.getBook().getSlug(), p.getCurrentPage(), done, count, pct,
                p.getUpdatedAt().toString());
    }

    private static List<Integer> parse(String csv) {
        if (csv == null || csv.isBlank()) return new ArrayList<>();
        return Arrays.stream(csv.split(",")).map(String::trim).filter(s -> !s.isEmpty())
                .map(Integer::valueOf).collect(Collectors.toCollection(ArrayList::new));
    }
}
