import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { GATEWAY } from '../auth/keycloak';

export interface Customer {
  id: string;
  name: string;
  city: string;
}

export interface Product {
  id: string;
  name: string;
  price: number;
}

@Injectable({ providedIn: 'root' })
export class BankingApi {
  private readonly http = inject(HttpClient);

  customers() {
    return this.http.get<Customer[]>(GATEWAY + '/api/customers');
  }

  products() {
    return this.http.get<Product[]>(GATEWAY + '/api/products');
  }

  addCustomer(name: string, city: string) {
    return this.http.post<Customer>(GATEWAY + '/api/customers', { name, city });
  }

  addProduct(name: string, price: number) {
    return this.http.post<Product>(GATEWAY + '/api/products', { name, price });
  }
}
