<template>
  <div class="space-y-6">
    <!-- Header Section -->
    <div class="bg-white rounded-xl border border-slate-200 p-6 shadow-xs">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="text-2xl">🎓</span>
            <h1 class="text-2xl font-bold text-slate-900">College Football Programs</h1>
          </div>
          <p class="text-sm text-slate-500 mt-1">
            Collegiate athletic programs, AP Top 25 rankings, conference standings, and 2026 overall records.
          </p>
        </div>

        <!-- Quick Summary Stats -->
        <div class="flex items-center gap-2 text-xs">
          <span class="bg-slate-100 text-slate-700 font-semibold px-2.5 py-1 rounded-md border border-slate-200">
            {{ colleges.length }} Programs
          </span>
          <span class="bg-emerald-50 text-emerald-800 font-semibold px-2.5 py-1 rounded-md border border-emerald-200/60">
            FBS Division I
          </span>
        </div>
      </div>

      <!-- Controls: Ranked Filter, Conference, and Search -->
      <div class="mt-6 pt-5 border-t border-slate-100 flex flex-col lg:flex-row lg:items-center justify-between gap-3">
        <div class="flex flex-wrap items-center gap-2.5">
          <!-- Ranked Toggle -->
          <div class="inline-flex rounded-lg border border-slate-200 p-0.5 bg-slate-50 text-xs font-semibold">
            <button
              type="button"
              @click="onlyRanked = false"
              :class="[
                'px-3 py-1.5 rounded-md transition-all cursor-pointer',
                !onlyRanked
                  ? 'bg-white text-slate-900 shadow-xs font-bold'
                  : 'text-slate-600 hover:text-slate-900'
              ]"
            >
              All Programs
            </button>
            <button
              type="button"
              @click="onlyRanked = true"
              :class="[
                'px-3 py-1.5 rounded-md transition-all cursor-pointer',
                onlyRanked
                  ? 'bg-white text-slate-900 shadow-xs font-bold'
                  : 'text-slate-600 hover:text-slate-900'
              ]"
            >
              🏆 Top 25 Ranked
            </button>
          </div>

          <!-- Conference Filter Dropdown -->
          <div class="relative">
            <select
              v-model="selectedConference"
              class="bg-white border border-slate-300 rounded-lg text-xs font-medium text-slate-700 pl-3 pr-8 py-1.5 focus:outline-none focus:ring-2 focus:ring-blue-500 shadow-xs cursor-pointer appearance-none"
              aria-label="Filter by Conference"
            >
              <option value="">All Conferences</option>
              <option v-for="conf in availableConferences" :key="conf" :value="conf">
                {{ conf }}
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
            placeholder="Search school, mascot, or conference..."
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
      <div v-if="onlyRanked || selectedConference || searchQuery" class="mt-3 flex items-center gap-2 text-xs text-slate-500">
        <span class="font-medium">Active filters:</span>
        <span v-if="onlyRanked" class="inline-flex items-center gap-1 bg-amber-50 text-amber-800 px-2 py-0.5 rounded border border-amber-200/70">
          Ranked Only
          <button @click="onlyRanked = false" class="text-amber-500 hover:text-amber-800 cursor-pointer">×</button>
        </span>
        <span v-if="selectedConference" class="inline-flex items-center gap-1 bg-slate-100 px-2 py-0.5 rounded text-slate-700 border border-slate-200">
          Conference: {{ selectedConference }}
          <button @click="selectedConference = ''" class="text-slate-400 hover:text-slate-700 cursor-pointer">×</button>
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
      <p class="text-sm font-medium text-slate-500">Loading collegiate programs from database...</p>
    </div>

    <!-- Error State -->
    <div v-else-if="error" class="bg-red-50 border border-red-200 rounded-xl p-8 text-center text-red-800 shadow-xs">
      <p class="font-medium">⚠️ {{ error }}</p>
      <button
        @click="fetchColleges"
        type="button"
        class="mt-3 px-4 py-1.5 bg-red-600 hover:bg-red-700 text-white rounded-lg text-xs font-semibold cursor-pointer transition-colors shadow-xs"
      >
        Retry
      </button>
    </div>

    <!-- Empty State -->
    <div v-else-if="filteredColleges.length === 0" class="bg-white rounded-xl border border-slate-200 p-12 text-center text-slate-500 shadow-xs">
      <p class="text-sm">No college teams found matching your criteria.</p>
      <button
        @click="resetFilters"
        type="button"
        class="mt-3 px-3 py-1 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-md text-xs font-medium cursor-pointer transition-colors"
      >
        Clear filters
      </button>
    </div>

    <!-- Standard College Teams Table -->
    <div v-else class="bg-white rounded-xl border border-slate-200 shadow-xs overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse text-sm">
          <thead>
            <tr class="bg-slate-50/80 border-b border-slate-200 text-xs font-semibold text-slate-600 uppercase tracking-wider select-none">
              <!-- Rank -->
              <th @click="sortBy('rank')" class="py-3 px-4 w-20 text-center cursor-pointer hover:bg-slate-100 transition-colors">
                <div class="flex items-center justify-center gap-1">
                  <span>Rank</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('rank') }}</span>
                </div>
              </th>

              <!-- Program Name & Mascot -->
              <th @click="sortBy('name')" class="py-3 px-4 cursor-pointer hover:bg-slate-100 transition-colors">
                <div class="flex items-center gap-1.5">
                  <span>Program</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('name') }}</span>
                </div>
              </th>

              <!-- Conference -->
              <th @click="sortBy('conference')" class="py-3 px-4 cursor-pointer hover:bg-slate-100 transition-colors">
                <div class="flex items-center gap-1.5">
                  <span>Conference</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('conference') }}</span>
                </div>
              </th>

              <!-- Division -->
              <th class="py-3 px-4 text-center">
                <span>Division</span>
              </th>

              <!-- Overall Record (W-L) -->
              <th @click="sortBy('wins')" class="py-3 px-4 text-center cursor-pointer hover:bg-slate-100 transition-colors">
                <div class="flex items-center justify-center gap-1.5">
                  <span>Record</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('wins') }}</span>
                </div>
              </th>

              <!-- Conference Record -->
              <th @click="sortBy('conference_wins')" class="py-3 px-4 text-center cursor-pointer hover:bg-slate-100 transition-colors">
                <div class="flex items-center justify-center gap-1.5">
                  <span>Conf Record</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('conference_wins') }}</span>
                </div>
              </th>
            </tr>
          </thead>

          <tbody class="divide-y divide-slate-100">
            <tr
              v-for="college in filteredColleges"
              :key="college.id"
              class="hover:bg-slate-50/80 transition-colors group"
            >
              <!-- Rank Badge -->
              <td class="py-3 px-4 text-center">
                <span
                  v-if="college.rank"
                  :class="[
                    'inline-flex items-center justify-center min-w-7 px-1.5 py-0.5 rounded text-xs font-black border',
                    college.rank <= 5
                      ? 'bg-amber-100 text-amber-900 border-amber-300 font-extrabold'
                      : college.rank <= 12
                        ? 'bg-emerald-50 text-emerald-800 border-emerald-200'
                        : 'bg-slate-100 text-slate-700 border-slate-200'
                  ]"
                >
                  #{{ college.rank }}
                </span>
                <span v-else class="text-xs text-slate-400 font-medium">—</span>
              </td>

              <!-- Program Identity -->
              <td class="py-3 px-4">
                <div class="flex items-center gap-3">
                  <!-- Team Color Badge / Logo Swatch -->
                  <div
                    class="w-7 h-7 rounded-full flex items-center justify-center text-[10px] font-black text-white shrink-0 shadow-xs border border-white"
                    :style="{ backgroundColor: college.primary_color || '#1e293b' }"
                  >
                    {{ college.abbreviation || college.name.substring(0, 3).toUpperCase() }}
                  </div>

                  <div>
                    <router-link
                      :to="'/college/teams/' + college.id"
                      class="font-bold text-slate-900 hover:text-blue-600 hover:underline transition-colors block"
                    >
                      {{ college.name }}
                      <span v-if="college.mascot" class="text-slate-500 font-normal ml-1">
                        {{ college.mascot }}
                      </span>
                    </router-link>
                    <div class="text-[11px] text-slate-400 font-mono">
                      {{ college.display_abbreviation }}
                    </div>
                  </div>
                </div>
              </td>

              <!-- Conference Badge -->
              <td class="py-3 px-4">
                <span class="inline-block px-2.5 py-0.5 rounded-full text-xs font-medium bg-slate-100 text-slate-700 border border-slate-200">
                  {{ college.conference || 'Independent' }}
                </span>
              </td>

              <!-- Division (FBS) -->
              <td class="py-3 px-4 text-center">
                <span class="text-xs font-semibold text-slate-600 bg-slate-50 px-2 py-0.5 rounded border border-slate-200/60">
                  {{ college.division || 'FBS' }}
                </span>
              </td>

              <!-- Overall Record -->
              <td class="py-3 px-4 text-center font-bold text-slate-900">
                <span class="inline-block px-2 py-0.5 bg-slate-100 rounded text-xs font-mono">
                  {{ college.record || '0-0' }}
                </span>
              </td>

              <!-- Conference Record -->
              <td class="py-3 px-4 text-center text-xs font-mono text-slate-600">
                {{ college.conference_record || '0-0' }}
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Footer Record Count -->
      <div class="bg-slate-50/60 px-4 py-2.5 border-t border-slate-200 text-xs text-slate-500 flex items-center justify-between">
        <span>Showing <strong>{{ filteredColleges.length }}</strong> of <strong>{{ colleges.length }}</strong> collegiate programs</span>
        <span class="text-slate-400">2026 NCAA Football Season</span>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../api'

