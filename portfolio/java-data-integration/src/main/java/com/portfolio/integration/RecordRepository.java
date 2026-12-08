package com.portfolio.integration;

import org.springframework.data.jpa.repository.JpaRepository;

public interface RecordRepository extends JpaRepository<IntegrationRecord, Long> {
    boolean existsByExternalId(String externalId);
}
