import { Component, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { firstValueFrom } from 'rxjs';
import { BankingApi } from '../services/banking-api';

@Component({
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './admin.html',
})
export class Admin {
  private readonly api = inject(BankingApi);
  customerName = '';
  customerCity = '';
  productName = '';
  productPrice: number | null = null;
  savingCustomer = false;
  savingProduct = false;
  message = '';
  error = '';

  async saveCustomer() {
    if (!this.customerName.trim() || !this.customerCity.trim()) return;
    this.message = ''; this.error = ''; this.savingCustomer = true;
    try {
      const result = await firstValueFrom(this.api.addCustomer(this.customerName.trim(), this.customerCity.trim()));
      this.message = 'Client « ' + result.name + ' » créé avec succès (HTTP 201).';
      this.customerName = ''; this.customerCity = '';
    } catch {
      this.error = 'Enregistrement refusé par le serveur. Vérifiez votre session et votre rôle.';
    } finally { this.savingCustomer = false; }
  }

  async saveProduct() {
    if (!this.productName.trim() || !this.productPrice || this.productPrice <= 0) return;
    this.message = ''; this.error = ''; this.savingProduct = true;
    try {
      const result = await firstValueFrom(this.api.addProduct(this.productName.trim(), this.productPrice));
      this.message = 'Produit « ' + result.name + ' » créé avec succès (HTTP 201).';
      this.productName = ''; this.productPrice = null;
    } catch {
      this.error = 'Enregistrement refusé par le serveur. Vérifiez votre session et votre rôle.';
    } finally { this.savingProduct = false; }
  }
}
