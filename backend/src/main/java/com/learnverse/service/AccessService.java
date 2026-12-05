package com.learnverse.service;

import com.learnverse.dto.Dtos.AccessRequestDto;
import com.learnverse.dto.Dtos.ExpertUserDto;
import com.learnverse.dto.Dtos.MeResponse;
import com.learnverse.model.AccessRequest;
import com.learnverse.model.AppUser;
import com.learnverse.repo.AccessRequestRepository;
import com.learnverse.repo.UserRepository;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.server.ResponseStatusException;

import java.time.Instant;
import java.util.List;
import java.util.Optional;

/** Expert access: users ask for it, admins approve or reject. */
@Service
public class AccessService {

    private final AccessRequestRepository requests;
    private final UserRepository users;

    public AccessService(AccessRequestRepository requests, UserRepository users) {
        this.requests = requests;
        this.users = users;
    }

    @Transactional(readOnly = true)
    public MeResponse me(AppUser u) {
        String status = latest(u).map(AccessRequest::getStatus).orElse(null);
        if (u.hasExpertAccess()) status = AccessRequest.APPROVED;
        return new MeResponse(u.getUsername(), u.isAdmin() ? "ADMIN" : "USER", u.hasExpertAccess(), status);
    }

    @Transactional
    public AccessRequestDto request(AppUser u, String message) {
        if (u.hasExpertAccess()) {
            throw new ResponseStatusException(HttpStatus.CONFLICT, "You already have Expert access");
        }
        Optional<AccessRequest> last = latest(u);
        if (last.isPresent() && AccessRequest.PENDING.equals(last.get().getStatus())) {
            throw new ResponseStatusException(HttpStatus.CONFLICT, "Your request is already waiting for approval");
        }
        AccessRequest r = new AccessRequest();
        r.setUser(u);
        r.setMessage(clean(message));
        return toDto(requests.save(r));
    }

    @Transactional(readOnly = true)
    public List<AccessRequestDto> list(String status) {
        List<AccessRequest> list = (status == null || status.isBlank() || status.equalsIgnoreCase("ALL"))
                ? requests.findTop100ByOrderByCreatedAtDesc()
                : requests.findByStatusOrderByCreatedAtAsc(status.toUpperCase());
        return list.stream().map(AccessService::toDto).toList();
    }

    @Transactional
    public AccessRequestDto decide(Long id, boolean approve, String note, AppUser admin) {
        AccessRequest r = requests.findById(id)
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "No such request"));
        if (!AccessRequest.PENDING.equals(r.getStatus())) {
            throw new ResponseStatusException(HttpStatus.CONFLICT, "Already decided");
        }
        r.setStatus(approve ? AccessRequest.APPROVED : AccessRequest.REJECTED);
        r.setAdminNote(clean(note));
        r.setDecidedAt(Instant.now());
        r.setDecidedBy(admin.getUsername());
        if (approve) {
            r.getUser().setExpertAccess(true);
        }
        return toDto(r);
    }

    @Transactional(readOnly = true)
    public List<ExpertUserDto> experts() {
        return users.findByExpertAccessTrueOrderByUsernameAsc().stream()
                .map(u -> new ExpertUserDto(u.getId(), u.getUsername())).toList();
    }

    @Transactional
    public void revoke(Long userId) {
        AppUser u = users.findById(userId)
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "No such user"));
        u.setExpertAccess(false);
    }

    private Optional<AccessRequest> latest(AppUser u) {
        return requests.findFirstByUserOrderByCreatedAtDesc(u);
    }

    private static String clean(String s) {
        if (s == null) return null;
        String t = s.strip();
        return t.isEmpty() ? null : (t.length() > 500 ? t.substring(0, 500) : t);
    }

    private static AccessRequestDto toDto(AccessRequest r) {
        return new AccessRequestDto(r.getId(), r.getUser().getUsername(), r.getMessage(), r.getStatus(),
                r.getAdminNote(), String.valueOf(r.getCreatedAt()),
                r.getDecidedAt() == null ? null : r.getDecidedAt().toString(), r.getDecidedBy());
    }
}
