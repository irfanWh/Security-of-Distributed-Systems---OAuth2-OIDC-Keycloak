package ma.enset.security.inventory;

import java.util.List;
import java.util.Map;
import ma.enset.security.inventory.security.RealmRoleConverter;
import org.junit.jupiter.api.Test;
import org.springframework.security.oauth2.jwt.Jwt;
import static org.junit.jupiter.api.Assertions.*;

class RealmRoleConverterTest {
    @Test void mapsOnlyApplicationRoles() {
        Jwt jwt = Jwt.withTokenValue("illustrative-test-token").header("alg","RS256")
                .subject("demo-subject")
                .claim("realm_access", Map.of("roles", List.of("LAB_ADMIN","default-roles-security-lab","other")))
                .build();
        var result = new RealmRoleConverter().convert(jwt);
        assertEquals(1, result.getAuthorities().size());
        assertEquals("ROLE_LAB_ADMIN", result.getAuthorities().iterator().next().getAuthority());
    }
}
