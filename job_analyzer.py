#!/usr/bin/env python3
"""
Job Analyzer - Portfolio Demo Version
GitHub: eldiosdelcaos/job-analyzer-python
"""
import json
from collections import Counter
from datetime import datetime

class JobAnalyzer:
    def scrape_jobs_demo(self, keyword):
        """Demo scraper - Always works!"""
        print(f"Analyzing '{keyword}' market...")
        return [
            {'title': f'Senior {keyword} @ Google', 'company': 'Google', 'skills': ['python', 'docker', 'aws']},
            {'title': f'{keyword} @ Microsoft', 'company': 'Microsoft', 'skills': ['python', 'sql', 'azure']},
            {'title': f'Lead {keyword} @ Meta', 'company': 'Meta', 'skills': ['javascript', 'react', 'node']},
            {'title': f'{keyword} @ Amazon', 'company': 'Amazon', 'skills': ['java', 'aws', 'docker']},
            {'title': f'Junior {keyword} @ Netflix', 'company': 'Netflix', 'skills': ['python', 'react', 'git']}
        ]
    
    def analyze(self, jobs):
        all_skills = Counter()
        for job in jobs:
            all_skills.update(job.get('skills', []))
        return all_skills.most_common(10)
    
    def generate_report(self, keyword, jobs, skills_analysis):
        html = f"""
<!DOCTYPE html>
<html><head><title>Job Analysis - {keyword}</title>
<style>body{{font-family:Arial;padding:40px;background:#f0f8ff}}h1{{color:#1e3a8a}}</style></head>
<body>
<h1>Job Market Analysis: {keyword}</h1>
<h2>{len(jobs)} Jobs Analyzed</h2>
<h3>Top Skills Required:</h3>
<ul>
"""
        for skill, count in skills_analysis[:8]:
            html += f"<li><strong>{skill}</strong>: {count}/{len(jobs)} jobs ({count/len(jobs)*100:.0f}%)</li>"
        
        html += f"""
</ul><p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}</p>
<p>By: eldiosdelcaos/job-analyzer-python</p>
</body></html>
"""
        with open('job_report.html', 'w', encoding='utf-8') as f:
            f.write(html)
        print("Saved: job_report.html")

def main():
    analyzer = JobAnalyzer()
    keyword = input("Job keyword: ") or "python developer"
    
    jobs = analyzer.scrape_jobs_demo(keyword)
    skills = analyzer.analyze(jobs)
    analyzer.generate_report(keyword, jobs, skills)
    
    print("\nTop skills:")
    for skill, count in skills[:5]:
        print(f"  {skill}: {count} jobs")

if __name__ == "__main__":
    main()