<template>
  <div class="space-y-6">
    <!-- Breadcrumb -->
    <div class="flex items-center gap-2 text-xs text-slate-500">
      <router-link to="/college/teams" class="hover:text-blue-600 font-semibold flex items-center gap-1">
        ← Back to College Teams
      </router-link>
      <span>/</span>
      <span class="text-slate-800 font-bold">{{ college?.full_name || collegeId }}</span>
    </div>

    <!-- Loading State -->
    <div v-if="loading && !college" class="bg-white rounded-xl border border-slate-200 p-12 text-center shadow-xs">
      <div class="w-8 h-8 border-3 border-slate-200 border-t-blue-600 rounded-full animate-spin mx-auto mb-3"></div>
      <p class="text-sm font-medium text-slate-500">Loading program data...</p>
    </div>

    <!-- Error State -->
    <div v-else-if="error && !college" class="bg-red-50 border border-red-200 rounded-xl p-8 text-center text-red-800 shadow-xs">
      <p class="font-medium">⚠️ {{ error }}</p>
      <button
        @click="loadAllData"
        type="button"
        class="mt-3 px-4 py-1.5 bg-red-600 hover:bg-red-700 text-white rounded-lg text-xs font-semibold cursor-pointer transition-colors shadow-xs"
      >
        Retry
      </button>
    </div>

    <template v-else-if="college">
      <!-- 1. Program Overview Header (Wider Column / Banner) -->
      <div class="bg-white rounded-xl border border-slate-200 shadow-xs overflow-hidden">
        <!-- Colored Accent Top Bar -->
        <div class="h-3 w-full" :style="{ backgroundColor: college.primary_color || '#1e293b' }"></div>

        <div class="p-6 sm:p-8">
          <div class="flex flex-col md:flex-row md:items-center justify-between gap-6">
            <!-- Left: Logo, Name, Mascot, Conference & Rank -->
            <div class="flex items-start sm:items-center gap-4">
              <!-- Program Swatch / Logo Badge -->
              <div
                class="w-16 h-16 sm:w-20 sm:h-20 rounded-2xl flex items-center justify-center text-lg sm:text-2xl font-black text-white shrink-0 shadow-md border-2 border-white"
                :style="{ backgroundColor: college.primary_color || '#1e293b' }"
              >
                {{ college.abbreviation || college.name.substring(0, 3).toUpperCase() }}
              </div>

              <div>
                <div class="flex items-center gap-2.5 flex-wrap">
                  <span
                    v-if="college.rank"
                    class="px-2 py-0.5 rounded text-xs font-black bg-amber-100 text-amber-900 border border-amber-300"
                  >
                    #{{ college.rank }}
                  </span>
                  <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-900 tracking-tight">
                    {{ college.name }}
                    <span v-if="college.mascot" class="text-slate-500 font-semibold ml-1">{{ college.mascot }}</span>
                  </h1>
                  <span class="px-2.5 py-0.5 rounded text-xs font-bold border bg-emerald-50 text-emerald-800 border-emerald-200/80">
                    {{ college.conference }} • {{ college.division || 'FBS' }}
                  </span>
                </div>

                <div class="flex items-center gap-4 text-xs text-slate-500 mt-2 flex-wrap">
                  <span class="flex items-center gap-1 font-medium">
                    <span>📍</span> {{ college.stadium || (college.name + ' Stadium') }}
                  </span>
                  <span v-if="college.head_coach" class="flex items-center gap-1 font-medium">
                    <span>👔</span> HC: <strong class="text-slate-700">{{ college.head_coach }}</strong>
                  </span>
                </div>
              </div>
            </div>

            <!-- Right: 2026 Record & Program Stats Cards -->
            <div class="flex items-center gap-3">
              <div class="bg-slate-50 border border-slate-200 rounded-xl px-4 py-2.5 text-center min-w-24">
                <div class="text-[10px] font-bold text-slate-400 uppercase tracking-wider">Overall Record</div>
                <div class="text-xl font-black text-slate-900 mt-0.5">
                  {{ college.record || `${college.wins}-${college.losses}` }}
                </div>
                <div class="text-[10px] font-semibold text-slate-500 mt-0.5">
                  {{ college.conference_record ? `${college.conference_record} Conf` : '2026 Season' }}
                </div>
              </div>

              <div class="bg-slate-50 border border-slate-200 rounded-xl px-4 py-2.5 text-center min-w-24">
                <div class="text-[10px] font-bold text-slate-400 uppercase tracking-wider">Prospects</div>
                <div class="text-xl font-black text-slate-900 mt-0.5">
                  {{ roster.length }}
                </div>
                <div class="text-[10px] font-medium text-slate-500 mt-0.5">Tracked</div>
              </div>

              <div class="bg-slate-50 border border-slate-200 rounded-xl px-4 py-2.5 text-center min-w-24">
                <div class="text-[10px] font-bold text-slate-400 uppercase tracking-wider">Articles</div>
                <div class="text-xl font-black text-slate-900 mt-0.5">
                  {{ articles.length }}
                </div>
                <div class="text-[10px] font-medium text-slate-500 mt-0.5">Published</div>
              </div>
            </div>
          </div>

          <!-- Quick Action: Jump to Program Finances / NIL Cap -->
          <div class="mt-5 pt-4 border-t border-slate-100 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
            <div class="flex items-center gap-2.5 flex-wrap">
              <router-link
                :to="`/college/teams/${college.id}/finances`"
                class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-800 border border-emerald-200 text-xs font-bold transition-all shadow-2xs group"
                title="View program finances, athletic budget, and NIL cap estimations"
              >
                <span>💰</span>
                <span>Program Finances & NIL Cap</span>
                <span class="text-[10px] uppercase font-bold bg-emerald-200/70 text-emerald-900 px-1.5 py-0.2 rounded">
                  Coming Soon
                </span>
                <span class="text-emerald-600 group-hover:translate-x-0.5 transition-transform font-bold">→</span>
              </router-link>

              <span class="text-[11px] text-slate-400">
                Jump to upcoming athletic department revenues and collective NIL estimates
              </span>
            </div>

            <div class="text-[11px] text-slate-400 font-mono hidden sm:block">
              NIL Allocation: <span class="font-bold text-slate-600">Pending calculation</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 2. Three-Column Main Body Layout -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
        
        <!-- ========================================================= -->
        <!-- LEFT COLUMN: Related Team Articles (Title Only) (3 Cols)  -->
        <!-- ========================================================= -->
        <div class="lg:col-span-3 space-y-3">
          <div class="bg-white rounded-xl border border-slate-200 p-4 shadow-xs">
            <div class="flex items-center justify-between pb-3 border-b border-slate-100 mb-3">
              <h2 class="text-sm font-bold text-slate-900 flex items-center gap-1.5">
                <span>📰</span> Related Articles
              </h2>
              <span class="text-[11px] font-bold px-1.5 py-0.2 rounded bg-slate-100 text-slate-600">
                {{ articles.length }}
              </span>
            </div>

            <!-- Articles List (Title only) -->
            <div v-if="articles.length > 0" class="divide-y divide-slate-100">
              <article
                v-for="article in articles"
                :key="article.id"
                class="py-3 first:pt-0 last:pb-0 group cursor-pointer"
              >
                <div class="flex items-start gap-2">
                  <span class="text-emerald-500 text-xs mt-0.5 group-hover:translate-x-0.5 transition-transform shrink-0">▸</span>
                  <div>
                    <h3 class="text-xs font-bold text-slate-800 group-hover:text-blue-600 transition-colors leading-snug">
                      {{ article.title }}
                    </h3>
                    <div class="text-[10px] text-slate-400 mt-1 flex items-center gap-2">
                      <span>{{ article.category || 'Analysis' }}</span>
                      <span>•</span>
                      <span>{{ article.read_time || '5 min' }}</span>
                    </div>
                  </div>
                </div>
              </article>
            </div>

            <!-- Empty Articles State -->
            <div v-else class="text-center py-6 text-xs text-slate-400">
              <p>No articles published for {{ college.name }} yet.</p>
              <p class="text-[10px] text-slate-300 mt-1">Scouting reports and analysis will appear here.</p>
            </div>
          </div>
        </div>

        <!-- ========================================================= -->
        <!-- CENTER BLOCK: College Roster / Prospects (6 Cols)         -->
        <!-- ========================================================= -->
        <div class="lg:col-span-6 space-y-3">
          <div class="bg-white rounded-xl border border-slate-200 shadow-xs overflow-hidden">
            <!-- Header and Filter Controls -->
            <div class="p-4 border-b border-slate-100">
              <div class="flex items-center justify-between gap-2 flex-wrap mb-3">
                <h2 class="text-sm font-bold text-slate-900 flex items-center gap-1.5">
                  <span>👥</span> Program Roster & Prospects
                </h2>
                <span class="text-xs text-slate-500">
                  Showing <strong>{{ filteredRoster.length }}</strong> of {{ roster.length }} athletes
                </span>
              </div>

              <!-- Filter Bar: Search by Name + Position Dropdown -->
              <div class="flex items-center gap-2">
                <!-- Search by Player Name -->
                <div class="relative flex-1">
                  <input
                    v-model="rosterSearch"
                    type="text"
                    placeholder="Filter roster by player name..."
                    class="w-full bg-slate-50 border border-slate-200 rounded-lg text-xs text-slate-800 pl-8 pr-7 py-1.5 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:bg-white placeholder-slate-400 transition-colors"
                  />
                  <span class="absolute left-2.5 top-2 text-xs text-slate-400">🔍</span>
                  <button
                    v-if="rosterSearch"
                    @click="rosterSearch = ''"
                    type="button"
                    class="absolute right-2 top-1.5 text-xs text-slate-400 hover:text-slate-600 cursor-pointer font-bold w-4 h-4 rounded-full flex items-center justify-center hover:bg-slate-200"
                    title="Clear search"
                  >
                    ×
                  </button>
                </div>

                <!-- Position Dropdown -->
                <div class="w-36">
                  <select
                    v-model="selectedPosition"
                    class="w-full bg-slate-50 border border-slate-200 rounded-lg text-xs text-slate-800 px-2.5 py-1.5 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:bg-white cursor-pointer"
                  >
                    <option value="">All Positions</option>
                    <option v-for="pos in availablePositions" :key="pos" :value="pos">
                      {{ pos }}
                    </option>
                  </select>
                </div>
              </div>

              <!-- Active Filter Strip -->
              <div v-if="selectedPosition || rosterSearch" class="mt-2.5 flex items-center gap-1.5 text-[11px] text-slate-500 flex-wrap">
                <span class="font-medium">Active:</span>
                <span v-if="selectedPosition" class="inline-flex items-center gap-1 bg-slate-100 px-2 py-0.5 rounded text-slate-700 font-bold border border-slate-200">
                  Position: {{ selectedPosition }}
                  <button @click="selectedPosition = ''" class="text-slate-400 hover:text-slate-700 cursor-pointer">×</button>
                </span>
                <span v-if="rosterSearch" class="inline-flex items-center gap-1 bg-slate-100 px-2 py-0.5 rounded text-slate-700 border border-slate-200">
                  "{{ rosterSearch }}"
                  <button @click="rosterSearch = ''" class="text-slate-400 hover:text-slate-700 cursor-pointer">×</button>
                </span>
                <button @click="resetRosterFilters" class="ml-auto text-blue-600 hover:underline font-semibold cursor-pointer">
                  Reset filters
                </button>
              </div>
            </div>

            <!-- Roster Table -->
            <div v-if="filteredRoster.length > 0" class="overflow-x-auto">
              <table class="w-full text-left border-collapse text-xs">
                <thead>
                  <tr class="bg-slate-50/80 border-b border-slate-200 text-[11px] font-semibold text-slate-500 uppercase tracking-wider select-none">
                    <th class="py-2.5 px-3 w-12 text-center">#</th>
                    <th class="py-2.5 px-3">Player</th>
                    <th class="py-2.5 px-3 text-center w-16">Pos</th>
                    <th class="py-2.5 px-3 w-28">Ht / Wt</th>
                    <th class="py-2.5 px-3">Type</th>
                    <th class="py-2.5 px-3 text-right">Draft Year</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">
                  <tr
                    v-for="player in filteredRoster"
                    :key="player.id"
                    class="hover:bg-slate-50/80 transition-colors"
                  >
                    <!-- Jersey # -->
                    <td class="py-2.5 px-3 text-center font-bold text-slate-400 font-mono">
                      {{ player.jersey_number ?? '—' }}
                    </td>

                    <!-- Player Name -->
                    <td class="py-2.5 px-3 whitespace-nowrap">
                      <div class="font-bold text-slate-900 hover:text-blue-600 transition-colors cursor-pointer">
                        {{ player.first_name }} {{ player.last_name }}
                      </div>
                      <div class="text-[10px] text-slate-400">
                        {{ player.consensus_draft_projection || 'College Prospect' }}
                      </div>
                    </td>

                    <!-- Position -->
                    <td class="py-2.5 px-3 text-center whitespace-nowrap">
                      <span class="inline-block px-1.5 py-0.5 rounded font-black text-[10px] bg-slate-100 text-slate-800 border border-slate-200">
                        {{ player.position }}
                      </span>
                    </td>

                    <!-- Height / Weight -->
                    <td class="py-2.5 px-3 whitespace-nowrap text-slate-600 font-mono">
                      {{ formatHeight(player.height_inches) }} / {{ player.weight_lbs ? `${player.weight_lbs} lbs` : '—' }}
                    </td>

                    <!-- Type -->
                    <td class="py-2.5 px-3 whitespace-nowrap">
                      <span
                        :class="[
                          'px-1.5 py-0.5 rounded text-[10px] font-bold border',
                          player.player_type === 'COLLEGE_PROSPECT'
                            ? 'bg-emerald-50 text-emerald-800 border-emerald-200'
                            : 'bg-blue-50 text-blue-800 border-blue-200'
                        ]"
                      >
                        {{ player.player_type === 'COLLEGE_PROSPECT' ? 'Draft Prospect' : 'NFL Alumni' }}
                      </span>
                    </td>

                    <!-- Draft Year -->
                    <td class="py-2.5 px-3 text-right whitespace-nowrap font-mono text-[11px] text-slate-500">
                      {{ player.draft_year || '2027' }}
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>

            <!-- Filtered Empty State -->
            <div v-else-if="roster.length > 0" class="text-center py-10 px-4 text-xs text-slate-500">
              <p class="font-medium text-slate-700">No athletes match the selected filters.</p>
              <p class="text-slate-400 mt-1">Try adjusting the search query or position filter.</p>
              <button
                @click="resetRosterFilters"
                type="button"
                class="mt-3 px-3 py-1 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-md text-xs font-semibold cursor-pointer transition-colors"
              >
                Clear Roster Filters
              </button>
            </div>

            <!-- Empty Roster State -->
            <div v-else class="text-center py-12 px-4 text-xs text-slate-400">
              <p class="font-semibold text-slate-600">Roster data for {{ college.name }} is currently being indexed.</p>
              <p class="text-slate-400 mt-1">Prospects from this program in our database will automatically populate here.</p>
            </div>
          </div>
        </div>

        <!-- ========================================================= -->
        <!-- RIGHT COLUMN: Recent Games (3 Cols)                       -->
        <!-- ========================================================= -->
        <div class="lg:col-span-3 space-y-3">
          <div class="bg-white rounded-xl border border-slate-200 p-4 shadow-xs">
            <div class="flex items-center justify-between pb-3 border-b border-slate-100 mb-3">
              <h2 class="text-sm font-bold text-slate-900 flex items-center gap-1.5">
                <span>📅</span> Games & Schedule
              </h2>
              <span class="text-[11px] font-bold px-1.5 py-0.2 rounded bg-slate-100 text-slate-600">
                {{ games.length }}
              </span>
            </div>

            <!-- Games List -->
            <div v-if="games.length > 0" class="space-y-2.5">
              <div
                v-for="game in games"
                :key="game.id"
                class="p-2.5 rounded-lg border border-slate-100 bg-slate-50/60 hover:bg-slate-50 transition-colors"
              >
                <!-- Header: Date, Broadcast & Status -->
                <div class="flex items-center justify-between text-[10px] text-slate-400 mb-1.5">
                  <span class="font-semibold text-slate-500">{{ game.game_date }}</span>

                  <!-- Status Badge -->
                  <span
                    v-if="game.is_live || game.status === 'IN_PROGRESS'"
                    class="font-black px-1.5 py-0.2 rounded bg-red-100 text-red-700 animate-pulse uppercase"
                  >
                    LIVE
                  </span>
                  <span
                    v-else-if="game.is_final || game.status === 'FINAL'"
                    class="font-bold px-1.5 py-0.2 rounded bg-slate-200 text-slate-700"
                  >
                    Final
                  </span>
                  <span
                    v-else
                    class="font-semibold px-1.5 py-0.2 rounded bg-emerald-50 text-emerald-800 border border-emerald-200/60"
                  >
                    {{ game.game_time }}
                  </span>
                </div>

                <!-- Matchup -->
                <div class="font-extrabold text-xs text-slate-900 flex items-center justify-between">
                  <span>{{ game.matchup }}</span>

                  <!-- Score if Played or Live -->
                  <span
                    v-if="game.away_score !== null && game.home_score !== null"
                    class="font-mono text-xs text-slate-700"
                  >
                    {{ game.away_score }} - {{ game.home_score }}
                  </span>
                </div>

                <!-- Stadium / Broadcast -->
                <div v-if="game.stadium || game.tv_network" class="text-[10px] text-slate-400 mt-1 flex items-center justify-between truncate">
                  <span class="truncate">{{ game.stadium }}</span>
                  <span v-if="game.tv_network" class="font-bold text-slate-500 uppercase">{{ game.tv_network }}</span>
                </div>
              </div>
            </div>

            <!-- Empty Games State -->
            <div v-else class="text-center py-6 text-xs text-slate-400">
              <p>No games found for this program.</p>
            </div>
          </div>
        </div>

      </div>
    </template>
  </div>
