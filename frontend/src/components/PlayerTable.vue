<template>
  <div class="w-full space-y-6">
    <!-- Header Section -->
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
      <div>
        <div class="flex items-center gap-2.5">
          <span class="text-2xl">{{ pageIcon }}</span>
          <h1 class="text-2xl font-bold tracking-tight text-slate-900">{{ computedTitle }}</h1>
        </div>
        <p class="text-sm text-slate-500 mt-1">{{ computedSubtitle }}</p>
      </div>

      <!-- Controls: Tabs, NFL Status Filter, Position Filter & Search -->
      <div class="flex flex-col sm:flex-row items-stretch sm:items-center gap-3">
        <!-- 1. Filter Tabs (Only shown on master All Players view) -->
        <div v-if="!fixedType" class="inline-flex rounded-lg bg-slate-200/80 p-1 text-slate-600">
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

        <!-- 2. NFL Status Toggle: Active vs Free Agents (Only shown on NFL Players page) -->
        <div v-if="isNflMode" class="inline-flex rounded-lg bg-slate-200/80 p-1 text-slate-600">
          <button 
            type="button"
            :class="[
              'px-3 py-1.5 text-xs font-semibold rounded-md transition-all cursor-pointer',
              nflStatusFilter === 'ALL' 
                ? 'bg-white text-slate-900 shadow-xs' 
                : 'hover:text-slate-900'
            ]" 
            @click="setNflStatusFilter('ALL')"
          >
            All NFL
          </button>
          <button 
            type="button"
            :class="[
              'px-3 py-1.5 text-xs font-semibold rounded-md transition-all cursor-pointer',
              nflStatusFilter === 'ACTIVE' 
                ? 'bg-white text-slate-900 shadow-xs' 
                : 'hover:text-slate-900'
            ]" 
            @click="setNflStatusFilter('ACTIVE')"
          >
            Active Rosters
          </button>
          <button 
            type="button"
            :class="[
              'px-3 py-1.5 text-xs font-semibold rounded-md transition-all cursor-pointer',
              nflStatusFilter === 'FREE_AGENT' 
                ? 'bg-white text-slate-900 shadow-xs' 
                : 'hover:text-slate-900'
            ]" 
            @click="setNflStatusFilter('FREE_AGENT')"
          >
            Free Agents
          </button>
        </div>

        <!-- Position Dropdown -->
        <div class="relative">
          <select 
            v-model="selectedPosition" 
            @change="fetchPlayers"
            class="w-full sm:w-auto bg-white border border-slate-300 rounded-lg text-sm text-slate-700 pl-3 pr-8 py-1.5 focus:outline-none focus:ring-2 focus:ring-blue-500 shadow-xs cursor-pointer appearance-none"
            aria-label="Filter by position"
          >
            <option value="">All Positions</option>
            <option value="QB">Quarterback (QB)</option>
            <option value="RB">Running Back (RB)</option>
            <option value="WR">Wide Receiver (WR)</option>
            <option value="TE">Tight End (TE)</option>
            <option value="OT">Offensive Tackle (OT)</option>
            <option value="EDGE">Edge Rusher (EDGE)</option>
            <option value="DL">Defensive Line (DL)</option>
            <option value="LB">Linebacker (LB)</option>
            <option value="CB">Cornerback (CB)</option>
            <option value="S">Safety (S)</option>
          </select>
          <span class="pointer-events-none absolute right-2.5 top-2.5 text-xs text-slate-400">▾</span>
        </div>

        <!-- Search Input -->
        <div class="relative">
          <input 
            v-model="searchQuery" 
            @input="onSearchInput"
            type="text" 
            :placeholder="computedSearchPlaceholder"
            class="w-full sm:w-64 pl-9 pr-8 py-1.5 bg-white border border-slate-300 rounded-lg text-sm text-slate-900 placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all shadow-xs"
          />
          <span class="absolute left-3 top-2 text-slate-400 text-xs">🔍</span>
          <button 
            v-if="searchQuery" 
            @click="clearSearch"
            type="button"
            class="absolute right-2.5 top-2 text-slate-400 hover:text-slate-600 text-xs cursor-pointer"
            title="Clear search"
          >
            ✕
          </button>
        </div>
      </div>
    </div>

    <!-- Active Filters Strip -->
    <div v-if="selectedPosition || searchQuery || (isNflMode && nflStatusFilter !== 'ALL')" class="flex items-center gap-2 text-xs text-slate-600 bg-slate-100/80 px-3 py-2 rounded-lg border border-slate-200">
      <span class="font-semibold text-slate-700">Active Filters:</span>
      <span v-if="isNflMode && nflStatusFilter !== 'ALL'" class="inline-flex items-center gap-1 bg-white border border-slate-200 px-2 py-0.5 rounded text-slate-700">
        Status: <strong>{{ nflStatusFilter === 'ACTIVE' ? 'Active Rosters' : 'Free Agents' }}</strong>
        <button @click="setNflStatusFilter('ALL')" class="text-slate-400 hover:text-slate-700 ml-0.5 cursor-pointer">×</button>
      </span>
      <span v-if="selectedPosition" class="inline-flex items-center gap-1 bg-white border border-slate-200 px-2 py-0.5 rounded text-slate-700">
        Position: <strong>{{ selectedPosition }}</strong>
        <button @click="selectedPosition = ''; fetchPlayers()" class="text-slate-400 hover:text-slate-700 ml-0.5 cursor-pointer">×</button>
      </span>
      <span v-if="searchQuery" class="inline-flex items-center gap-1 bg-white border border-slate-200 px-2 py-0.5 rounded text-slate-700">
        Query: <strong>"{{ searchQuery }}"</strong>
        <button @click="clearSearch" class="text-slate-400 hover:text-slate-700 ml-0.5 cursor-pointer">×</button>
      </span>
      <button 
        @click="resetAllFilters" 
        class="ml-auto text-blue-600 hover:text-blue-800 font-medium cursor-pointer text-xs"
      >
        Reset filters
      </button>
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
    <div v-else-if="sortedPlayers.length === 0" class="bg-white rounded-xl border border-slate-200 p-12 text-center text-slate-500 shadow-xs">
      <p class="text-sm">No {{ computedEntityLabel }} found matching your criteria.</p>
      <button 
        v-if="selectedPosition || searchQuery || (isNflMode && nflStatusFilter !== 'ALL')"
        @click="resetAllFilters"
        type="button"
        class="mt-3 px-3 py-1 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-md text-xs font-medium cursor-pointer transition-colors"
      >
        Clear filters
      </button>
    </div>

    <!-- Player Table -->
    <div v-else class="bg-white rounded-xl border border-slate-200 shadow-xs overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse text-sm">
          <thead>
            <tr class="bg-slate-50/80 border-b border-slate-200 text-xs font-semibold text-slate-600 uppercase tracking-wider select-none">
              <!-- Player -->
              <th @click="sortBy('last_name')" class="py-3 px-4 cursor-pointer hover:bg-slate-100/70 transition-colors">
                <div class="flex items-center gap-1">
                  <span>Player</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('last_name') }}</span>
                </div>
              </th>

              <!-- Pos -->
              <th @click="sortBy('position')" class="py-3 px-3 cursor-pointer hover:bg-slate-100/70 transition-colors">
                <div class="flex items-center gap-1">
                  <span>Pos</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('position') }}</span>
                </div>
              </th>

              <!-- Type (Only when !fixedType) -->
              <th v-if="!fixedType" class="py-3 px-3">
                Type
              </th>

              <!-- School / Team -->
              <th @click="sortBy('affiliation')" class="py-3 px-4 cursor-pointer hover:bg-slate-100/70 transition-colors">
                <div class="flex items-center gap-1">
                  <span>{{ computedAffiliationHeader }}</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('affiliation') }}</span>
                </div>
              </th>

              <!-- Height / Weight -->
              <th @click="sortBy('weight_lbs')" class="py-3 px-4 cursor-pointer hover:bg-slate-100/70 transition-colors">
                <div class="flex items-center gap-1">
                  <span>Height / Wt</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('weight_lbs') }}</span>
                </div>
              </th>

              <!-- 40-Yd Dash -->
              <th @click="sortBy('forty_yard_dash')" class="py-3 px-3 cursor-pointer hover:bg-slate-100/70 transition-colors">
                <div class="flex items-center gap-1">
                  <span>40-Yd Dash</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('forty_yard_dash') }}</span>
                </div>
              </th>

              <!-- Vertical Jump -->
              <th @click="sortBy('vertical_jump_inches')" class="py-3 px-3 cursor-pointer hover:bg-slate-100/70 transition-colors">
                <div class="flex items-center gap-1">
                  <span>Vertical</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('vertical_jump_inches') }}</span>
                </div>
              </th>

              <!-- RAS Score -->
              <th @click="sortBy('ras_score')" class="py-3 px-3 cursor-pointer hover:bg-slate-100/70 transition-colors">
                <div class="flex items-center gap-1">
                  <span>RAS Score</span>
                  <span class="text-slate-400 text-[10px]">{{ getSortIndicator('ras_score') }}</span>
                </div>
              </th>

              <!-- Draft Info / Projection / History -->
              <th class="py-3 px-4">
                {{ computedDraftHeader }}
              </th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr 
              v-for="player in sortedPlayers" 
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

              <!-- Player Type Badge (Only when !fixedType) -->
              <td v-if="!fixedType" class="py-3 px-3">
                <span 
                  :class="[
                    'inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium',
                    player.player_type === 'COLLEGE_PROSPECT' 
                      ? 'bg-amber-100 text-amber-800' 
                      : (player.player_type === 'FREE_AGENT' ? 'bg-orange-100 text-orange-800' : 'bg-indigo-100 text-indigo-800')
                  ]"
                >
                  {{ player.player_type === 'COLLEGE_PROSPECT' ? 'Prospect' : (player.player_type === 'FREE_AGENT' ? 'Free Agent' : 'NFL') }}
                </span>
              </td>

              <!-- School / Team / Status -->
              <td class="py-3 px-4">
                <!-- College Prospect Row -->
                <div v-if="player.player_type === 'COLLEGE_PROSPECT'" class="flex items-center gap-1.5">
                  <span class="text-base select-none">🎓</span>
                  <div class="font-medium text-slate-900" :title="player.college_full || player.college">
                    {{ player.college_full || player.college }}
                  </div>
                </div>

                <!-- Free Agent Row -->
                <div v-else-if="player.player_type === 'FREE_AGENT'" class="space-y-0.5">
                  <div class="flex items-center gap-1.5">
                    <span class="inline-flex items-center gap-1 px-2 py-0.5 rounded text-xs font-bold bg-amber-100 text-amber-800 border border-amber-200/80">
                      🏷️ Free Agent
                    </span>
                  </div>
                  <div v-if="player.college" class="text-xs text-slate-500">
                    Alma Mater: <span class="text-slate-700 font-medium">{{ player.college_full || player.college }}</span>
                  </div>
                </div>

                <!-- Active NFL Player Row -->
                <div v-else class="space-y-0.5">
                  <div class="flex items-center gap-1.5">
                    <span class="text-base select-none">🏈</span>
                    <span class="font-medium text-slate-900" :title="player.nfl_team_full || player.nfl_team">
                      {{ player.nfl_team_full || player.nfl_team }}
                    </span>
                  </div>
                  <div v-if="player.college" class="text-xs text-slate-500 pl-5.5">
                    Alma Mater: <span class="text-slate-700 font-medium">{{ player.college_full || player.college }}</span>
                  </div>
                </div>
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
              <td class="py-3 px-4 text-xs">
                <!-- College Prospect Projection -->
                <div v-if="player.player_type === 'COLLEGE_PROSPECT'">
                  <span 
                    v-if="player.consensus_draft_projection" 
                    class="inline-flex items-center px-2 py-0.5 rounded text-xs font-semibold bg-emerald-50 text-emerald-700 border border-emerald-200/60"
                  >
                    {{ player.consensus_draft_projection }}
                  </span>
                  <span v-else class="text-slate-400">2027 Eligible</span>
                </div>

                <!-- NFL Player or Free Agent Draft History -->
                <div v-else class="text-slate-600">
                  <div v-if="player.draft_year" class="font-medium text-slate-700">
                    {{ player.draft_year }} (Rd {{ player.draft_round }}, Pick {{ player.draft_pick }})
                  </div>
                  <div v-else class="text-slate-400">
                    Undrafted Free Agent
                  </div>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Footer Stats -->
      <div class="bg-slate-50 px-4 py-3 border-t border-slate-200 flex items-center justify-between text-xs text-slate-500">
        <div>
          Showing <span class="font-semibold text-slate-700">{{ sortedPlayers.length }}</span> {{ computedEntityLabel }}
        </div>
        <div class="text-slate-400">
          Click column headers to sort &bull; Live data from Django REST API
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../api'

