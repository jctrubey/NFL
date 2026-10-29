<template>
  <div class="space-y-6">
    <!-- Header Section -->
    <div class="bg-white rounded-xl border border-slate-200 p-6 shadow-xs">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="text-2xl">🎓</span>
            <h1 class="text-2xl font-bold text-slate-900">College Football Games</h1>
          </div>
          <p class="text-sm text-slate-500 mt-1">
            NCAA football schedule, premier prospect focus battles, AP Top 25 showdowns, and post-game results.
          </p>
        </div>

        <!-- Quick Summary Stats -->
        <div class="flex items-center gap-2 text-xs">
          <span class="bg-slate-100 text-slate-700 font-semibold px-2.5 py-1 rounded-md border border-slate-200">
            {{ filteredGames.length }} Games
          </span>
          <span v-if="activeCount > 0" class="bg-red-50 text-red-700 font-bold px-2.5 py-1 rounded-md border border-red-200/80 flex items-center gap-1.5">
            <span class="relative flex h-1.5 w-1.5">
              <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-red-400 opacity-75"></span>
              <span class="relative inline-flex rounded-full h-1.5 w-1.5 bg-red-500"></span>
            </span>
            {{ activeCount }} Live
          </span>
          <span class="bg-amber-50 text-amber-800 font-semibold px-2.5 py-1 rounded-md border border-amber-200/60">
            {{ scheduledCount }} Scheduled
          </span>
          <span class="bg-emerald-50 text-emerald-800 font-semibold px-2.5 py-1 rounded-md border border-emerald-200/60">
            {{ finalCount }} Final
          </span>
        </div>
      </div>

      <!-- Controls: Season, Status, Marquee, Stage, and Search -->
      <div class="mt-6 pt-5 border-t border-slate-100 flex flex-col lg:flex-row lg:items-center justify-between gap-3">
        <div class="flex flex-wrap items-center gap-2.5">
          <!-- Season Filter Dropdown -->
          <div class="relative">
            <select
              v-model="selectedSeason"
              class="bg-white border border-slate-300 rounded-lg text-xs font-bold text-slate-800 pl-3 pr-8 py-1.5 focus:outline-none focus:ring-2 focus:ring-blue-500 shadow-xs cursor-pointer appearance-none"
              aria-label="Filter by Season"
            >
              <option v-for="s in availableSeasons" :key="s" :value="s">
                {{ s === currentSeason ? `${s} (Current Season)` : `${s} Season` }}
              </option>
              <option value="ALL">All Seasons</option>
            </select>
            <span class="pointer-events-none absolute right-2.5 top-2 text-[10px] text-slate-400">▾</span>
          </div>

          <!-- Status Filter Toggle -->
          <div class="inline-flex rounded-lg border border-slate-200 p-0.5 bg-slate-50 text-xs font-semibold">
            <button
              v-for="st in statusOptions"
              :key="st.key"
              type="button"
              @click="selectedStatus = st.key"
              :class="[
                'px-3 py-1.5 rounded-md transition-all cursor-pointer flex items-center gap-1.5',
                selectedStatus === st.key
                  ? 'bg-white text-slate-900 shadow-xs font-bold'
                  : 'text-slate-600 hover:text-slate-900'
              ]"
            >
              <span v-if="st.key === 'IN_PROGRESS'" class="inline-block w-1.5 h-1.5 rounded-full bg-red-500 animate-pulse"></span>
              {{ st.label }}
            </button>
          </div>

          <!-- Marquee Only Toggle -->
          <button
            type="button"
            @click="onlyMarquee = !onlyMarquee"
            :class="[
              'px-3 py-1.5 rounded-lg border text-xs font-semibold transition-all cursor-pointer inline-flex items-center gap-1.5',
              onlyMarquee
                ? 'bg-amber-50 border-amber-300 text-amber-900 font-bold shadow-xs'
                : 'bg-white border-slate-300 text-slate-700 hover:bg-slate-50'
            ]"
          >
            <span>⭐</span>
            <span>Marquee Only</span>
          </button>

          <!-- Top 25 Showdowns Only Toggle -->
          <button
            type="button"
            @click="onlyRanked = !onlyRanked"
            :class="[
              'px-3 py-1.5 rounded-lg border text-xs font-semibold transition-all cursor-pointer inline-flex items-center gap-1.5',
              onlyRanked
                ? 'bg-emerald-50 border-emerald-300 text-emerald-900 font-bold shadow-xs'
                : 'bg-white border-slate-300 text-slate-700 hover:bg-slate-50'
            ]"
          >
            <span>🏆</span>
            <span>Ranked Showdowns</span>
          </button>

          <!-- Stage / Week Filter -->
          <div class="relative">
            <select
              v-model="selectedWeek"
              class="bg-white border border-slate-300 rounded-lg text-xs font-medium text-slate-700 pl-3 pr-8 py-1.5 focus:outline-none focus:ring-2 focus:ring-blue-500 shadow-xs cursor-pointer appearance-none"
              aria-label="Filter by Week or Stage"
            >
              <option value="">All Weeks & Stages</option>
              <option v-for="stage in availableStages" :key="stage" :value="stage">
                {{ stage }}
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
            placeholder="Search school, prospect, venue..."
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
      <div v-if="selectedSeason !== currentSeason || selectedStatus !== 'ALL' || onlyMarquee || onlyRanked || selectedWeek || searchQuery" class="mt-3 flex items-center gap-2 text-xs text-slate-500">
        <span class="font-medium">Active filters:</span>
        <span v-if="selectedSeason !== currentSeason" class="inline-flex items-center gap-1 bg-slate-100 px-2 py-0.5 rounded text-slate-700 border border-slate-200">
          Season: {{ selectedSeason === 'ALL' ? 'All Seasons' : selectedSeason }}
          <button @click="selectedSeason = currentSeason" class="text-slate-400 hover:text-slate-700 cursor-pointer">×</button>
        </span>
        <span v-if="selectedStatus !== 'ALL'" class="inline-flex items-center gap-1 bg-slate-100 px-2 py-0.5 rounded text-slate-700 border border-slate-200">
          Status: {{ selectedStatusLabel }}
          <button @click="selectedStatus = 'ALL'" class="text-slate-400 hover:text-slate-700 cursor-pointer">×</button>
        </span>
        <span v-if="onlyMarquee" class="inline-flex items-center gap-1 bg-amber-50 text-amber-800 px-2 py-0.5 rounded border border-amber-200/70">
          Marquee Only
          <button @click="onlyMarquee = false" class="text-amber-500 hover:text-amber-800 cursor-pointer">×</button>
        </span>
        <span v-if="onlyRanked" class="inline-flex items-center gap-1 bg-emerald-50 text-emerald-800 px-2 py-0.5 rounded border border-emerald-200/70">
          Ranked Showdowns
          <button @click="onlyRanked = false" class="text-emerald-500 hover:text-emerald-800 cursor-pointer">×</button>
        </span>
        <span v-if="selectedWeek" class="inline-flex items-center gap-1 bg-slate-100 px-2 py-0.5 rounded text-slate-700 border border-slate-200">
          Stage: {{ selectedWeek }}
          <button @click="selectedWeek = ''" class="text-slate-400 hover:text-slate-700 cursor-pointer">×</button>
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
      <p class="text-sm font-medium text-slate-500">Loading college games from database...</p>
    </div>

    <!-- Error State -->
    <div v-else-if="error" class="bg-red-50 border border-red-200 rounded-xl p-8 text-center text-red-800 shadow-xs">
      <p class="font-medium">⚠️ {{ error }}</p>
      <button
        @click="fetchGames"
        type="button"
        class="mt-3 px-4 py-1.5 bg-red-600 hover:bg-red-700 text-white rounded-lg text-xs font-semibold cursor-pointer transition-colors shadow-xs"
      >
        Retry
      </button>
    </div>

    <!-- Empty State -->
    <div v-else-if="filteredGames.length === 0" class="bg-white rounded-xl border border-slate-200 p-12 text-center text-slate-500 shadow-xs">
      <p class="text-sm">No college games found matching your filters.</p>
      <button
        @click="resetFilters"
        type="button"
        class="mt-3 px-3 py-1 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-md text-xs font-medium cursor-pointer transition-colors"
      >
        Clear filters
      </button>
    </div>

    <!-- Standard College Games Table -->
    <div v-else class="bg-white rounded-xl border border-slate-200 shadow-xs overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse text-sm">
          <thead>
            <tr class="bg-slate-50/80 border-b border-slate-200 text-xs font-semibold text-slate-600 uppercase tracking-wider select-none">
              <!-- Stage / Week -->
              <th class="py-3 px-4 w-28">Stage</th>

              <!-- Date & Kickoff Time -->
              <th class="py-3 px-4 w-36">Date & Time</th>

              <!-- Matchup (Away @ Home) -->
              <th class="py-3 px-4">Matchup</th>

              <!-- Result / Status -->
              <th class="py-3 px-4 text-center w-36">Status / Result</th>

              <!-- Broadcast & Venue -->
              <th class="py-3 px-4 w-48">Broadcast & Venue</th>

              <!-- Prospect Focus / Storyline -->
              <th class="py-3 px-4">Prospect Focus / Storyline</th>
            </tr>
          </thead>

          <tbody class="divide-y divide-slate-100">
            <tr
              v-for="game in filteredGames"
              :key="game.id"
              :class="[
                'transition-colors group',
                (game.is_live || game.status === 'IN_PROGRESS') 
                  ? 'bg-red-50/30 hover:bg-red-50/60' 
                  : 'hover:bg-slate-50/80'
              ]"
            >
              <!-- Stage / Week -->
              <td class="py-3 px-4 whitespace-nowrap">
                <div class="font-bold text-xs text-slate-900">
                  {{ formatStage(game) }}
                </div>
                <div class="text-[11px] text-slate-400 font-medium">
                  {{ game.season }} Season
                </div>
              </td>

              <!-- Date & Kickoff -->
              <td class="py-3 px-4 whitespace-nowrap">
                <div class="font-medium text-xs text-slate-800">
                  {{ formatDate(game.game_date) }}
                </div>
                <div class="text-[11px] font-semibold text-slate-500">
                  {{ game.game_time }}
                </div>
              </td>

              <!-- Matchup (Away @ Home) with Rankings -->
              <td class="py-3 px-4">
                <div class="flex items-center gap-2">
                  <div class="flex items-center gap-1.5 font-bold text-slate-900 text-sm">
                    <!-- Away Team Badge & Rank -->
                    <span 
                      v-if="game.away_rank"
                      class="px-1 py-0.2 rounded text-[10px] font-black bg-amber-100 text-amber-900 border border-amber-300"
                    >
                      #{{ game.away_rank }}
                    </span>
                    <span 
                      class="px-1.5 py-0.5 rounded text-[11px] font-bold text-white shadow-2xs"
                      :style="{ backgroundColor: getCollegeColor(game.away_team_detail) }"
                    >
                      {{ getCollegeAbbr(game.away_team_detail) }}
                    </span>

                    <span class="text-slate-400 font-normal text-xs">@</span>

                    <!-- Home Team Badge & Rank -->
                    <span 
                      v-if="game.home_rank"
                      class="px-1 py-0.2 rounded text-[10px] font-black bg-amber-100 text-amber-900 border border-amber-300"
                    >
                      #{{ game.home_rank }}
                    </span>
                    <span 
                      class="px-1.5 py-0.5 rounded text-[11px] font-bold text-white shadow-2xs"
                      :style="{ backgroundColor: getCollegeColor(game.home_team_detail) }"
                    >
                      {{ getCollegeAbbr(game.home_team_detail) }}
                    </span>
                  </div>

                  <!-- Full College Names -->
                  <span class="text-xs text-slate-500 hidden sm:inline truncate max-w-xs">
                    {{ getCollegeName(game.away_team_detail) }} at {{ getCollegeName(game.home_team_detail) }}
                  </span>

                  <!-- Live Badge -->
                  <span
                    v-if="game.is_live || game.status === 'IN_PROGRESS'"
                    class="ml-1 inline-flex items-center gap-1 px-1.5 py-0.2 rounded text-[10px] font-bold bg-red-100 text-red-700 border border-red-200 shrink-0"
                  >
                    🔴 Live
                  </span>

                  <!-- Marquee Badge -->
                  <span
                    v-if="game.is_marquee"
                    class="ml-1 inline-flex items-center gap-0.5 px-1.5 py-0.2 rounded text-[10px] font-bold bg-amber-100 text-amber-800 border border-amber-300 shrink-0"
                  >
                    ⭐ Marquee
                  </span>
                </div>
              </td>

              <!-- Result / Status -->
              <td class="py-3 px-4 text-center whitespace-nowrap">
                <!-- If Active / Live: Display Current Score & Live Badge -->
                <div v-if="game.is_live || game.status === 'IN_PROGRESS'">
                  <div class="font-extrabold text-xs text-slate-900">
                    <span :class="game.away_score > game.home_score ? 'text-red-600 font-black' : 'text-slate-700'">
                      {{ getCollegeAbbr(game.away_team_detail) }} {{ game.away_score }}
                    </span>
                    <span class="text-slate-400 mx-1">-</span>
                    <span :class="game.home_score > game.away_score ? 'text-red-600 font-black' : 'text-slate-700'">
                      {{ game.home_score }} {{ getCollegeAbbr(game.home_team_detail) }}
                    </span>
                  </div>
                  <span class="inline-flex items-center gap-1 mt-0.5 px-2 py-0.5 rounded text-[10px] font-black bg-red-50 text-red-600 border border-red-200 uppercase tracking-wider">
                    <span class="relative flex h-1.5 w-1.5">
                      <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-red-400 opacity-75"></span>
                      <span class="relative inline-flex rounded-full h-1.5 w-1.5 bg-red-500"></span>
                    </span>
                    LIVE
                  </span>
                </div>

                <!-- If Final: Display Score -->
                <div v-else-if="game.is_final || game.status === 'FINAL'">
                  <div class="font-extrabold text-xs text-slate-900">
                    <span :class="game.away_score > game.home_score ? 'text-blue-600 font-black' : 'text-slate-700'">
                      {{ getCollegeAbbr(game.away_team_detail) }} {{ game.away_score }}
                    </span>
                    <span class="text-slate-400 mx-1">-</span>
                    <span :class="game.home_score > game.away_score ? 'text-blue-600 font-black' : 'text-slate-700'">
                      {{ game.home_score }} {{ getCollegeAbbr(game.home_team_detail) }}
                    </span>
                  </div>
                  <span class="inline-block mt-0.5 px-1.5 py-0.2 rounded text-[10px] font-bold bg-emerald-50 text-emerald-700 border border-emerald-200">
                    Final
                  </span>
                </div>

                <!-- If Scheduled -->
                <div v-else>
                  <span class="inline-block px-2 py-0.5 rounded text-[11px] font-semibold bg-slate-100 text-slate-700 border border-slate-200">
                    Scheduled
                  </span>
                </div>
              </td>

              <!-- Broadcast & Venue -->
              <td class="py-3 px-4">
                <div class="flex flex-col gap-0.5">
                  <span v-if="game.tv_network" class="inline-block font-bold text-[10px] text-slate-700 uppercase tracking-wider">
                    📺 {{ game.tv_network }}
                  </span>
                  <span v-if="game.stadium" class="text-xs text-slate-500 truncate" :title="game.stadium">
                    📍 {{ game.stadium }}
                  </span>
                </div>
              </td>

              <!-- Prospect Focus Overview -->
              <td class="py-3 px-4 text-xs text-slate-600">
                <p class="line-clamp-2 leading-relaxed" :title="game.overview">
                  <span v-if="game.overview" class="text-emerald-600 font-bold mr-1">🎯</span>
                  {{ game.overview || 'Collegiate regular season matchup' }}
                </p>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Footer Count -->
      <div class="bg-slate-50/60 px-4 py-2.5 border-t border-slate-200 text-xs text-slate-500 flex items-center justify-between">
        <span>Showing <strong>{{ filteredGames.length }}</strong> of <strong>{{ games.length }}</strong> collegiate games</span>
        <span class="text-slate-400">NCAA Game Database</span>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../api'

