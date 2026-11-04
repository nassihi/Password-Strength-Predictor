import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class PasswordService {

  apiUrl = 'http://127.0.0.1:8000';

  constructor(private http: HttpClient) {}

  predict(password: string): Observable<any> {

    return this.http.post(
      `${this.apiUrl}/predict`,
      {
        password: password
      }
    );

  }

}