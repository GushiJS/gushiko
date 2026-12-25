/**
 * Gushi-Ko — Interacciones UI ligeras y accesibles
 */
(function () {
  'use strict';

  // 1. Menú móvil accesible
  const mobileToggle = document.querySelector('[data-mobile-toggle]');
  const mobileMenu = document.querySelector('[data-mobile-menu]');

  if (mobileToggle && mobileMenu) {
    const closeMenu = () => {
      mobileMenu.classList.remove('is-open');
      mobileToggle.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    };

    mobileToggle.addEventListener('click', () => {
      const isOpen = mobileMenu.classList.toggle('is-open');
      mobileToggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
      document.body.style.overflow = isOpen ? 'hidden' : '';
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && mobileMenu.classList.contains('is-open')) {
        closeMenu();
        mobileToggle.focus();
      }
    });

    mobileMenu.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', closeMenu);
    });
  }

  // 2. Aparición progresiva de secciones al entrar en pantalla
  const revealNodes = document.querySelectorAll('[data-reveal]');
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (prefersReduced || !('IntersectionObserver' in window)) {
    revealNodes.forEach((el) => el.classList.add('is-visible'));
  } else if (revealNodes.length > 0) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.1, rootMargin: '0px 0px -30px 0px' }
    );
    revealNodes.forEach((el) => observer.observe(el));
  }

  // 3. Filtros de portafolio
  const filterButtons = document.querySelectorAll('[data-filter-btn]');
  const projectCards = document.querySelectorAll('[data-project-card]');
  const emptyState = document.querySelector('[data-portfolio-empty]');

  if (filterButtons.length > 0 && projectCards.length > 0) {
    filterButtons.forEach((btn) => {
      btn.addEventListener('click', () => {
        const category = btn.getAttribute('data-filter-btn');

        filterButtons.forEach((b) => {
          b.classList.remove('is-active');
          b.setAttribute('aria-pressed', 'false');
        });
        btn.classList.add('is-active');
        btn.setAttribute('aria-pressed', 'true');

        let visibleCount = 0;
        projectCards.forEach((card) => {
          const cardCat = card.getAttribute('data-category');
          const matches = category === 'all' || cardCat === category;
          card.classList.toggle('is-hidden', !matches);
          if (matches) visibleCount += 1;
        });

        if (emptyState) {
          emptyState.hidden = visibleCount > 0;
        }
      });
    });
  }

  // 4. Opciones dinámicas de Tipo de Proyecto según Servicio seleccionado en /contacto/
  const serviceSelect = document.querySelector('[data-service-select]');
  const projectTypeSelect = document.querySelector('[data-project-type-select]');

  if (serviceSelect && projectTypeSelect) {
    const projectTypeMap = {
      'desarrollo-web': [
        'Sitio web corporativo',
        'Página profesional o emprendedor',
        'Catálogo digital',
        'Sitio web con formularios e integraciones',
      ],
      'sistemas-a-medida': [
        'Sistema de gestión interna',
        'Panel administrativo a medida',
        'Automatización de procesos y registros',
        'Aplicación web conectada a base de datos',
      ],
      'mantencion-web': [
        'Plan de mantenimiento preventivo',
        'Corrección de errores y actualizaciones',
        'Optimización de rendimiento y seguridad',
        'Soporte técnico evolutivo',
      ],
      'redes-sociales': [
        'Gestión integral de Instagram',
        'Planificación y calendario editorial',
        'Diseño de publicaciones y carruseles',
        'Edición de Reels e historias',
      ],
      otro: [
        'Asesoría digital integral',
        'Combinación de web y sistemas',
        'Otro requerimiento específico',
      ],
    };

    const syncProjectTypes = (preserveCurrent) => {
      const selectedService = serviceSelect.value || 'desarrollo-web';
      const options = projectTypeMap[selectedService] || projectTypeMap.otro;
      const currentVal = preserveCurrent ? projectTypeSelect.value : '';

      projectTypeSelect.innerHTML = '';
      options.forEach((optText) => {
        const opt = document.createElement('option');
        opt.value = optText;
        opt.textContent = optText;
        if (optText === currentVal) {
          opt.selected = true;
        }
        projectTypeSelect.appendChild(opt);
      });
    };

    syncProjectTypes(true);
    serviceSelect.addEventListener('change', () => syncProjectTypes(false));
  }

  // 5. Indicador de carga en envío de formulario de cotización
  const quoteForm = document.querySelector('[data-quote-form]');
  if (quoteForm) {
    quoteForm.addEventListener('submit', () => {
      const submitBtn = quoteForm.querySelector('[type="submit"]');
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = 'Validando solicitud...';
      }
    });
  }
})();
