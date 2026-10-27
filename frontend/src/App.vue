<template>
  <div id="app-layout">
    <nav class="navbar">
      <div class="nav-brand">
        <span class="logo-icon">🏈</span>
        <span class="brand-name">NFL Draft & Analytics</span>
      </div>
      <div class="nav-links">
        <a href="#" class="nav-link active">Players & Prospects</a>
        <a href="#" class="nav-link disabled" title="Coming soon">Mock Draft</a>
        <a href="#" class="nav-link disabled" title="Coming soon">Salary Cap</a>
      </div>
    </nav>

    <main class="main-content">
      <PlayerTable />
    </main>
  </div>
</template>

<script>
import PlayerTable from './components/PlayerTable.vue'

export default {
  name: 'App',
  components: {
    PlayerTable
  }
}
</script>

<style>
/* Reset body constraints from default Vite template */
body {
  margin: 0;
  display: block !important;
  place-items: initial !important;
  min-width: 100%;
  min-height: 100vh;
  background-color: #f8fafc;
  color: #1e293b;
}

#app {
  max-width: 100% !important;
  margin: 0 !important;
  padding: 0 !important;
  text-align: left !important;
}

#app-layout {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.navbar {
  background-color: #0f172a;
  color: #ffffff;
  padding: 0.85rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.2);
}

.nav-brand {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-weight: 700;
  font-size: 1.15rem;
  letter-spacing: -0.01em;
}

.logo-icon {
  font-size: 1.25rem;
}

.nav-links {
  display: flex;
  gap: 1.5rem;
}

.nav-link {
  color: #94a3b8;
  text-decoration: none;
  font-size: 0.9rem;
  font-weight: 500;
  transition: color 0.15s ease;
}

.nav-link:hover:not(.disabled) {
  color: #ffffff;
}

.nav-link.active {
  color: #38bdf8;
  font-weight: 600;
}

.nav-link.disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.main-content {
  flex: 1;
  padding: 2rem;
  max-width: 1300px;
  width: 100%;
  margin: 0 auto;
  box-sizing: border-box;
}
</style>
