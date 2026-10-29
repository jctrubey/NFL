<template>
  <div class="w-full">
    <!-- 1. Top Section: Full-Width Matchups Band (Edge-to-Edge) -->
    <section class="w-full bg-white border-b border-slate-200 shadow-2xs relative z-30">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-1.5">
        <div class="flex items-center gap-3 text-xs">
          <!-- Left: Title & League Dropdown Toggle (Inline) -->
          <div class="flex items-center gap-2 shrink-0 pr-3 border-r border-slate-200">
            <span class="font-bold text-slate-900 uppercase tracking-wider text-[11px] flex items-center gap-1.5 select-none whitespace-nowrap">
              <span>🏟️</span> Matchups
            </span>

            <!-- Compact League Dropdown to Save Space -->
            <div class="relative">
              <select
                v-model="activeTicker"
                class="bg-slate-100 hover:bg-slate-200/80 border border-slate-300 text-slate-800 text-xs font-semibold rounded px-2 py-0.5 pr-5.5 cursor-pointer focus:outline-none focus:ring-1 focus:ring-blue-500 appearance-none transition-colors"
                aria-label="Filter Matchups by League"
              >
                <option value="nfl">NFL</option>
                <option value="college">College</option>
              </select>
              <span class="pointer-events-none absolute right-1.5 top-1 text-[10px] text-slate-500">▾</span>
            </div>
          </div>

          <!-- Inline Matchups Ticker Items (Only Matchup + Time, Overview on Hover) -->
          <div class="flex items-center gap-1 min-w-0 flex-1 overflow-x-auto no-scrollbar py-0.5 divide-x divide-slate-100">
            <!-- Loading Skeleton -->
            <template v-if="loadingGames && displayedGames.length === 0">
              <div v-for="n in 6" :key="n" class="shrink-0 px-2 py-1 flex items-center gap-1.5">
                <div class="h-4 w-20 bg-slate-100 animate-pulse rounded"></div>
                <div class="h-3.5 w-14 bg-slate-100 animate-pulse rounded"></div>
              </div>
            </template>

            <!-- Error State with Retry -->
            <template v-else-if="gamesError && displayedGames.length === 0">
              <div class="text-xs text-slate-400 italic py-1 pl-2 flex items-center gap-2">
                <span>⚠️ {{ gamesError }}</span>
                <button 
                  @click="fetchMarqueeGames" 
                  type="button" 
                  class="text-blue-600 hover:underline font-semibold cursor-pointer text-[11px] not-italic"
                >
                  Retry
                </button>
              </div>
            </template>

            <!-- Empty State -->
            <template v-else-if="displayedGames.length === 0">
              <div class="text-xs text-slate-400 italic py-1 pl-2">
                No upcoming games found in database.
              </div>
            </template>

            <!-- Matchup Pills from Database (Active games first, then closest upcoming) -->
            <template v-else>
              <div 
                v-for="game in displayedGames" 
                :key="game.id" 
                @mouseenter="onGameHover(game, $event)"
                @mouseleave="onGameLeave"
                class="relative shrink-0 pl-2 first:pl-0"
              >
                <!-- Compact Pill: Matchup + Kickoff Time / Live Status -->
                <div class="flex items-center gap-1.5 px-2 py-1 rounded-md hover:bg-slate-100/90 transition-colors cursor-pointer select-none">
                  <!-- Small Marquee Indicator -->
                  <span 
                    v-if="game.is_marquee" 
                    class="text-amber-500 text-xs leading-none" 
                    title="Marquee Matchup"
                  >★</span>

                  <!-- Live Game Pulse Dot -->
                  <span 
                    v-if="game.is_live || game.status === 'IN_PROGRESS'" 
                    class="relative flex h-2 w-2 shrink-0"
                  >
                    <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-red-400 opacity-75"></span>
                    <span class="relative inline-flex rounded-full h-2 w-2 bg-red-500"></span>
                  </span>

                  <!-- Matchup text & Live Score -->
                  <span class="font-bold text-slate-900 hover:text-blue-600 transition-colors whitespace-nowrap">
                    <template v-if="(game.is_live || game.status === 'IN_PROGRESS') && game.home_score !== null && game.away_score !== null">
                      {{ (game.away_team_detail?.abbreviation || game.away_team) }} {{ game.away_score }}, {{ (game.home_team_detail?.abbreviation || game.home_team) }} {{ game.home_score }}
                    </template>
                    <template v-else>
                      {{ game.matchup }}
                    </template>
                  </span>

                  <!-- Time or Live Badge -->
                  <span 
                    v-if="game.is_live || game.status === 'IN_PROGRESS'"
                    class="font-extrabold px-1.5 py-0.2 rounded text-[10px] whitespace-nowrap bg-red-50 text-red-600 border border-red-200/80 uppercase tracking-wider"
                  >
                    LIVE
                  </span>
                  <span 
                    v-else
                    :class="[
                      'font-semibold px-1.5 py-0.2 rounded text-[10px] whitespace-nowrap border',
                      activeTicker === 'nfl' 
                        ? 'text-amber-700 bg-amber-50 border-amber-200/60' 
                        : 'text-emerald-700 bg-emerald-50 border-emerald-200/60'
                    ]"
                  >
                    {{ game.game_time || game.time }}
                  </span>
                </div>
              </div>
            </template>
          </div>

          <!-- Link to Games Page -->
          <router-link 
            :to="activeTicker === 'nfl' ? '/nfl/games' : '/college/games'" 
            class="shrink-0 text-[11px] font-semibold text-blue-600 hover:text-blue-700 pl-2 hidden md:inline-flex items-center gap-0.5 whitespace-nowrap"
          >
            All Games →
          </router-link>
        </div>
      </div>
    </section>

    <!-- Floating Tooltip on Hover (Fixed, Never Clipped) -->
    <div 
      v-if="hoveredGame"
      class="fixed z-50 pointer-events-none -translate-x-1/2 bg-slate-900 text-white rounded-lg p-2.5 shadow-2xl border border-slate-700 min-w-56 max-w-xs transition-opacity duration-150"
      :style="{ left: tooltipPos.x + 'px', top: tooltipPos.y + 'px' }"
    >
      <div class="font-bold text-slate-200 flex items-center justify-between gap-3 border-b border-slate-800 pb-1 mb-1 text-[11px]">
        <div class="flex items-center gap-1.5 truncate">
          <span v-if="hoveredGame.is_marquee" class="text-amber-400 text-xs shrink-0" title="Marquee Matchup">★</span>
          <span class="text-white font-extrabold truncate">{{ hoveredGame.matchup }}</span>
        </div>
        <span 
          v-if="hoveredGame.is_live || hoveredGame.status === 'IN_PROGRESS'"
          class="font-extrabold text-[10px] px-1.5 py-0.5 rounded bg-red-900/60 text-red-300 border border-red-700/60 uppercase tracking-wider shrink-0"
        >
          LIVE • {{ hoveredGame.away_score }} - {{ hoveredGame.home_score }}
        </span>
        <span 
          v-else
          :class="['font-semibold text-[10px] px-1 rounded shrink-0', activeTicker === 'nfl' ? 'text-amber-400' : 'text-emerald-400']"
        >
          {{ hoveredGame.game_time || hoveredGame.time }}
        </span>
      </div>
      <div class="text-slate-300 text-[11px] leading-relaxed flex items-start gap-1">
        <span v-if="hoveredGame.is_live || hoveredGame.status === 'IN_PROGRESS'" class="text-red-400 shrink-0">🔴</span>
        <span v-else-if="activeTicker === 'college'" class="text-emerald-400 shrink-0">🔥</span>
        <span v-else class="text-amber-400 shrink-0">🏈</span>
        <span>{{ hoveredGame.overview || (activeTicker === 'nfl' ? hoveredGame.note : hoveredGame.prospectFocus) }}</span>
      </div>
      <!-- Stadium & Network Broadcast (if present from DB) -->
      <div v-if="hoveredGame.tv_network || hoveredGame.stadium" class="text-[10px] text-slate-400 mt-1.5 pt-1.5 border-t border-slate-800/80 flex items-center justify-between gap-2">
        <span v-if="hoveredGame.stadium" class="truncate text-slate-400">📍 {{ hoveredGame.stadium }}</span>
        <span v-if="hoveredGame.tv_network" class="font-bold uppercase tracking-wider text-slate-300 bg-slate-800 px-1 py-0.2 rounded shrink-0">📺 {{ hoveredGame.tv_network }}</span>
      </div>
      <!-- Arrow Tip -->
      <div class="absolute -top-1 left-1/2 -translate-x-1/2 w-2 h-2 bg-slate-900 rotate-45 border-t border-l border-slate-700"></div>
    </div>

    <!-- 2. Main Two-Column Layout Container -->
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        
        <!-- Primary Column: Articles & Visualizations (2 Cols / ~66%) -->
        <div class="lg:col-span-2 space-y-4">
          <div class="flex items-center justify-between">
            <h2 class="text-lg font-bold text-slate-900 flex items-center gap-2">
              <span>📊</span> Visualizations & Deep Dives
            </h2>
            <router-link to="/nfl/visualizations" class="text-xs font-semibold text-blue-600 hover:text-blue-500 hover:underline">
              View All Visuals →
            </router-link>
          </div>

          <!-- Featured Visualization & Deep Dive Cards -->
          <article 
            v-for="article in articles" 
            :key="article.id"
            class="bg-white border border-slate-200 rounded-xl p-5 hover:border-blue-400 hover:shadow-xs transition-all cursor-pointer group"
          >
            <!-- Badge, Read Time, and Linked Team / Player Badges -->
            <div class="flex items-center gap-2 mb-2.5 flex-wrap">
              <span :class="['px-2 py-0.5 rounded text-xs font-bold', getBadgeClasses(article.badge_color)]">
                {{ article.category }}
              </span>
              <span class="text-xs text-slate-400">{{ formatArticleDate(article.published_date) }} • {{ article.read_time }}</span>

              <!-- Linked NFL Team Badge -->
              <router-link
                v-if="article.nfl_team_detail || article.nfl_team"
                :to="`/nfl/teams/${article.nfl_team_detail?.abbreviation || article.nfl_team}`"
                @click.stop
                class="inline-flex items-center gap-1 px-2 py-0.5 rounded text-[11px] font-bold text-white shadow-2xs hover:opacity-90 transition-opacity"
                :style="{ backgroundColor: getTeamColor(article.nfl_team_detail?.abbreviation || article.nfl_team) }"
              >
                <span>🏈</span>
                <span>{{ article.nfl_team_detail?.full_name || getTeamName(article.nfl_team) }}</span>
              </router-link>

              <!-- Linked Player Badge -->
              <router-link
                v-if="article.player_detail || article.player_name"
                to="/players"
                @click.stop
                class="inline-flex items-center gap-1 px-2 py-0.5 rounded text-[11px] font-semibold bg-slate-100 hover:bg-slate-200 text-slate-700 transition-colors border border-slate-200"
              >
                <span>👤</span>
                <span>{{ article.player_detail ? `${article.player_detail.first_name} ${article.player_detail.last_name}` : article.player_name }}</span>
              </router-link>

              <!-- Linked College Program Badge -->
              <router-link
                v-if="article.college_detail || article.college_name"
                to="/college/teams"
                @click.stop
                class="inline-flex items-center gap-1 px-2 py-0.5 rounded text-[11px] font-semibold bg-emerald-50 hover:bg-emerald-100 text-emerald-800 border border-emerald-200/60 transition-colors"
              >
                <span>🎓</span>
                <span>{{ article.college_detail?.name || article.college_name }}</span>
              </router-link>
            </div>

            <h3 class="text-base font-bold text-slate-900 group-hover:text-blue-600 transition-colors">
              {{ article.title }}
            </h3>

            <p class="text-xs sm:text-sm text-slate-600 mt-1.5 leading-relaxed">
              {{ article.summary }}
            </p>

            <!-- Mock Chart Graphic Preview -->
            <div v-if="article.graphic_type" class="mt-3.5 h-28 bg-slate-50 border border-slate-100 rounded-lg flex items-center justify-center text-xs text-slate-400 font-mono px-4 text-center">
              [ {{ article.graphic_type }} ]
            </div>

            <!-- Footer Strip & Call to Action -->
            <div class="mt-3.5 pt-3 border-t border-slate-100 flex items-center justify-between text-xs text-slate-500">
              <span v-if="article.tagline" class="font-medium truncate">{{ article.tagline }}</span>
              <span v-else-if="article.nfl_team_detail || article.nfl_team" class="font-semibold text-slate-600 truncate">
                Linked Team: {{ article.nfl_team_detail?.full_name || getTeamName(article.nfl_team) }}
              </span>
              <span v-else class="text-slate-400">Analytic Breakdown</span>

              <span class="text-blue-600 font-semibold group-hover:translate-x-0.5 transition-transform flex items-center gap-1 shrink-0">
                {{ article.call_to_action || 'Read Analysis →' }}
              </span>
            </div>
          </article>
        </div>

        <!-- Secondary Column: 2027 Draft Movers Sidebar (1 Col / ~34%) -->
        <aside class="space-y-4">
          <div class="flex items-center justify-between">
            <h2 class="text-lg font-bold text-slate-900 flex items-center gap-1.5">
              <span>📈</span> 2027 Draft Movers
            </h2>
            <router-link to="/players" class="text-xs font-semibold text-blue-600 hover:text-blue-500 hover:underline">
              All Prospects →
            </router-link>
          </div>

          <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-xs space-y-3">
            <div class="text-xs font-semibold text-slate-400 uppercase tracking-wider pb-2 border-b border-slate-100 flex justify-between">
              <span>Prospect</span>
              <span>Movement</span>
            </div>

            <!-- Prospects List -->
            <div class="divide-y divide-slate-100 text-xs">
              <!-- Prospect 1: Jeremiah Smith -->
              <div class="py-2.5 flex items-center justify-between">
                <div>
                  <div class="font-bold text-slate-900 text-sm">Jeremiah Smith</div>
                  <div class="text-slate-500">WR • Ohio State</div>
                </div>
                <div class="text-right">
                  <span class="font-bold text-emerald-600 text-xs bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200/60">
                    ▲ #1 (+2)
                  </span>
                  <div class="text-[11px] text-slate-400 mt-0.5">Consensus 1.01</div>
                </div>
              </div>

              <!-- Prospect 2: Colin Simmons -->
              <div class="py-2.5 flex items-center justify-between">
                <div>
                  <div class="font-bold text-slate-900 text-sm">Colin Simmons</div>
                  <div class="text-slate-500">EDGE • Texas</div>
                </div>
                <div class="text-right">
                  <span class="font-bold text-emerald-600 text-xs bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200/60">
                    ▲ #4 (+6)
                  </span>
                  <div class="text-[11px] text-slate-400 mt-0.5">13.5 Sacks in '26</div>
                </div>
              </div>

              <!-- Prospect 3: Ryan Williams -->
              <div class="py-2.5 flex items-center justify-between">
                <div>
                  <div class="font-bold text-slate-900 text-sm">Ryan Williams</div>
                  <div class="text-slate-500">WR • Alabama</div>
                </div>
                <div class="text-right">
                  <span class="font-bold text-emerald-600 text-xs bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200/60">
                    ▲ #3 (+1)
                  </span>
                  <div class="text-[11px] text-slate-400 mt-0.5">9.72 RAS</div>
                </div>
              </div>

              <!-- Prospect 4: Dylan Raiola -->
              <div class="py-2.5 flex items-center justify-between">
                <div>
                  <div class="font-bold text-slate-900 text-sm">Dylan Raiola</div>
                  <div class="text-slate-500">QB • Nebraska</div>
                </div>
                <div class="text-right">
                  <span class="font-bold text-red-600 text-xs bg-red-50 px-2 py-0.5 rounded border border-red-200/60">
                    ▼ #9 (-4)
                  </span>
                  <div class="text-[11px] text-slate-400 mt-0.5">Under-pressure dip</div>
                </div>
              </div>
            </div>

            <!-- Note on movement methodology -->
            <p class="text-[11px] text-slate-400 pt-1">
              *Rank movement reflects weekly consensus board shifts based on game grades and athletic testing.
            </p>

            <!-- Direct Bridge to the Simulator (Call to Action) -->
            <div class="pt-2">
              <router-link
                to="/mock-draft"
                class="block w-full py-2.5 px-4 text-center rounded-lg text-xs font-bold text-white bg-blue-600 hover:bg-blue-500 shadow-sm hover:shadow transition-all duration-150 cursor-pointer"
              >
                Launch 2027 Mock Simulator →
              </router-link>
            </div>
          </div>
        </aside>

      </div>
    </div>
  </div>
