<template>
  <div class="w-full space-y-6">
    <!-- Header Section -->
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
      <div>
        <h1 class="text-2xl font-bold tracking-tight text-slate-900">NFL & Prospect Database</h1>
        <p class="text-sm text-slate-500 mt-0.5">Real-time player stats, combine metrics, and physical measurements</p>
      </div>

      <!-- Controls: Tabs & Search -->
      <div class="flex flex-col sm:flex-row items-stretch sm:items-center gap-3">
        <!-- Filter Tabs -->
        <div class="inline-flex rounded-lg bg-slate-200/80 p-1 text-slate-600">
          <button 
            type="button"
            :class="[
              'px-3 py-1.5 text-xs font-semibold rounded-md transition-all cursor-pointer',
              activeFilter === 'ALL' 
                ? 'bg-white text-slate-900 shadow-xs' 
                : 'hover:text-slate-900'
            ]" 
            @click="setFilter('ALL')"
          >
            All Players
          </button>
          <button 
            type="button"
            :class="[
              'px-3 py-1.5 text-xs font-semibold rounded-md transition-all cursor-pointer',
              activeFilter === 'COLLEGE_PROSPECT' 
                ? 'bg-white text-slate-900 shadow-xs' 
                : 'hover:text-slate-900'
            ]" 
            @click="setFilter('COLLEGE_PROSPECT')"
          >
            Draft Prospects
          </button>
          <button 
            type="button"
            :class="[
              'px-3 py-1.5 text-xs font-semibold rounded-md transition-all cursor-pointer',
              activeFilter === 'NFL_PLAYER' 
                ? 'bg-white text-slate-900 shadow-xs' 
                : 'hover:text-slate-900'
            ]" 
            @click="setFilter('NFL_PLAYER')"
          >
            Active Pros
          </button>
        </div>

        <!-- Search Input -->
        <div class="relative">
          <input 
            v-model="searchQuery" 
            @input="onSearchInput"
            type="text" 
            placeholder="Search player, school, or team..."
            class="w-full sm:w-64 pl-9 pr-3 py-1.5 bg-white border border-slate-300 rounded-lg text-sm text-slate-900 placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all shadow-xs"
          />
          <span class="absolute left-3 top-2 text-slate-400 text-xs">🔍</span>
        </div>
      </div>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="bg-white rounded-xl border border-slate-200 p-12 text-center shadow-xs">
      <div class="w-8 h-8 border-3 border-slate-200 border-t-blue-600 rounded-full animate-spin mx-auto mb-3"></div>
      <p class="text-sm font-medium text-slate-500">Loading database records...</p>
    </div>

    <!-- Error State -->
    <div v-else-if="error" class="bg-red-50 border border-red-200 rounded-xl p-8 text-center text-red-800 shadow-xs">
      <p class="font-medium">⚠️ {{ error }}</p>
      <button 
        type="button"
        class="mt-3 px-4 py-1.5 bg-red-600 hover:bg-red-700 text-white rounded-lg text-xs font-semibold cursor-pointer transition-colors shadow-xs"
        @click="fetchPlayers"
      >
        Retry
      </button>
    </div>

    <!-- Empty State -->
    <div v-else-if="players.length === 0" class="bg-white rounded-xl border border-slate-200 p-12 text-center text-slate-500 shadow-xs">
      <p class="text-sm">No players found matching your criteria.</p>
    </div>

    <!-- Player Table -->
    <div v-else class="bg-white rounded-xl border border-slate-200 shadow-xs overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse text-sm">
          <thead>
            <tr class="bg-slate-50/80 border-b border-slate-200 text-xs font-semibold text-slate-600 uppercase tracking-wider">
              <th class="py-3 px-4">Player</th>
              <th class="py-3 px-3">Pos</th>
              <th class="py-3 px-3">Type</th>
              <th class="py-3 px-4">School / Team</th>
              <th class="py-3 px-4">Height / Wt</th>
              <th class="py-3 px-3">40-Yd Dash</th>
              <th class="py-3 px-3">Vertical</th>
              <th class="py-3 px-3">RAS Score</th>
              <th class="py-3 px-4">Draft Info</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr 
              v-for="player in players" 
              :key="player.id"
              class="hover:bg-slate-50/75 transition-colors"
            >
              <!-- Name & Number -->
              <td class="py-3 px-4">
                <div class="flex items-center gap-2">
                  <span class="font-semibold text-slate-900">{{ player.full_name }}</span>
                  <span v-if="player.jersey_number" class="text-xs bg-slate-100 text-slate-500 px-1.5 py-0.5 rounded font-mono">
                    #{{ player.jersey_number }}
                  </span>
                </div>
              </td>

              <!-- Position Badge -->
              <td class="py-3 px-3">
                <span :class="['inline-flex items-center px-2 py-0.5 rounded-full text-xs font-bold', getPositionClass(player.position)]">
                  {{ player.position }}
                </span>
              </td>

              <!-- Player Type Badge -->
              <td class="py-3 px-3">
                <span 
                  :class="[
                    'inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium',
                    player.player_type === 'COLLEGE_PROSPECT' 
                      ? 'bg-amber-100 text-amber-800' 
                      : 'bg-indigo-100 text-indigo-800'
                  ]"
                >
                  {{ player.player_type === 'COLLEGE_PROSPECT' ? 'Prospect' : 'NFL' }}
                </span>
              </td>

              <!-- School / Team -->
              <td class="py-3 px-4">
                <span 
                  v-if="player.player_type === 'COLLEGE_PROSPECT'" 
                  class="text-slate-800 font-medium"
                  :title="player.college_full || player.college"
                >
                  🎓 {{ player.college }}
                </span>
                <span 
                  v-else 
                  class="text-slate-800 font-medium"
                  :title="player.nfl_team_full || player.nfl_team"
                >
                  🏈 {{ player.nfl_team }} 
                  <span class="text-xs text-slate-400 font-normal ml-1" :title="player.college_full || player.college">
                    ({{ player.college }})
                  </span>
                </span>
              </td>

              <!-- Height / Weight -->
              <td class="py-3 px-4 text-slate-600">
                <span v-if="player.measurements?.height_formatted">
                  {{ player.measurements.height_formatted }} • {{ player.measurements.weight_lbs }} lbs
                </span>
                <span v-else class="text-slate-400">—</span>
              </td>

              <!-- 40-Yard Dash -->
              <td class="py-3 px-3 font-semibold text-slate-900">
                <span v-if="player.combine_metrics?.forty_yard_dash">
                  {{ player.combine_metrics.forty_yard_dash }}s
                </span>
                <span v-else class="text-slate-400 font-normal">—</span>
              </td>

              <!-- Vertical Jump -->
              <td class="py-3 px-3 text-slate-700">
                <span v-if="player.combine_metrics?.vertical_jump_inches">
                  {{ player.combine_metrics.vertical_jump_inches }}"
                </span>
                <span v-else class="text-slate-400">—</span>
              </td>

              <!-- Relative Athletic Score (RAS) -->
              <td class="py-3 px-3">
                <span 
                  v-if="player.combine_metrics?.ras_score" 
                  :class="['inline-flex items-center px-2 py-0.5 rounded text-xs font-bold', getRasClass(player.combine_metrics.ras_score)]"
                >
                  {{ player.combine_metrics.ras_score }}
                </span>
                <span v-else class="text-slate-400">—</span>
              </td>

              <!-- Draft Info -->
              <td class="py-3 px-4 text-xs text-slate-600">
                <div v-if="player.consensus_draft_projection" class="font-medium text-slate-700">
                  {{ player.consensus_draft_projection }}
                </div>
                <div v-else-if="player.draft_year">
                  {{ player.draft_year }} (Rd {{ player.draft_round }}, Pick {{ player.draft_pick }})
                </div>
                <span v-else class="text-slate-400">—</span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Footer Stats -->
      <div class="bg-slate-50 px-4 py-3 border-t border-slate-200 text-xs text-slate-500">
        Showing <span class="font-semibold text-slate-700">{{ players.length }}</span> player{{ players.length === 1 ? '' : 's' }}
      </div>
    </div>
  </div>