export default {
  name: 'PlayerTable',
  props: {
    fixedType: {
      type: String,
      default: null, // 'COLLEGE_PROSPECT', 'NFL_PROS', 'NFL_PLAYER', or null
      validator: (val) => [null, '', 'COLLEGE_PROSPECT', 'NFL_PROS', 'NFL_PLAYER', 'FREE_AGENT', 'ALL'].includes(val)
    },
    title: {
      type: String,
      default: null
    },
    subtitle: {
      type: String,
      default: null
    }
  },
  data() {
    return {
      players: [],
      loading: true,
      error: null,
      activeFilter: this.fixedType || 'ALL',
      nflStatusFilter: 'ALL', // 'ALL', 'ACTIVE', 'FREE_AGENT'
      selectedPosition: '',
      searchQuery: '',
      searchTimeout: null,
      sortKey: 'last_name',
      sortAsc: true,
    }
  },
  computed: {
    effectiveType() {
      return this.fixedType || this.activeFilter
    },
    isNflMode() {
      return this.effectiveType === 'NFL_PROS' || this.effectiveType === 'NFL_PLAYER' || this.effectiveType === 'FREE_AGENT'
    },
    isCollegeMode() {
      return this.effectiveType === 'COLLEGE_PROSPECT'
    },
    computedTitle() {
      if (this.title) return this.title
      if (this.isCollegeMode) return 'College Football Prospects'
      if (this.isNflMode) return 'NFL Players & Free Agents'
      return 'NFL & Prospect Database'
    },
    computedSubtitle() {
      if (this.subtitle) return this.subtitle
      if (this.isCollegeMode) {
        return '2027 draft class prospects, collegiate stats, and athletic testing measurements'
      }
      if (this.isNflMode) {
        return 'Active NFL roster players, free agents, and career athletic metrics'
      }
      return 'Real-time player stats, combine metrics, and physical measurements'
    },
    pageIcon() {
      if (this.isCollegeMode) return '🎓'
      if (this.isNflMode) return '⚡'
      return '📋'
    },
    computedSearchPlaceholder() {
      if (this.isCollegeMode) return 'Search prospect or school...'
      if (this.isNflMode) return 'Search player, team, or college...'
      return 'Search player, school, or team...'
    },
    computedAffiliationHeader() {
      if (this.isCollegeMode) return 'School / College'
      if (this.isNflMode) return 'NFL Team / Status'
      return 'School / Team'
    },
    computedDraftHeader() {
      if (this.isCollegeMode) return 'Draft Projection'
      if (this.isNflMode) return 'Draft History'
      return 'Draft Info'
    },
    computedEntityLabel() {
      const count = this.sortedPlayers.length
      if (this.isCollegeMode) {
        return count === 1 ? 'prospect' : 'prospects'
      }
      if (this.isNflMode) {
        if (this.nflStatusFilter === 'FREE_AGENT') {
          return count === 1 ? 'free agent' : 'free agents'
        }
        if (this.nflStatusFilter === 'ACTIVE') {
          return count === 1 ? 'active player' : 'active players'
        }
        return count === 1 ? 'NFL pro' : 'NFL pros'
      }
      return count === 1 ? 'player' : 'players'
    },
    sortedPlayers() {
      const list = [...this.players]
      if (!this.sortKey) return list

      return list.sort((a, b) => {
        let valA = this.getSortValue(a, this.sortKey)
        let valB = this.getSortValue(b, this.sortKey)

        if (valA === null || valA === undefined || valA === '') return 1
        if (valB === null || valB === undefined || valB === '') return -1

        let cmp = 0
        if (typeof valA === 'string') {
          cmp = valA.localeCompare(valB)
        } else {
          cmp = valA < valB ? -1 : (valA > valB ? 1 : 0)
        }

        return this.sortAsc ? cmp : -cmp
      })
    }
  },
  watch: {
    fixedType(newVal) {
      this.activeFilter = newVal || 'ALL'
      this.fetchPlayers()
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

        if (this.isNflMode) {
          if (this.nflStatusFilter === 'ACTIVE') {
            params.player_type = 'NFL_PLAYER'
          } else if (this.nflStatusFilter === 'FREE_AGENT') {
            params.player_type = 'FREE_AGENT'
          } else {
            // Returns both active roster players and free agents
            params.player_type = 'NFL_PROS'
          }
        } else if (this.effectiveType && this.effectiveType !== 'ALL') {
          params.player_type = this.effectiveType
        }

        if (this.selectedPosition) {
          params.position = this.selectedPosition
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

    setNflStatusFilter(status) {
      this.nflStatusFilter = status
      this.fetchPlayers()
    },

    onSearchInput() {
      clearTimeout(this.searchTimeout)
      this.searchTimeout = setTimeout(() => {
        this.fetchPlayers()
      }, 300)
    },

    clearSearch() {
      this.searchQuery = ''
      this.fetchPlayers()
    },

    resetAllFilters() {
      this.searchQuery = ''
      this.selectedPosition = ''
      this.nflStatusFilter = 'ALL'
      this.fetchPlayers()
    },

    sortBy(key) {
      if (this.sortKey === key) {
        this.sortAsc = !this.sortAsc
      } else {
        this.sortKey = key
        if (key === 'ras_score' || key === 'vertical_jump_inches') {
          this.sortAsc = false
        } else if (key === 'forty_yard_dash') {
          this.sortAsc = true
        } else {
          this.sortAsc = true
        }
      }
    },

    getSortIndicator(key) {
      if (this.sortKey !== key) return '↕'
      return this.sortAsc ? '▲' : '▼'
    },

    getSortValue(player, key) {
      switch (key) {
        case 'last_name':
          return (player.last_name || '').toLowerCase()
        case 'position':
          return player.position || ''
        case 'affiliation':
          if (player.player_type === 'COLLEGE_PROSPECT') {
            return (player.college_full || player.college || '').toLowerCase()
          }
          if (player.player_type === 'FREE_AGENT') {
            return 'free agent'
          }
          return (player.nfl_team_full || player.nfl_team || '').toLowerCase()
        case 'weight_lbs':
          return player.measurements?.weight_lbs ? parseFloat(player.measurements.weight_lbs) : null
        case 'forty_yard_dash':
          return player.combine_metrics?.forty_yard_dash ? parseFloat(player.combine_metrics.forty_yard_dash) : null
        case 'vertical_jump_inches':
          return player.combine_metrics?.vertical_jump_inches ? parseFloat(player.combine_metrics.vertical_jump_inches) : null
        case 'ras_score':
          return player.combine_metrics?.ras_score ? parseFloat(player.combine_metrics.ras_score) : null
        default:
          return null
      }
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
        case 'RB': return 'bg-emerald-100 text-emerald-800'
        case 'WR': return 'bg-purple-100 text-purple-800'
        case 'TE': return 'bg-amber-100 text-amber-800'
        case 'EDGE': return 'bg-rose-100 text-rose-800'
        case 'CB': return 'bg-indigo-100 text-indigo-800'
        case 'S': return 'bg-teal-100 text-teal-800'
        case 'OT':
        case 'OL': return 'bg-slate-200 text-slate-800'
        case 'DL': return 'bg-red-100 text-red-800'
        case 'LB': return 'bg-orange-100 text-orange-800'
        default: return 'bg-slate-100 text-slate-800'
      }
    }
  }
}
</script>