<template>
  <div class="space-y-6">
    <!-- Header Section -->
    <div class="bg-white rounded-xl border border-slate-200 p-6 shadow-xs">
      <div>
        <div class="flex items-center gap-2">
          <span class="text-2xl">🏈</span>
          <h1 class="text-2xl font-bold text-slate-900">NFL Teams</h1>
        </div>
        <p class="text-sm text-slate-500 mt-1">
          Complete directory of all 32 NFL franchises, conference alignments, division standings, and 2026 records.
        </p>
      </div>

      <!-- Controls: Conference, Division, and Search -->
      <div class="mt-6 pt-5 border-t border-slate-100 flex flex-col lg:flex-row lg:items-center justify-between gap-3">
        <div class="flex flex-wrap items-center gap-2.5">
          <!-- Conference Toggle -->
          <div class="inline-flex rounded-lg border border-slate-200 p-0.5 bg-slate-50 text-xs font-semibold">
            <button
              v-for="conf in ['ALL', 'AFC', 'NFC']"
              :key="conf"
              type="button"
              @click="selectedConference = conf"
              :class="[
                'px-3 py-1.5 rounded-md transition-all cursor-pointer',
                selectedConference === conf
                  ? 'bg-white text-slate-900 shadow-xs font-bold'
                  : 'text-slate-600 hover:text-slate-900'
              ]"
            >
              {{ conf === 'ALL' ? 'All Conferences' : conf }}
            </button>
          </div>

          <!-- Division Filter Dropdown -->
          <div class="relative">
            <select
              v-model="selectedDivision"
              class="bg-white border border-slate-300 rounded-lg text-xs font-medium text-slate-700 pl-3 pr-8 py-1.5 focus:outline-none focus:ring-2 focus:ring-blue-500 shadow-xs cursor-pointer appearance-none"
              aria-label="Filter by Division"
            >
              <option value="">All Divisions</option>
              <option v-for="div in availableDivisions" :key="div" :value="div">
                {{ div }}
              </option>
            </select>
            <span class="pointer-events-none absolute right-2.5 top-2 text-[10px] text-slate-400">▾</span>
          </div>
        </div>

        <!-- Search Bar -->
        <div class="relative w-full lg:w-72">
          <input
            v-model="searchQuery"
            type="text"
            placeholder="Search team, city, or code..."
            class="w-full bg-white border border-slate-300 rounded-lg text-xs text-slate-800 pl-8 pr-3 py-1.5 focus:outline-none focus:ring-2 focus:ring-blue-500 shadow-xs placeholder-slate-400"
          />
          <span class="absolute left-2.5 top-2 text-xs text-slate-400">🔍</span>
          <button
            v-if="searchQuery"
            @click="searchQuery = ''"
            type="button"
            class="absolute right-2.5 top-1.5 text-xs text-slate-400 hover:text-slate-600 cursor-pointer"
          >
            ×
          </button>
        </div>
      </div>

      <!-- Active Filters Tag Strip -->
      <div v-if="selectedConference !== 'ALL' || selectedDivision || searchQuery" class="mt-3 flex items-center gap-2 text-xs text-slate-500">
        <span class="font-medium">Active filters:</span>
        <span v-if="selectedConference !== 'ALL'" class="inline-flex items-center gap-1 bg-slate-100 px-2 py-0.5 rounded text-slate-700 border border-slate-200">
          Conference: {{ selectedConference }}
          <button @click="selectedConference = 'ALL'" class="text-slate-400 hover:text-slate-700 cursor-pointer">×</button>
        </span>
        <span v-if="selectedDivision" class="inline-flex items-center gap-1 bg-slate-100 px-2 py-0.5 rounded text-slate-700 border border-slate-200">
          Division: {{ selectedDivision }}
          <button @click="selectedDivision = ''" class="text-slate-400 hover:text-slate-700 cursor-pointer">×</button>
        </span>
        <span v-if="searchQuery" class="inline-flex items-center gap-1 bg-slate-100 px-2 py-0.5 rounded text-slate-700 border border-slate-200">
          "{{ searchQuery }}"
          <button @click="searchQuery = ''" class="text-slate-400 hover:text-slate-700 cursor-pointer">×</button>
        </span>
        <button @click="resetFilters" class="ml-auto text-blue-600 hover:underline font-medium cursor-pointer">
          Reset all
        </button>
      </div>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="bg-white rounded-xl border border-slate-200 p-12 text-center shadow-xs">
      <div class="w-8 h-8 border-3 border-slate-200 border-t-blue-600 rounded-full animate-spin mx-auto mb-3"></div>
      <p class="text-sm font-medium text-slate-500">Loading NFL franchises from database...</p>
    </div>

    <!-- Error State -->
    <div v-else-if="error" class="bg-red-50 border border-red-200 rounded-xl p-8 text-center text-red-800 shadow-xs">
      <p class="font-medium">⚠️ {{ error }}</p>
      <button
        @click="fetchTeams"
        type="button"
        class="mt-3 px-4 py-1.5 bg-red-600 hover:bg-red-700 text-white rounded-lg text-xs font-semibold cursor-pointer transition-colors shadow-xs"
      >
        Retry
      </button>
    </div>

    <!-- Empty State -->
    <div v-else-if="filteredTeams.length === 0" class="bg-white rounded-xl border border-slate-200 p-12 text-center text-slate-500 shadow-xs">
      <p class="text-sm">No NFL teams found matching your filters.</p>
      <button
        @click="resetFilters"
        type="button"
        class="mt-3 px-3 py-1 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-md text-xs font-medium cursor-pointer transition-colors"
      >
        Clear filters
      </button>
    </div>

    <!-- Standard Teams Table -->
    <div v-else class="bg-white rounded-xl border border-slate-200 shadow-xs overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse text-sm">
          <thead>
            <tr class="bg-slate-50/80 border-b border-slate-200 text-xs font-semibold text-slate-600 uppercase tracking-wider select-none">
              <!-- Team Name & Logo -->
              <th @click="sortBy('full_name')" class="py-3 px-4 cursor-pointer hover:bg-slate-100 transition-colors">
                <div class="flex items-center gap-1.5">
                  <span>Team</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('full_name') }}</span>
                </div>
              </th>

              <!-- Conference -->
              <th @click="sortBy('conference')" class="py-3 px-4 cursor-pointer hover:bg-slate-100 transition-colors">
                <div class="flex items-center gap-1.5">
                  <span>Conf</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('conference') }}</span>
                </div>
              </th>

              <!-- Division -->
              <th @click="sortBy('division')" class="py-3 px-4 cursor-pointer hover:bg-slate-100 transition-colors">
                <div class="flex items-center gap-1.5">
                  <span>Division</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('division') }}</span>
                </div>
              </th>

              <!-- Record (W-L-T) -->
              <th @click="sortBy('wins')" class="py-3 px-4 text-center cursor-pointer hover:bg-slate-100 transition-colors">
                <div class="flex items-center justify-center gap-1.5">
                  <span>Record</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('wins') }}</span>
                </div>
              </th>

              <!-- Win Percentage -->
              <th @click="sortBy('win_percentage')" class="py-3 px-4 text-center cursor-pointer hover:bg-slate-100 transition-colors">
                <div class="flex items-center justify-center gap-1.5">
                  <span>Win %</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('win_percentage') }}</span>
                </div>
              </th>

              <!-- Home City / Venue Info -->
              <th class="py-3 px-4 text-right">
                <span>Location</span>
              </th>
            </tr>
          </thead>

          <tbody class="divide-y divide-slate-100">
            <tr
              v-for="team in filteredTeams"
              :key="team.abbreviation"
              class="hover:bg-slate-50/80 transition-colors group"
            >
              <!-- Team Identity -->
              <td class="py-3 px-4">
                <div class="flex items-center gap-3">
                  <!-- Team Color Badge / Logo Swatch -->
                  <div
                    class="w-7 h-7 rounded-full flex items-center justify-center text-[10px] font-black text-white shrink-0 shadow-xs border border-white"
                    :style="{ backgroundColor: team.primary_color || '#1e293b' }"
                  >
                    {{ team.abbreviation }}
                  </div>

                  <div>
                    <router-link
                      :to="'/nfl/teams/' + team.abbreviation"
                      class="font-bold text-slate-900 hover:text-blue-600 hover:underline transition-colors block"
                    >
                      {{ team.full_name }}
                    </router-link>
                    <div class="text-[11px] text-slate-400 font-mono">
                      {{ team.abbreviation }}
                    </div>
                  </div>
                </div>
              </td>

              <!-- Conference Badge -->
              <td class="py-3 px-4">
                <span
                  :class="[
                    'inline-block px-2 py-0.5 rounded text-xs font-bold border',
                    team.conference === 'AFC'
                      ? 'bg-red-50 text-red-700 border-red-200/70'
                      : 'bg-blue-50 text-blue-700 border-blue-200/70'
                  ]"
                >
                  {{ team.conference }}
                </span>
              </td>

              <!-- Division Badge -->
              <td class="py-3 px-4 text-slate-700 font-medium text-xs">
                {{ team.division }}
              </td>

              <!-- Current Record -->
              <td class="py-3 px-4 text-center font-bold text-slate-900">
                <span class="inline-block px-2 py-0.5 bg-slate-100 rounded text-xs">
                  {{ team.record }}
                </span>
              </td>

              <!-- Win Percentage -->
              <td class="py-3 px-4 text-center font-mono text-xs text-slate-600">
                {{ team.win_percentage_display || '.000' }}
              </td>

              <!-- City / State Location -->
              <td class="py-3 px-4 text-right text-xs text-slate-500">
                {{ team.city }}
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Footer Record Count -->
      <div class="bg-slate-50/60 px-4 py-2.5 border-t border-slate-200 text-xs text-slate-500 flex items-center justify-between">
        <span>Showing <strong>{{ filteredTeams.length }}</strong> of <strong>{{ teams.length }}</strong> teams</span>
        <span class="text-slate-400">2026 NFL Regular Season</span>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../api'