</template>

<script>
import api from '../api'

export default {
  name: 'PlayerTable',
  data() {
    return {
      players: [],
      loading: true,
      error: null,
      activeFilter: 'ALL',
      searchQuery: '',
      searchTimeout: null,
    }
  },
  mounted() {
    this.fetchPlayers()
  },
  methods: {
    async fetchPlayers() {
      this.loading = true
      this.error = null

      try {
        const params = {}
        if (this.activeFilter !== 'ALL') {
          params.player_type = this.activeFilter
        }
        if (this.searchQuery.trim()) {
          params.search = this.searchQuery.trim()
        }

        const response = await api.get('/players/', { params })
        this.players = Array.isArray(response.data) ? response.data : (response.data.results || [])
      } catch (err) {
        console.error('API Error:', err)
        this.error = 'Unable to connect to Django API. Ensure your backend is running on http://localhost:8000.'
      } finally {
        this.loading = false
      }
    },

    setFilter(filterType) {
      this.activeFilter = filterType
      this.fetchPlayers()
    },

    onSearchInput() {
      clearTimeout(this.searchTimeout)
      this.searchTimeout = setTimeout(() => {
        this.fetchPlayers()
      }, 300)
    },

    getRasClass(ras) {
      const score = parseFloat(ras)
      if (score >= 9.0) return 'bg-emerald-100 text-emerald-800'
      if (score >= 8.0) return 'bg-sky-100 text-sky-800'
      if (score >= 5.0) return 'bg-amber-100 text-amber-800'
      return 'bg-red-100 text-red-800'
    },

    getPositionClass(pos) {
      switch (pos) {
        case 'QB': return 'bg-blue-100 text-blue-800'
        case 'RB': return 'bg-green-100 text-green-800'
        case 'WR': return 'bg-purple-100 text-purple-800'
        case 'EDGE':
        case 'CB': return 'bg-rose-100 text-rose-800'
        default: return 'bg-slate-100 text-slate-800'
      }
    }
  }
}
</script>
