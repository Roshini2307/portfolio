/* ============================================
   ROSHINI J.B — PORTFOLIO  |  main.js
============================================ */

const API = 'http://localhost:5000/api';

// ---- NAVBAR SCROLL ----
const navbar = document.getElementById('navbar');
window.addEventListener('scroll', () => {
  navbar.classList.toggle('scrolled', window.scrollY > 40);
});

// ---- HAMBURGER MENU ----
const hamburger = document.getElementById('hamburger');
const navLinks  = document.querySelector('.nav-links');
hamburger.addEventListener('click', () => {
  navLinks.classList.toggle('open');
});
navLinks.querySelectorAll('a').forEach(link => {
  link.addEventListener('click', () => navLinks.classList.remove('open'));
});

// ---- SCROLL REVEAL ----
const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach(e => { if (e.isIntersecting) e.target.classList.add('visible'); });
}, { threshold: 0.12 });

function addReveal(selector) {
  document.querySelectorAll(selector).forEach(el => {
    el.classList.add('reveal');
    revealObserver.observe(el);
  });
}

// ============================================
//  SKILLS
// ============================================
async function loadSkills() {
  const container = document.getElementById('skills-container');
  try {
    const res  = await fetch(`${API}/skills`);
    const data = await res.json();

    // Group by category
    const grouped = data.reduce((acc, skill) => {
      if (!acc[skill.category]) acc[skill.category] = [];
      acc[skill.category].push(skill);
      return acc;
    }, {});

    container.innerHTML = Object.entries(grouped).map(([cat, skills]) => `
      <div class="skill-category reveal">
        <h3>${cat}</h3>
        <div class="skill-tags">
          ${skills.map(s => `
            <div class="skill-tag">
              <span class="skill-name">${s.name}</span>
              <div class="skill-bar-outer">
                <div class="skill-bar-inner" data-level="${s.level}" style="width:0%"></div>
              </div>
            </div>
          `).join('')}
        </div>
      </div>
    `).join('');

    // Animate skill bars on scroll
    const barObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.querySelectorAll('.skill-bar-inner').forEach(bar => {
            bar.style.width = bar.dataset.level + '%';
          });
          barObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.3 });

    document.querySelectorAll('.skill-category').forEach(cat => barObserver.observe(cat));
    addReveal('.skill-category');

  } catch (err) {
    container.innerHTML = `<p style="color:var(--muted)">Could not load skills. Make sure the server is running.</p>`;
    console.error('Skills fetch error:', err);
  }
}

// ============================================
//  PROJECTS
// ============================================
async function loadProjects() {
  const container = document.getElementById('projects-container');
  try {
    const res  = await fetch(`${API}/projects`);
    const data = await res.json();

    container.innerHTML = data.map(p => {
      const techs = p.technologies.split(',').map(t => t.trim());
      return `
        <div class="project-card reveal">
          <span class="project-category">${p.category}</span>
          <h3>${p.title}</h3>
          <p>${p.description}</p>
          <div class="project-tech">
            ${techs.map(t => `<span class="tech-badge">${t}</span>`).join('')}
          </div>
          <div class="project-links">
            ${p.github_url ? `<a class="project-link" href="${p.github_url}" target="_blank">↗ GitHub</a>` : ''}
            ${p.live_url   ? `<a class="project-link" href="${p.live_url}" target="_blank">↗ Live Demo</a>` : ''}
          </div>
        </div>
      `;
    }).join('');

    addReveal('.project-card');
  } catch (err) {
    container.innerHTML = `<p style="color:var(--muted)">Could not load projects. Make sure the server is running.</p>`;
    console.error('Projects fetch error:', err);
  }
}

// ============================================
//  INTERNSHIPS
// ============================================
async function loadInternships() {
  const container = document.getElementById('internships-container');
  try {
    const res  = await fetch(`${API}/internships`);
    const data = await res.json();

    container.innerHTML = data.map(i => `
      <div class="timeline-item reveal">
        <div class="timeline-dot"></div>
        <div class="timeline-header">
          <h3>${i.role}</h3>
          <span class="timeline-duration">${i.duration}</span>
        </div>
        <p class="timeline-company">${i.company}</p>
        <p class="timeline-desc">${i.description}</p>
      </div>
    `).join('');

    addReveal('.timeline-item');
  } catch (err) {
    container.innerHTML = `<p style="color:var(--muted)">Could not load experience. Make sure the server is running.</p>`;
    console.error('Internships fetch error:', err);
  }
}

// ============================================
//  CONTACT FORM
// ============================================
const contactForm = document.getElementById('contact-form');
const formStatus  = document.getElementById('form-status');

contactForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  const btn = contactForm.querySelector('button[type="submit"]');
  btn.textContent = 'Sending…';
  btn.disabled = true;
  formStatus.textContent = '';
  formStatus.className = 'form-status';

  const payload = {
    name:    document.getElementById('name').value.trim(),
    email:   document.getElementById('email').value.trim(),
    message: document.getElementById('message').value.trim()
  };

  try {
    const res  = await fetch(`${API}/contact`, {
      method:  'POST',
      headers: { 'Content-Type': 'application/json' },
      body:    JSON.stringify(payload)
    });
    const data = await res.json();

    if (data.success) {
      formStatus.textContent = '✓ Message sent! I\'ll get back to you soon.';
      contactForm.reset();
    } else {
      throw new Error(data.error || 'Unknown error');
    }
  } catch (err) {
    formStatus.textContent = '✗ Failed to send. Please email directly at jbroshini07@gmail.com';
    formStatus.classList.add('error');
    console.error('Contact error:', err);
  } finally {
    btn.textContent = 'Send Message';
    btn.disabled = false;
  }
});

// ============================================
//  INIT
// ============================================
document.addEventListener('DOMContentLoaded', () => {
  loadSkills();
  loadProjects();
  loadInternships();

  // Reveal static sections
  addReveal('.about-text');
  addReveal('.about-stats');
  addReveal('.stat-card');
  addReveal('.contact-info');
  addReveal('.contact-form');
});