export default {
  name: 'NFLTeamsView',
  data() {
    return {
      teams: [],
      loading: false,
      error: null,
      selectedConference: 'ALL',
      selectedDivision: '',
      searchQuery: '',
      sortKey: 'wins',
      sortAsc: false
    }
  },
  computed: {
    availableDivisions() {
      const allDivs = [
        'AFC East', 'AFC North', 'AFC South', 'AFC West',
        'NFC East', 'NFC North', 'NFC South', 'NFC West'
      ]
      if (this.selectedConference === 'AFC') {
        return allDivs.filter(d => d.startsWith('AFC'))
      } else if (this.selectedConference === 'NFC') {
        return allDivs.filter(d => d.startsWith('NFC'))
      }
      return allDivs
    },
    filteredTeams() {
      let list = [...this.teams]

      // Filter by Conference
      if (this.selectedConference !== 'ALL') {
        list = list.filter(t => t.conference === this.selectedConference)
      }

      // Filter by Division
      if (this.selectedDivision) {
        list = list.filter(t => t.division === this.selectedDivision)
      }

      // Filter by Search Query
      if (this.searchQuery.trim()) {
        const q = this.searchQuery.trim().toLowerCase()
        list = list.filter(t =>
          (t.full_name && t.full_name.toLowerCase().includes(q)) ||
          (t.city && t.city.toLowerCase().includes(q)) ||
          (t.name && t.name.toLowerCase().includes(q)) ||
          (t.abbreviation && t.abbreviation.toLowerCase().includes(q)) ||
          (t.division && t.division.toLowerCase().includes(q))
        )
      }

      // Sort
      list.sort((a, b) => {
        let valA = a[this.sortKey]
        let valB = b[this.sortKey]

        if (this.sortKey === 'full_name' || this.sortKey === 'division' || this.sortKey === 'conference') {
          valA = (valA || '').toString().toLowerCase()
          valB = (valB || '').toString().toLowerCase()
          return this.sortAsc ? valA.localeCompare(valB) : valB.localeCompare(valA)
        }

        // Numeric comparison (wins, win_percentage)
        valA = Number(valA) || 0
        valB = Number(valB) || 0
        return this.sortAsc ? valA - valB : valB - valA
      })

      return list
    }
  },
  watch: {
    selectedConference() {
      // If selected division doesn't match new conference, reset division filter
      if (this.selectedDivision && this.selectedConference !== 'ALL') {
        if (!this.selectedDivision.startsWith(this.selectedConference)) {
          this.selectedDivision = ''
        }
      }
    }
  },
  mounted() {
    this.fetchTeams()
  },
  methods: {
    async fetchTeams() {
      this.loading = true
      this.error = null
      try {
        const res = await api.get('/teams/nfl/')
        this.teams = Array.isArray(res.data) ? res.data : (res.data?.results || [])
      } catch (err) {
        console.error('Failed to load NFL teams:', err)
        this.error = 'Unable to connect to teams database. Please ensure backend is running.'
      } finally {
        this.loading = false
      }
    },
    sortBy(key) {
      if (this.sortKey === key) {
        this.sortAsc = !this.sortAsc
      } else {
        this.sortKey = key
        // By default, sort wins and win_percentage descending, names ascending
        this.sortAsc = (key === 'full_name' || key === 'division' || key === 'conference')
      }
    },
    getSortIndicator(key) {
      if (this.sortKey !== key) return '↕'
      return this.sortAsc ? '▲' : '▼'
    },
    resetFilters() {
      this.selectedConference = 'ALL'
      this.selectedDivision = ''
      this.searchQuery = ''
    }
  }
}
</script>
