package ma.enset.security.inventory;

import jakarta.validation.Valid;
import io.swagger.v3.oas.annotations.security.SecurityRequirement;
import io.swagger.v3.oas.annotations.security.SecurityScheme;
import java.math.BigDecimal;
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
@RequestMapping("/api/products")
public class ProductController {
    private final Map<String, Product> products = new ConcurrentHashMap<>();
    public ProductController() {
        products.put("p-001", new Product("p-001", "Demo Laptop", new BigDecimal("9500.00")));
        products.put("p-002", new Product("p-002", "Demo Keyboard", new BigDecimal("249.00")));
    }
    @GetMapping public List<Product> list() {
        return products.values().stream().sorted(Comparator.comparing(Product::id)).toList();
    }
    @PostMapping public ResponseEntity<Product> add(@Valid @RequestBody Product data) {
        Product created = new Product(UUID.randomUUID().toString(), data.name(), data.price());
        products.put(created.id(), created);
        return ResponseEntity.status(HttpStatus.CREATED).body(created);
    }
}
