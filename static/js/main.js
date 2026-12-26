/**
 * Gushi-Ko — Interacciones UI ligeras y accesibles
 */
(function () {
  'use strict';

  // 0. Pantalla de bienvenida única por sesión + aviso de cookies
  const introEl = document.getElementById('gushiko-intro');
  const privacyNotice = document.getElementById('gk-privacy-notice');

  const getCookie = (name) => {
    const match = document.cookie.match(new RegExp('(?:^|; )' + name + '=([^;]*)'));
    return match ? decodeURIComponent(match[1]) : null;
  };

  const setConsentCookie = (value) => {
    const secureFlag = window.location.protocol === 'https:' ? '; Secure' : '';
    document.cookie =
      'gushiko_cookie_consent=' +
      encodeURIComponent(value) +
      '; max-age=15552000; path=/; SameSite=Lax' +
      secureFlag;
    try {
      localStorage.setItem('gushiko_cookie_consent', value);
    } catch (e) {}
  };

  const showPrivacyNoticeIfNeeded = () => {
    if (!privacyNotice) return;
    let stored = getCookie('gushiko_cookie_consent');
    if (!stored) {
      try {
        stored = localStorage.getItem('gushiko_cookie_consent');
      } catch (e) {}
    }
    if (!stored) {
      privacyNotice.removeAttribute('hidden');
      privacyNotice.classList.add('is-visible');
    }
  };

  if (privacyNotice) {
    const acceptBtn = privacyNotice.querySelector('[data-gk-accept]');
    const rejectBtn = privacyNotice.querySelector('[data-gk-reject]');
    const dismissNotice = (choice) => {
      setConsentCookie(choice);
      privacyNotice.classList.remove('is-visible');
      privacyNotice.setAttribute('hidden', 'hidden');
    };
    if (acceptBtn) acceptBtn.addEventListener('click', () => dismissNotice('accepted'));
    if (rejectBtn) rejectBtn.addEventListener('click', () => dismissNotice('rejected'));
  }

  if (introEl && document.documentElement.classList.contains('has-intro')) {
    const finishIntro = () => {
      introEl.classList.add('is-leaving');
      window.setTimeout(() => {
        document.documentElement.classList.remove('has-intro');
        introEl.setAttribute('hidden', 'hidden');
        showPrivacyNoticeIfNeeded();
      }, 340);
    };
    window.setTimeout(finishIntro, 1080);
    // Respaldo de seguridad para nunca bloquear la página
    window.setTimeout(() => {
      document.documentElement.classList.remove('has-intro');
      introEl.setAttribute('hidden', 'hidden');
      showPrivacyNoticeIfNeeded();
    }, 2200);
  } else {
    showPrivacyNoticeIfNeeded();
  }

  // 0.1 Encabezado al desplazarse e indicador de progreso de scroll
  const headerEl = document.querySelector('[data-site-header]');
  const progressEl = document.querySelector('[data-scroll-progress]');

  const onScroll = () => {
    const scrollY = window.scrollY || window.pageYOffset || 0;
    if (headerEl) {
      headerEl.classList.toggle('is-scrolled', scrollY > 12);
    }
    if (progressEl) {
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      const ratio = docHeight > 0 ? Math.min(1, Math.max(0, scrollY / docHeight)) : 0;
      progressEl.style.transform = 'scaleX(' + ratio.toFixed(4) + ')';
    }
  };

  if (headerEl || progressEl) {
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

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
