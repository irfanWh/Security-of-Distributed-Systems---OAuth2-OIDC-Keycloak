import { bootstrapApplication } from '@angular/platform-browser';
import Keycloak from 'keycloak-js';
import { appConfig } from './app/app.config';
import { KEYCLOAK } from './app/auth/keycloak';
import { App } from './app/app';

const keycloak = new Keycloak({
  url: 'http://127.0.0.1:8180',
  realm: 'security-lab',
  clientId: 'angular-spa',
});

async function start() {
  try {
    await keycloak.init({
      onLoad: 'login-required',
      pkceMethod: 'S256',
      checkLoginIframe: false,
      responseMode: 'query',
    });

    await bootstrapApplication(App, {
      ...appConfig,
      providers: [...appConfig.providers, { provide: KEYCLOAK, useValue: keycloak }],
    });
  } catch {
    const root = document.querySelector('app-root');
    if (root) {
      root.textContent = 'Connexion sécurisée impossible. Vérifiez que Keycloak 19 est disponible sur le port 8180, puis actualisez la page.';
    }
  }
}

void start();
