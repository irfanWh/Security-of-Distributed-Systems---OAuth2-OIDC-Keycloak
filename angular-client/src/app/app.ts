import { Component, inject } from '@angular/core';
import { RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';
import { KEYCLOAK, canWrite } from './auth/keycloak';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [RouterOutlet, RouterLink, RouterLinkActive],
  templateUrl: './app.html',
  styleUrl: './app.scss',
})
export class App {
  private readonly keycloak = inject(KEYCLOAK);
  readonly username = String(this.keycloak.tokenParsed?.['preferred_username'] ?? 'Demo');
  readonly initials = this.username.slice(0, 2).toUpperCase();
  readonly isAdmin = canWrite(this.keycloak);
  readonly role = this.isAdmin ? 'Administrateur' : 'Consultation';

  signOut() {
    void this.keycloak.logout({ redirectUri: window.location.origin + '/' });
  }
}
