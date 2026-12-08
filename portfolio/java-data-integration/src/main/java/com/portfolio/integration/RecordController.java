package com.portfolio.integration;

import jakarta.validation.Valid;
import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;
import org.springframework.dao.DataIntegrityViolationException;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;

import java.math.BigDecimal;
import java.util.Map;

@RestController
@RequestMapping("/api/v1/records")
public class RecordController {
    private final RecordRepository repository;

    public RecordController(RecordRepository repository) {
        this.repository = repository;
    }

    @PostMapping
    public ResponseEntity<Map<String, Object>> create(
            @Valid @RequestBody CreateRecordRequest request) {
        if (repository.existsByExternalId(request.externalId())) {
            return ResponseEntity.ok(Map.of(
                "status", "DUPLICATE",
                "externalId", request.externalId(),
                "message", "The request was already processed."
            ));
        }

        try {
            IntegrationRecord saved = repository.saveAndFlush(
                new IntegrationRecord(request.externalId(), request.name(), request.amount())
            );
            return ResponseEntity.status(HttpStatus.CREATED).body(Map.of(
                "status", "CREATED",
                "id", saved.getId(),
                "externalId", saved.getExternalId(),
                "receivedAt", saved.getReceivedAt().toString()
            ));
        } catch (DataIntegrityViolationException ex) {
            // The database unique constraint protects against concurrent duplicate requests.
            throw new ResponseStatusException(HttpStatus.CONFLICT,
                "Duplicate externalId. Retry using the original request key.", ex);
        }
    }

    public record CreateRecordRequest(
        @NotBlank @Size(max = 80) String externalId,
        @NotBlank @Size(max = 200) String name,
        @NotNull @DecimalMin("0.00") BigDecimal amount
    ) {}
}