</template>

<script>
import api from '../api'

export default {
  name: 'CollegeTeamDetailView',
  data() {
    return {
      collegeId: '',
      college: null,
      roster: [],
      articles: [],
      games: [],
      rosterSearch: '',
      selectedPosition: '',
      loading: false,
      error: null
    }
  },
  computed: {
    availablePositions() {
      const positions = new Set(this.roster.map(p => p.position).filter(Boolean))
      return Array.from(positions).sort()
    },
    filteredRoster() {
      let list = this.roster

      // Filter by position
      if (this.selectedPosition) {
        list = list.filter(p => p.position === this.selectedPosition)
      }

      // Filter by player name
      if (this.rosterSearch && this.rosterSearch.trim()) {
        const q = this.rosterSearch.trim().toLowerCase()
        list = list.filter(p => {
          const fullName = `${p.first_name || ''} ${p.last_name || ''}`.toLowerCase()
          return fullName.includes(q)
        })
      }

      return list
    }
  },
  watch: {
    '$route.params.id'(newId) {
      if (newId) {
        this.collegeId = newId
        this.resetRosterFilters()
        this.loadAllData()
      }
    }
  },
  mounted() {
    this.collegeId = this.$route.params.id || '1'
    this.loadAllData()
  },
  methods: {
    resetRosterFilters() {
      this.rosterSearch = ''
      this.selectedPosition = ''
    },
    async loadAllData() {
      this.loading = true
      this.error = null

      try {
        const [collegeRes, rosterRes, articlesRes, gamesRes] = await Promise.allSettled([
          api.get(`/teams/colleges/${this.collegeId}/`),
          api.get(`/players/?college=${this.collegeId}`),
          api.get(`/articles/?college=${this.collegeId}`),
          api.get(`/games/college/?college=${this.collegeId}`)
        ])

        // College info
        if (collegeRes.status === 'fulfilled' && collegeRes.value?.data) {
          this.college = collegeRes.value.data
        } else {
          this.college = {
            id: this.collegeId,
            name: `College #${this.collegeId}`,
            full_name: `College #${this.collegeId}`,
            conference: 'NCAA',
            wins: 0,
            losses: 0,
            record: '0-0',
            primary_color: '#1e293b'
          }
        }

        // Roster
        if (rosterRes.status === 'fulfilled' && rosterRes.value?.data) {
          const data = rosterRes.value.data
          this.roster = Array.isArray(data) ? data : (data.results || [])
        } else {
          this.roster = []
        }

        // Articles (title only)
        if (articlesRes.status === 'fulfilled' && articlesRes.value?.data) {
          const data = articlesRes.value.data
          this.articles = Array.isArray(data) ? data : (data.results || [])
        } else {
          this.articles = []
        }

        // Games
        if (gamesRes.status === 'fulfilled' && gamesRes.value?.data) {
          const data = gamesRes.value.data
          this.games = Array.isArray(data) ? data : (data.results || [])
        } else {
          this.games = []
        }

      } catch (err) {
        console.error('Failed to load college data:', err)
        this.error = 'Unable to load program details'
      } finally {
        this.loading = false
      }
    },
    formatHeight(inches) {
      if (!inches) return '—'
      const feet = Math.floor(inches / 12)
      const rem = Math.round(inches % 12)
      return `${feet}'${rem}"`
    }
  }
}
</script>
