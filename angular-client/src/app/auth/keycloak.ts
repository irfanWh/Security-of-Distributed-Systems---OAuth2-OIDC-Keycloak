import { inject, InjectionToken } from '@angular/core';
import { HttpInterceptorFn } from '@angular/common/http';
import Keycloak from 'keycloak-js';
import { from, switchMap, throwError, catchError } from 'rxjs';

export const KEYCLOAK = new InjectionToken<Keycloak>('keycloak');
export const GATEWAY = 'http://127.0.0.1:8889';

export const hasRole = (client: Keycloak, role: string): boolean =>
  client.realmAccess?.roles?.includes(role) ?? false;

export const canWrite = (client: Keycloak): boolean => hasRole(client, 'LAB_ADMIN');

export const jwtInterceptor: HttpInterceptorFn = (request, next) => {
  const client = inject(KEYCLOAK);
  if (!request.url.startsWith(GATEWAY + '/')) {
    return next(request);
  }
  // Refresh before issuing a request; only send JWT to the trusted local gateway.
  return from(client.updateToken(30)).pipe(
    switchMap(() => {
      if (!client.token) {
        return throwError(() => new Error('Session expirée. Reconnectez-vous.'));
      }
      return next(request.clone({
        setHeaders: { Authorization: 'Bearer ' + client.token },
      }));
    }),
    catchError((error) => {
      if (error?.status === 401) {
        void client.login();
      }
      return throwError(() => error);
    }),
  );
};
