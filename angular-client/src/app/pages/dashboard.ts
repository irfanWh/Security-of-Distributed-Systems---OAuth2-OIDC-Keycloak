import { Component, inject, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';
import { firstValueFrom } from 'rxjs';
import { KEYCLOAK, canWrite } from '../auth/keycloak';
import { BankingApi, Customer, Product } from '../services/banking-api';

@Component({
  standalone: true,
  imports: [CommonModule, RouterLink],
  templateUrl: './dashboard.html',
})
export class Dashboard implements OnInit {
  private readonly api = inject(BankingApi);
  private readonly keycloak = inject(KEYCLOAK);
  readonly canEdit = canWrite(this.keycloak);
  customers: Customer[] = [];
  products: Product[] = [];
  loading = true;
  error = '';

  ngOnInit() { void this.reload(); }

  async reload() {
    this.loading = true;
    this.error = '';
    try {
      [this.customers, this.products] = await Promise.all([
        firstValueFrom(this.api.customers()), firstValueFrom(this.api.products()),
      ]);
    } catch {
      this.error = 'Impossible de charger les ressources sécurisées. Vérifiez que les trois services Spring sont démarrés.';
    } finally {
      this.loading = false;
    }
  }
}