export default {
  name: 'CollegeGamesView',
  data() {
    return {
      games: [],
      loading: false,
      error: null,
      currentSeason: 2026,
      selectedSeason: 2026, // default display shows current season
      selectedStatus: 'ALL',
      onlyMarquee: false,
      onlyRanked: false,
      selectedWeek: '',
      searchQuery: ''
    }
  },
  computed: {
    activeCount() {
      return this.filteredGames.filter(g => g.is_live || g.status === 'IN_PROGRESS').length
    },
    scheduledCount() {
      return this.filteredGames.filter(g => !g.is_live && !g.is_final && g.status === 'SCHEDULED').length
    },
    finalCount() {
      return this.filteredGames.filter(g => g.is_final || g.status === 'FINAL').length
    },
    hasLiveGames() {
      return this.games.some(g => g.is_live || g.status === 'IN_PROGRESS')
    },
    statusOptions() {
      const options = [{ key: 'ALL', label: 'All Games' }]
      if (this.hasLiveGames) {
        options.push({ key: 'IN_PROGRESS', label: 'Live' })
      }
      options.push(
        { key: 'SCHEDULED', label: 'Upcoming' },
        { key: 'FINAL', label: 'Completed' }
      )
      return options
    },
    selectedStatusLabel() {
      const opt = this.statusOptions.find(o => o.key === this.selectedStatus)
      return opt ? opt.label : this.selectedStatus
    },
    availableSeasons() {
      const seasons = new Set(this.games.map(g => g.season).filter(Boolean))
      seasons.add(this.currentSeason)
      return Array.from(seasons).sort((a, b) => b - a)
    },
    availableStages() {
      const stages = new Set()
      const list = this.selectedSeason === 'ALL'
        ? this.games
        : this.games.filter(g => g.season === Number(this.selectedSeason))
      list.forEach(g => {
        stages.add(this.formatStage(g))
      })
      return Array.from(stages).sort()
    },
    filteredGames() {
      let list = [...this.games]

      // Filter by Season (defaults to current season 2026)
      if (this.selectedSeason !== 'ALL') {
        list = list.filter(g => g.season === Number(this.selectedSeason))
      }

      // Filter by Status
      if (this.selectedStatus === 'IN_PROGRESS') {
        list = list.filter(g => g.is_live || g.status === 'IN_PROGRESS')
      } else if (this.selectedStatus === 'SCHEDULED') {
        list = list.filter(g => !g.is_live && !g.is_final && g.status === 'SCHEDULED')
      } else if (this.selectedStatus === 'FINAL') {
        list = list.filter(g => g.is_final || g.status === 'FINAL')
      }

      // Filter by Marquee
      if (this.onlyMarquee) {
        list = list.filter(g => g.is_marquee)
      }

      // Filter by Ranked Showdowns
      if (this.onlyRanked) {
        list = list.filter(g => (g.home_rank && g.home_rank > 0) || (g.away_rank && g.away_rank > 0))
      }

      // Filter by Stage
      if (this.selectedWeek) {
        list = list.filter(g => this.formatStage(g) === this.selectedWeek)
      }

      // Filter by Search
      if (this.searchQuery.trim()) {
        const q = this.searchQuery.trim().toLowerCase()
        list = list.filter(g =>
          (g.matchup && g.matchup.toLowerCase().includes(q)) ||
          (g.stadium && g.stadium.toLowerCase().includes(q)) ||
          (g.tv_network && g.tv_network.toLowerCase().includes(q)) ||
          (g.overview && g.overview.toLowerCase().includes(q)) ||
          (g.home_team_detail?.name && g.home_team_detail.name.toLowerCase().includes(q)) ||
          (g.away_team_detail?.name && g.away_team_detail.name.toLowerCase().includes(q))
        )
      }

      // Chronological sort: Active first, upcoming closest first, completed most recent first
      list.sort((a, b) => {
        const getStatusRank = (g) => {
          if (g.is_live || g.status === 'IN_PROGRESS') return 0
          if (g.status === 'SCHEDULED' || (!g.is_final && g.status !== 'FINAL')) return 1
          return 2
        }

        const rankA = getStatusRank(a)
        const rankB = getStatusRank(b)

        if (rankA !== rankB) {
          return rankA - rankB
        }

        // Active (0) or Scheduled (1): Closest kickoff first (ascending)
        if (rankA === 0 || rankA === 1) {
          const timeA = a.date_time || (a.game_date ? `${a.game_date} 00:00:00` : '')
          const timeB = b.date_time || (b.game_date ? `${b.game_date} 00:00:00` : '')
          if (timeA !== timeB) return timeA.localeCompare(timeB)
          return (a.id || 0) - (b.id || 0)
        }

        // Completed (2): Most recent completed first (descending)
        const timeA = a.date_time || (a.game_date ? `${a.game_date} 00:00:00` : '')
        const timeB = b.date_time || (b.game_date ? `${b.game_date} 00:00:00` : '')
        if (timeA !== timeB) return timeB.localeCompare(timeA)
        return (b.id || 0) - (a.id || 0)
      })

      return list
    }
  },
  watch: {
    selectedSeason() {
      this.selectedWeek = ''
    }
  },
  mounted() {
    this.fetchGames()
  },
  methods: {
    async fetchGames() {
      this.loading = true
      this.error = null
      try {
        const res = await api.get('/games/college/')
        this.games = Array.isArray(res.data) ? res.data : (res.data?.results || [])
      } catch (err) {
        console.error('Failed to load college games:', err)
        this.error = 'Unable to connect to games database. Please ensure backend is running.'
      } finally {
        this.loading = false
      }
    },
    formatStage(game) {
      if (game.season_type === 'NATIONAL_CHAMP') return 'National Championship'
      if (game.season_type === 'CFP_SEMI') return 'CFP Semifinal'
      if (game.season_type === 'CFP_QUARTER') return 'CFP Quarterfinal'
      if (game.season_type === 'CFP_FIRST_ROUND') return 'CFP First Round'
      if (game.season_type === 'BOWL') return 'Bowl Game'
      if (game.season_type === 'CONF_CHAMP') return 'Conference Championship'
      return `Week ${game.week}`
    },
    formatDate(dateStr) {
      if (!dateStr) return 'TBD'
      const parts = dateStr.split('-')
      if (parts.length === 3) {
        const d = new Date(parts[0], parts[1] - 1, parts[2])
        return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })
      }
      return dateStr
    },
    getCollegeColor(teamDetail) {
      return teamDetail?.primary_color || '#1e293b'
    },
    getCollegeAbbr(teamDetail) {
      return teamDetail?.abbreviation || teamDetail?.name?.substring(0, 3)?.toUpperCase() || 'COL'
    },
    getCollegeName(teamDetail) {
      if (!teamDetail) return ''
      return teamDetail.mascot ? `${teamDetail.name} ${teamDetail.mascot}` : teamDetail.name
    },
    resetFilters() {
      this.selectedSeason = this.currentSeason
      this.selectedStatus = 'ALL'
      this.onlyMarquee = false
      this.onlyRanked = false
      this.selectedWeek = ''
      this.searchQuery = ''
    }
  }
}
</script>
