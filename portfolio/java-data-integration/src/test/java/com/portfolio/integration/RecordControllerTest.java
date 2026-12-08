package com.portfolio.integration;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

@SpringBootTest
@AutoConfigureMockMvc
class RecordControllerTest {
    @Autowired
    private MockMvc mockMvc;

    @Autowired
    private RecordRepository repository;

    @BeforeEach
    void cleanDatabase() {
        repository.deleteAll();
    }

    @Test
    void createsRecordAndReturns201() throws Exception {
        mockMvc.perform(post("/api/v1/records")
                .contentType(MediaType.APPLICATION_JSON)
                .content("""
                    {"externalId":"DEMO-1001","name":"Sample Item","amount":125.50}
                    """))
            .andExpect(status().isCreated())
            .andExpect(jsonPath("$.status").value("CREATED"))
            .andExpect(jsonPath("$.externalId").value("DEMO-1001"));
    }

    @Test
    void duplicateRequestDoesNotCreateAnotherRecord() throws Exception {
        String body = """
            {"externalId":"DEMO-1002","name":"Sample Item","amount":125.50}
            """;

        mockMvc.perform(post("/api/v1/records")
                .contentType(MediaType.APPLICATION_JSON).content(body))
            .andExpect(status().isCreated());

        mockMvc.perform(post("/api/v1/records")
                .contentType(MediaType.APPLICATION_JSON).content(body))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$.status").value("DUPLICATE"));

        org.junit.jupiter.api.Assertions.assertEquals(1, repository.count());
    }

    @Test
    void rejectsInvalidPayload() throws Exception {
        mockMvc.perform(post("/api/v1/records")
                .contentType(MediaType.APPLICATION_JSON)
                .content("""
                    {"externalId":"","name":" ","amount":-1}
                    """))
            .andExpect(status().isBadRequest());
    }
}
