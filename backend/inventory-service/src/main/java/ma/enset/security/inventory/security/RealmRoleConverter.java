package ma.enset.security.inventory.security;

import java.util.ArrayList;
import java.util.Collection;
import java.util.Map;
import org.springframework.core.convert.converter.Converter;
import org.springframework.security.authentication.AbstractAuthenticationToken;
import org.springframework.security.core.GrantedAuthority;
import org.springframework.security.core.authority.SimpleGrantedAuthority;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.security.oauth2.server.resource.authentication.JwtAuthenticationToken;

/** Only allow the three explicitly defined Keycloak realm roles. */
public class RealmRoleConverter implements Converter<Jwt, AbstractAuthenticationToken> {
    @Override public AbstractAuthenticationToken convert(Jwt jwt) {
        Collection<GrantedAuthority> authorities = new ArrayList<>();
        Map<String,Object> access = jwt.getClaimAsMap("realm_access");
        Object raw = access == null ? null : access.get("roles");
        if (raw instanceof Collection<?> names) {
            for (Object name : names) {
                if ("LAB_USER".equals(name) || "LAB_ADMIN".equals(name) || "SERVICE_READ".equals(name)) {
                    authorities.add(new SimpleGrantedAuthority("ROLE_" + name));
                }
            }
        }
        return new JwtAuthenticationToken(jwt, authorities, jwt.getSubject());
    }
}
