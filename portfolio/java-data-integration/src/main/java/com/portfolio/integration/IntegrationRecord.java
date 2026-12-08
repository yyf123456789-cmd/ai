package com.portfolio.integration;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.Instant;

@Entity
@Table(name = "integration_record",
       uniqueConstraints = @UniqueConstraint(name = "uk_external_id", columnNames = "external_id"))
public class IntegrationRecord {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "external_id", nullable = false, updatable = false, length = 80)
    private String externalId;

    @Column(nullable = false, length = 200)
    private String name;

    @Column(nullable = false, precision = 14, scale = 2)
    private BigDecimal amount;

    @Column(nullable = false, updatable = false)
    private Instant receivedAt;

    protected IntegrationRecord() {}

    public IntegrationRecord(String externalId, String name, BigDecimal amount) {
        this.externalId = externalId;
        this.name = name;
        this.amount = amount;
        this.receivedAt = Instant.now();
    }

    public Long getId() { return id; }
    public String getExternalId() { return externalId; }
    public String getName() { return name; }
    public BigDecimal getAmount() { return amount; }
    public Instant getReceivedAt() { return receivedAt; }
}
