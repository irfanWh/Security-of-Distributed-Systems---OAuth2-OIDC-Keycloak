package ma.enset.security.gateway;

import org.springframework.cloud.gateway.route.RouteLocator;
import org.springframework.cloud.gateway.route.builder.RouteLocatorBuilder;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class GatewayRoutes {
    @Bean RouteLocator routes(RouteLocatorBuilder routes) {
        return routes.routes()
                .route("customers", route -> route
                        .path("/api/customers", "/api/customers/**")
                        .uri("http://127.0.0.1:8081"))
                .route("products", route -> route
                        .path("/api/products", "/api/products/**")
                        .uri("http://127.0.0.1:8082"))
                .build();
    }
}
