package com.learnverse.repo;

import com.learnverse.model.AccessRequest;
import com.learnverse.model.AppUser;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;
import java.util.Optional;

public interface AccessRequestRepository extends JpaRepository<AccessRequest, Long> {
    Optional<AccessRequest> findFirstByUserOrderByCreatedAtDesc(AppUser user);
    List<AccessRequest> findByStatusOrderByCreatedAtAsc(String status);
    List<AccessRequest> findTop100ByOrderByCreatedAtDesc();
}
