import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';

@Component({
  standalone: true,
  imports: [RouterLink],
  template: `
    <section class="denied-card" role="alert">
      <span class="denied-card__icon">!</span>
      <div class="eyebrow">AUTHORIZATION FAILED</div>
      <h1>Accès refusé</h1>
      <p>Votre session est authentifiée mais votre rôle ne permet pas cette action.
      Le serveur applique la même restriction en HTTP 403.</p>
      <a routerLink="/" class="btn btn--primary">Retour au tableau de bord ↗</a>
    </section>
  `,
})
export class Denied {}
