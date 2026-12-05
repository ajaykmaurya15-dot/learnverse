package com.learnverse.repo;

import com.learnverse.model.AppUser;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;
import java.util.Optional;

public interface UserRepository extends JpaRepository<AppUser, Long> {
    Optional<AppUser> findByUsernameIgnoreCase(String username);
    Optional<AppUser> findByToken(String token);
    List<AppUser> findByExpertAccessTrueOrderByUsernameAsc();
}