</template>

<script>
import api from '../api'

export default {
  name: 'HomeView',
  data() {
    return {
      activeTicker: 'nfl',
      hoveredGame: null,
      tooltipPos: { x: 0, y: 0 },
      loadingGames: false,
      gamesError: null,
      nflGames: [],
      collegeGames: [],
      articles: [
        {
          id: 1,
          title: "Inside Andy Reid's 2026 Passing Offense: How Patrick Mahomes Manipulates Two-High Shells",
          category: 'Chiefs Film Room & Scheme Analysis',
          badge_color: 'red',
          published_date: '2026-10-29',
          read_time: '6 min read',
          summary: "A deep dive into Kansas City's red-zone spacing, Patrick Mahomes' pre-snap diagnostics, and how the Chiefs generate explosive play efficiency against split-safety coverages in 2026.",
          graphic_type: 'Interactive Quarterback Pass Location & EPA by Coverage Scatter Plot',
          call_to_action: 'Read Chiefs Film Study →',
          tagline: '🎯 Film Breakdown • Mahomes EPA vs Split-Safety',
          nfl_team: 'KC',
          player_name: 'Patrick Mahomes'
        },
        {
          id: 2,
          title: '2027 WR Separation vs. Contested Catch Rate',
          category: 'Interactive D3 Chart',
          badge_color: 'emerald',
          published_date: '2026-10-28',
          read_time: '5 min read',
          summary: 'An interactive scatter plot tracking Jeremiah Smith and Ryan Williams across true separation yards, route depth, and third-down target efficiency against Power 4 coverage schemes.',
          graphic_type: 'Interactive Scatter Plot Graphic Placeholder',
          call_to_action: 'Explore Chart →',
          tagline: '🎯 Targets: Jeremiah Smith, Ryan Williams',
          player_name: 'Jeremiah Smith',
          college_name: 'Ohio State'
        },
        {
          id: 3,
          title: 'The 2027 Salary Cap Cliff: Which Contenders Face Dead Money Traps?',
          category: 'Cap Simulation Model',
          badge_color: 'purple',
          published_date: '2026-10-26',
          read_time: '8 min read',
          summary: 'Visualizing void year rollovers, restructure penalties, and franchise tag projections for Dallas, Kansas City, and Baltimore ahead of the upcoming free agency market.',
          graphic_type: 'Stacked Bar Chart of Cap Obligations & Dead Money',
          call_to_action: 'Read Analysis →',
          tagline: '💰 Includes interactive cut/restructure preview',
          nfl_team: 'KC'
        },
        {
          id: 4,
          title: 'Bend & Burst: Comparing Colin Simmons to Micah Parsons at Age 20',
          category: 'Athletic Testing Breakdown',
          badge_color: 'blue',
          published_date: '2026-10-24',
          read_time: '4 min read',
          summary: 'A deep-dive radar chart comparing 10-yard splits, 3-cone flexibility, and Relative Athletic Score (RAS) projections between Texas edge phenom Colin Simmons and NFL All-Pro Micah Parsons.',
          graphic_type: 'Radar Chart Comparison: 9.55 vs 9.88 RAS',
          call_to_action: 'View Radar Chart →',
          tagline: '⚡ RAS Comparison: 9.55 vs 9.88',
          nfl_team: 'DAL',
          player_name: 'Colin Simmons',
          college_name: 'Texas'
        }
      ]
    }
  },
  computed: {
    displayedGames() {
      return this.activeTicker === 'nfl' ? this.nflGames : this.collegeGames
    }
  },
  mounted() {
    window.addEventListener('scroll', this.onScroll, { passive: true })
    this.fetchMarqueeGames()
    this.fetchArticles()
  },
  beforeUnmount() {
    window.removeEventListener('scroll', this.onScroll)
  },
  methods: {
    async fetchMarqueeGames() {
      this.loadingGames = true
      this.gamesError = null
      try {
        const [nflRes, collegeRes] = await Promise.all([
          api.get('/games/nfl/ticker/'),
          api.get('/games/college/ticker/')
        ])
        this.nflGames = Array.isArray(nflRes.data) ? nflRes.data : (nflRes.data?.results || [])
        this.collegeGames = Array.isArray(collegeRes.data) ? collegeRes.data : (collegeRes.data?.results || [])
      } catch (err) {
        console.error('Failed to load ticker games from database:', err)
        this.gamesError = 'Unable to connect to games database'
      } finally {
        this.loadingGames = false
      }
    },
    async fetchArticles() {
      try {
        const res = await api.get('/articles/')
        if (Array.isArray(res.data) && res.data.length > 0) {
          this.articles = res.data
        }
      } catch (err) {
        // Fallback articles in data() remain active
      }
    },
    formatArticleDate(dateStr) {
      if (!dateStr) return ''
      if (dateStr.includes(',')) return dateStr
      const parts = dateStr.split('-')
      if (parts.length === 3) {
        const d = new Date(parts[0], parts[1] - 1, parts[2])
        return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })
      }
      return dateStr
    },
    getBadgeClasses(color) {
      if (color === 'red') return 'bg-red-100 text-red-800'
      if (color === 'emerald') return 'bg-emerald-100 text-emerald-800'
      if (color === 'purple') return 'bg-purple-100 text-purple-800'
      if (color === 'blue') return 'bg-blue-100 text-blue-800'
      return 'bg-slate-100 text-slate-800'
    },
    getTeamColor(abbr) {
      const colors = {
        KC: '#E31837',
        DAL: '#003594',
        BAL: '#241773',
        CHI: '#0B162A',
        MIN: '#4F2683',
        GB: '#203731',
        SF: '#AA0000',
        PHI: '#004C54'
      }
      return colors[abbr] || '#1e293b'
    },
    getTeamName(abbr) {
      const names = {
        KC: 'Kansas City Chiefs',
        DAL: 'Dallas Cowboys',
        BAL: 'Baltimore Ravens',
        CHI: 'Chicago Bears',
        MIN: 'Minnesota Vikings',
        GB: 'Green Bay Packers',
        SF: 'San Francisco 49ers',
        PHI: 'Philadelphia Eagles'
      }
      return names[abbr] || abbr
    },
    onGameHover(game, event) {
      this.hoveredGame = game
      const rect = event.currentTarget.getBoundingClientRect()
      const halfWidth = 115
      const targetX = rect.left + rect.width / 2
      const clampedX = Math.max(halfWidth + 12, Math.min(window.innerWidth - halfWidth - 12, targetX))
      this.tooltipPos = {
        x: clampedX,
        y: rect.bottom + 8
      }
    },
    onGameLeave() {
      this.hoveredGame = null
    },
    onScroll() {
      if (this.hoveredGame) {
        this.hoveredGame = null
      }
    }
  }
}
</script>
