/**
 * Student Management System
 * Mobile sidebar navigation.
 */
(() => {
    'use strict';

    const body = document.body;
    const sidebar = document.getElementById('sidebar');
    const toggleButton = document.querySelector('[data-sidebar-toggle]');
    const closeButton = document.querySelector('[data-sidebar-close]');
    const overlay = document.querySelector('[data-sidebar-overlay]');
    const desktopQuery = window.matchMedia('(min-width: 1025px)');

    if (!sidebar || !toggleButton || !closeButton || !overlay) {
        return;
    }

    const isOpen = () => body.classList.contains('sidebar-open');

    const setSidebarState = (open) => {
        body.classList.toggle('sidebar-open', open);
        toggleButton.setAttribute('aria-expanded', String(open));
    };

    const openSidebar = () => {
        setSidebarState(true);
        closeButton.focus();
    };

    const closeSidebar = (restoreFocus = false) => {
        setSidebarState(false);

        if (restoreFocus && !desktopQuery.matches) {
            toggleButton.focus();
        }
    };

    toggleButton.addEventListener('click', () => {
        if (isOpen()) {
            closeSidebar(true);
        } else {
            openSidebar();
        }
    });

    closeButton.addEventListener('click', () => closeSidebar(true));
    overlay.addEventListener('click', () => closeSidebar(true));

    sidebar.querySelectorAll('a').forEach((link) => {
        link.addEventListener('click', () => {
            if (!desktopQuery.matches) {
                closeSidebar();
            }
        });
    });

    document.addEventListener('keydown', (event) => {
        if (event.key === 'Escape' && isOpen()) {
            closeSidebar(true);
        }
    });

    desktopQuery.addEventListener('change', (event) => {
        if (event.matches) {
            setSidebarState(false);
        }
    });
})();
