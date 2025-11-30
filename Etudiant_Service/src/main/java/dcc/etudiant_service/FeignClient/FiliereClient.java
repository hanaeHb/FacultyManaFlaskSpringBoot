package dcc.etudiant_service.FeignClient;


import dcc.etudiant_service.DTO.Filiere;
import org.springframework.cloud.openfeign.FeignClient;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;

import java.util.List;
@FeignClient(
        name = "filiere-service",
        url = "http://localhost:8081",
        configuration = dcc.etudiant_service.configuration.FeignClientConfig.class
)
public interface FiliereClient {

    @GetMapping("/v1/filieres/{id}")
    Filiere getFiliereById(@PathVariable("id") Integer id);
}

