import { Component, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient, HttpClientModule } from '@angular/common/http';
import { AnyARecord } from 'node:dns';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule, HttpClientModule],
  templateUrl: './app.component.html',
  styleUrl: './app.component.css'
})

export class AppComponent {
  resume = "";
  job = "";
  result: any = null;
  loading = false;
  errorMessage = "";
  isUploadingPdf = false;

  constructor(private http: HttpClient, private cdr: ChangeDetectorRef) {}

  analyse() {
    if (!this.resume.trim() || !this.job.trim()) {
      this.errorMessage = 'Please provide both a resume and a job description.';
      return;
    }

    this.loading = true;
    this.errorMessage = '';
    this.result = null;

    this.http.post<any>('http://127.0.0.1:8000/analyse', {
      resume: this.resume,
      job: this.job
    }).subscribe({
      next: (res) => {
        this.result = JSON.parse(JSON.stringify(res)); 
        this.loading = false;
        
        this.cdr.detectChanges();
      },
      error: (err) => {
        this.errorMessage = 'Failed to analyze data. Server might be down.';
        this.loading = false;
        this.cdr.detectChanges();
      }
    });
  }

  onFileSelected(event: any) {
    const file: File = event.target.files[0];

    if (file) {
      if (!file.name.toLowerCase().endsWith(".pdf")) {
        this.errorMessage = "Only PDF files can be uploaded!"
        return
      }

      this.isUploadingPdf = true;
      this.errorMessage = "";

      const formData = new FormData();
      formData.append("file", file);

      this.http.post<any>("http://127.0.0.1:8000/extract_pdf", formData).subscribe({
        next: (res) => {
          this.resume = res.text;
          this.isUploadingPdf = false;
          this.cdr.detectChanges();
        },
        error: (err) => {
          console.error("PDF upload error: ", err);
          this.errorMessage = err.error?.detail || "Error during PDF upload!";
          this.isUploadingPdf = false;
          this.cdr.detectChanges();
        }
      });
    }
  }
}