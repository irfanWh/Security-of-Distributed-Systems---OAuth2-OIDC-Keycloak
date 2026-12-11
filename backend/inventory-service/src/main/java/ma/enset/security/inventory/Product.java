package ma.enset.security.inventory;

import java.math.BigDecimal;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotNull;

public record Product(String id, @NotBlank String name,
                      @NotNull @DecimalMin("0.01") BigDecimal price) {}