export default {
  name: 'CollegeTeamsView',
  data() {
    return {
      colleges: [],
      loading: false,
      error: null,
      onlyRanked: false,
      selectedConference: '',
      searchQuery: '',
      sortKey: 'rank',
      sortAsc: true
    }
  },
  computed: {
    availableConferences() {
      const set = new Set(this.colleges.map(c => c.conference).filter(Boolean))
      return Array.from(set).sort()
    },
    filteredColleges() {
      let list = [...this.colleges]

      // Filter: Ranked only
      if (this.onlyRanked) {
        list = list.filter(c => c.rank && c.rank > 0)
      }

      // Filter: Conference
      if (this.selectedConference) {
        list = list.filter(c => c.conference === this.selectedConference)
      }

      // Filter: Search query
      if (this.searchQuery.trim()) {
        const q = this.searchQuery.trim().toLowerCase()
        list = list.filter(c =>
          (c.name && c.name.toLowerCase().includes(q)) ||
          (c.mascot && c.mascot.toLowerCase().includes(q)) ||
          (c.abbreviation && c.abbreviation.toLowerCase().includes(q)) ||
          (c.conference && c.conference.toLowerCase().includes(q))
        )
      }

      // Sort
      list.sort((a, b) => {
        // Special sorting for Rank: unranked (null/empty) should always sort to the bottom
        if (this.sortKey === 'rank') {
          const rankA = a.rank || 9999
          const rankB = b.rank || 9999
          return this.sortAsc ? rankA - rankB : rankB - rankA
        }

        if (this.sortKey === 'name' || this.sortKey === 'conference') {
          const valA = (a[this.sortKey] || '').toString().toLowerCase()
          const valB = (b[this.sortKey] || '').toString().toLowerCase()
          return this.sortAsc ? valA.localeCompare(valB) : valB.localeCompare(valA)
        }

        // Numeric (wins, conference_wins)
        const numA = Number(a[this.sortKey]) || 0
        const numB = Number(b[this.sortKey]) || 0
        return this.sortAsc ? numA - numB : numB - numA
      })

      return list
    }
  },
  mounted() {
    this.fetchColleges()
  },
  methods: {
    async fetchColleges() {
      this.loading = true
      this.error = null
      try {
        const res = await api.get('/teams/colleges/')
        this.colleges = Array.isArray(res.data) ? res.data : (res.data?.results || [])
      } catch (err) {
        console.error('Failed to load colleges:', err)
        this.error = 'Unable to connect to college database. Please ensure backend is running.'
      } finally {
        this.loading = false
      }
    },
    sortBy(key) {
      if (this.sortKey === key) {
        this.sortAsc = !this.sortAsc
      } else {
        this.sortKey = key
        // Rank and Names default to ascending (Rank #1 first, A-Z), wins default to descending
        this.sortAsc = (key === 'rank' || key === 'name' || key === 'conference')
      }
    },
    getSortIndicator(key) {
      if (this.sortKey !== key) return '↕'
      return this.sortAsc ? '▲' : '▼'
    },
    resetFilters() {
      this.onlyRanked = false
      this.selectedConference = ''
      this.searchQuery = ''
    }
  }
}
</script>
