package ma.enset.security.customer;

import jakarta.validation.Valid;
import io.swagger.v3.oas.annotations.security.SecurityRequirement;
import io.swagger.v3.oas.annotations.security.SecurityScheme;
import java.util.Comparator;
import java.util.List;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.Map;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@SecurityScheme(name = "BearerJWT", type = io.swagger.v3.oas.annotations.enums.SecuritySchemeType.HTTP,
        scheme = "bearer", bearerFormat = "JWT")
@SecurityRequirement(name = "BearerJWT")
@RestController
@RequestMapping("/api/customers")
public class CustomerController {
    private final Map<String, Customer> customers = new ConcurrentHashMap<>();
    public CustomerController() {
        customers.put("c-001", new Customer("c-001", "Demo Client", "Casablanca"));
        customers.put("c-002", new Customer("c-002", "Sample Client", "Rabat"));
    }
    @GetMapping public List<Customer> list() {
        return customers.values().stream().sorted(Comparator.comparing(Customer::id)).toList();
    }
    @PostMapping public ResponseEntity<Customer> add(@Valid @RequestBody Customer data) {
        Customer created = new Customer(UUID.randomUUID().toString(), data.name(), data.city());
        customers.put(created.id(), created);
        return ResponseEntity.status(HttpStatus.CREATED).body(created);
    }
}
