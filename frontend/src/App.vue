<template>
  <div id="app-layout" class="min-h-screen bg-slate-50 text-slate-900 flex flex-col font-sans antialiased">
    <!-- Navbar -->
    <header class="bg-slate-900 text-white shadow-md relative z-50">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex items-center justify-between h-16">
          
          <!-- Left: Brand & Nav Links -->
          <div class="flex items-center gap-8">
            <!-- Brand -->
            <div class="flex items-center gap-2 font-bold text-lg tracking-tight select-none cursor-pointer">
              <span class="text-2xl">🏈</span>
              <span class="bg-gradient-to-r from-sky-400 to-blue-200 bg-clip-text text-transparent">
                NFL Draft & Analytics
              </span>
            </div>

            <!-- Nav Links -->
            <nav class="hidden md:flex items-center gap-2">
              <!-- 1. Players & Prospects -->
              <a 
                href="#" 
                class="px-3 py-2 rounded-md text-sm font-semibold text-sky-400 bg-slate-800/80 hover:text-sky-300 transition-colors"
                @click.prevent
              >
                Players & Prospects
              </a>

              <!-- 2. College Dropdown -->
              <div 
                class="relative group"
                @mouseenter="openDropdown('college')"
                @mouseleave="closeDropdown('college')"
              >
                <button 
                  type="button"
                  class="flex items-center gap-1.5 px-3 py-2 rounded-md text-sm font-medium text-slate-300 hover:text-white hover:bg-slate-800 transition-colors cursor-pointer"
                  @click="toggleDropdown('college')"
                >
                  <span>College</span>
                  <span class="text-xs text-slate-400 group-hover:text-white group-hover:rotate-180 transition-transform duration-150">▾</span>
                </button>

                <!-- Dropdown Menu (pt-1 creates invisible bridge so hover never breaks) -->
                <div 
                  class="absolute left-0 top-full pt-1.5 z-50 min-w-48"
                  :class="activeDropdown === 'college' ? 'block' : 'hidden group-hover:block'"
                >
                  <div class="rounded-lg bg-slate-800 border border-slate-700/80 shadow-2xl py-1.5 backdrop-blur-sm">
                    <a 
                      href="#" 
                      class="flex items-center gap-2 px-4 py-2 text-sm text-slate-200 hover:bg-slate-700 hover:text-white transition-colors"
                      @click.prevent
                    >
                      <span>🎓</span>
                      <span>College Players</span>
                    </a>
                    <a 
                      href="#" 
                      class="flex items-center gap-2 px-4 py-2 text-sm text-slate-200 hover:bg-slate-700 hover:text-white transition-colors"
                      @click.prevent
                    >
                      <span>🏛️</span>
                      <span>College Teams</span>
                    </a>
                  </div>
                </div>
              </div>

              <!-- 3. NFL Dropdown -->
              <div 
                class="relative group"
                @mouseenter="openDropdown('nfl')"
                @mouseleave="closeDropdown('nfl')"
              >
                <button 
                  type="button"
                  class="flex items-center gap-1.5 px-3 py-2 rounded-md text-sm font-medium text-slate-300 hover:text-white hover:bg-slate-800 transition-colors cursor-pointer"
                  @click="toggleDropdown('nfl')"
                >
                  <span>NFL</span>
                  <span class="text-xs text-slate-400 group-hover:text-white group-hover:rotate-180 transition-transform duration-150">▾</span>
                </button>

                <!-- Dropdown Menu -->
                <div 
                  class="absolute left-0 top-full pt-1.5 z-50 min-w-52"
                  :class="activeDropdown === 'nfl' ? 'block' : 'hidden group-hover:block'"
                >
                  <div class="rounded-lg bg-slate-800 border border-slate-700/80 shadow-2xl py-1.5 backdrop-blur-sm">
                    <a 
                      href="#" 
                      class="flex items-center gap-2 px-4 py-2 text-sm text-slate-200 hover:bg-slate-700 hover:text-white transition-colors"
                      @click.prevent
                    >
                      <span>⚡</span>
                      <span>NFL Players & Free Agents</span>
                    </a>
                    <a 
                      href="#" 
                      class="flex items-center gap-2 px-4 py-2 text-sm text-slate-200 hover:bg-slate-700 hover:text-white transition-colors"
                      @click.prevent
                    >
                      <span>🛡️</span>
                      <span>NFL Teams</span>
                    </a>
                    <div class="my-1.5 border-t border-slate-700/80"></div>
                    <a 
                      href="#" 
                      class="flex items-center gap-2 px-4 py-2 text-sm text-slate-200 hover:bg-slate-700 hover:text-white transition-colors"
                      @click.prevent
                    >
                      <span>💰</span>
                      <span>Finances & Salary Cap</span>
                    </a>
                  </div>
                </div>
              </div>

              <!-- 4. Mock Draft -->
              <a 
                href="#" 
                class="px-3 py-2 rounded-md text-sm font-medium text-slate-300 hover:text-white hover:bg-slate-800 transition-colors"
                @click.prevent
              >
                Mock Draft
              </a>
            </nav>
          </div>

          <!-- Right: Search Bar Placeholder & Login Button -->
          <div class="flex items-center gap-3">
            <!-- Global Search Placeholder -->
            <div class="relative hidden sm:block">
              <input 
                type="text" 
                placeholder="Search players, teams..." 
                class="w-48 lg:w-60 pl-8 pr-8 py-1.5 bg-slate-800/90 border border-slate-700 rounded-lg text-xs text-slate-200 placeholder-slate-400 focus:outline-none focus:ring-1 focus:ring-sky-400 focus:border-sky-400 transition-all cursor-not-allowed opacity-85"
                disabled
                title="Global search coming soon"
              />
              <span class="absolute left-2.5 top-1.5 text-slate-400 text-xs">🔍</span>
              <span class="absolute right-2 top-1.5 text-[10px] bg-slate-700/80 text-slate-400 px-1.5 py-0.5 rounded border border-slate-600 font-mono select-none">/</span>
            </div>

            <button 
              type="button" 
              class="px-4 py-1.5 rounded-lg text-sm font-semibold text-white bg-blue-600 hover:bg-blue-500 shadow-sm hover:shadow transition-all duration-150 cursor-pointer"
              @click.prevent
            >
              Login
            </button>
          </div>

        </div>
      </div>
    </header>

    <!-- Main Content Area -->
    <main class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-8">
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
  },
  data() {
    return {
      activeDropdown: null
    }
  },
  methods: {
    toggleDropdown(name) {
      this.activeDropdown = this.activeDropdown === name ? null : name
    },
    openDropdown(name) {
      this.activeDropdown = name
    },
    closeDropdown(name) {
      if (this.activeDropdown === name) {
        this.activeDropdown = null
      }
    }
  }
}
</script>
