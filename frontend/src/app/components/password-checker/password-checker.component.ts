import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { PasswordService } from '../../services/password.service';

@Component({
  selector: 'app-password-checker',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './password-checker.component.html'
})
export class PasswordCheckerComponent {

  password = '';
  result = '';

  constructor(private service: PasswordService) {}

  predict() {
    this.service.predict(this.password)
      .subscribe((res: any) => {
        this.result = res.strength;
      });
  }
  showPassword: boolean = false;
isLoading: boolean = false;
errorMessage: string = '';

get hasNumber(): boolean {
  return /\d/.test(this.password);
}

get hasSymbol(): boolean {
  return /[^a-zA-Z0-9]/.test(this.password);
}
}