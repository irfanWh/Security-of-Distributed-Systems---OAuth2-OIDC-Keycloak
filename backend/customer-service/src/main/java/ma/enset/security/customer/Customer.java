package ma.enset.security.customer;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;

public record Customer(String id, @NotBlank @Size(max=80) String name,
                       @NotBlank @Size(max=80) String city) {}
