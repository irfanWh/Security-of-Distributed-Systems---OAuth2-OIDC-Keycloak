import { inject } from '@angular/core';
import { CanActivateFn, Router, Routes } from '@angular/router';
import { KEYCLOAK, canWrite } from './auth/keycloak';
import { Dashboard } from './pages/dashboard';
import { Admin } from './pages/admin';
import { Denied } from './pages/denied';

export const sessionGuard: CanActivateFn = () => {
  const keycloak = inject(KEYCLOAK);
  if (keycloak.authenticated) return true;
  void keycloak.login();
  return false;
};

export const adminGuard: CanActivateFn = () => {
  const keycloak = inject(KEYCLOAK);
  return canWrite(keycloak) ? true : inject(Router).createUrlTree(['/denied']);
};

export const routes: Routes = [
  { path: '', component: Dashboard, canActivate: [sessionGuard], title: 'Overview | AuthLab' },
  { path: 'admin', component: Admin, canActivate: [sessionGuard, adminGuard], title: 'Administration | AuthLab' },
  { path: 'denied', component: Denied, title: 'Accès refusé | AuthLab' },
  { path: '**', redirectTo: '' },
];
