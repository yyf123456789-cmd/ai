package com.portfolio.integration;

import jakarta.validation.Valid;
import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;
import org.springframework.http.HttpStatus;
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
    @ResponseStatus(HttpStatus.CREATED)
    public Map<String, Object> create(@Valid @RequestBody CreateRecordRequest request) {
        if (repository.existsByExternalId(request.externalId())) {
            return Map.of(
                "status", "DUPLICATE",
                "externalId", request.externalId(),
                "message", "A record with this externalId already exists."
            );
        }

        try {
            IntegrationRecord saved = repository.saveAndFlush(
                new IntegrationRecord(request.externalId(), request.name(), request.amount())
            );
            return Map.of(
                "status", "CREATED",
                "id", saved.getId(),
                "externalId", saved.getExternalId(),
                "receivedAt", saved.getReceivedAt().toString()
            );
        } catch (org.springframework.dao.DataIntegrityViolationException ex) {
            // The database unique constraint is the final guard against concurrent duplicates.
            throw new ResponseStatusException(HttpStatus.CONFLICT,
                "Duplicate externalId. Retry with the original request key.", ex);
        }
    }

    public record CreateRecordRequest(
        @NotBlank @Size(max = 80) String externalId,
        @NotBlank @Size(max = 200) String name,
        @NotNull @DecimalMin("0.00") BigDecimal amount
    ) {}
}
