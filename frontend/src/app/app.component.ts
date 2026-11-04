import { Component } from '@angular/core';

import { PasswordCheckerComponent }
from './components/password-checker/password-checker.component';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [PasswordCheckerComponent],
  templateUrl: './app.component.html',
  styleUrl: './app.component.css'
})
export class AppComponent {}
