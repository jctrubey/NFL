<template>
  <div>
    <!-- 1. Top Section: Narrow Full-Length Matchups Band -->
    <section class="-mt-8 -mx-4 sm:-mx-6 lg:-mx-8 mb-6 bg-white border-b border-slate-200 shadow-2xs">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-2">
        <div class="flex items-center gap-3 overflow-hidden text-xs">
          <!-- Left: Title & League Dropdown Toggle (Inline) -->
          <div class="flex items-center gap-2 shrink-0 pr-3 border-r border-slate-200">
            <span class="font-bold text-slate-900 uppercase tracking-wider text-[11px] flex items-center gap-1.5 select-none">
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

          <!-- Inline Matchups Ticker Items -->
          <div class="flex items-center gap-4 overflow-x-auto no-scrollbar py-0.5 divide-x divide-slate-100 flex-1">
            <!-- NFL Matchups -->
            <template v-if="activeTicker === 'nfl'">
              <div 
                v-for="game in nflGames" 
                :key="game.id" 
                class="flex items-center gap-2 pl-4 first:pl-0 shrink-0 hover:text-blue-600 cursor-pointer transition-colors group"
              >
                <span class="font-bold text-slate-900 group-hover:text-blue-600">{{ game.matchup }}</span>
                <span class="text-amber-600 font-semibold bg-amber-50 px-1.5 py-0.5 rounded text-[11px] border border-amber-200/60">
                  {{ game.time }}
                </span>
                <span class="text-slate-500 text-[11px] hidden sm:inline">
                  &bull; {{ game.note }}
                </span>
              </div>
            </template>

            <!-- College Matchups -->
            <template v-else>
              <div 
                v-for="game in collegeGames" 
                :key="game.id" 
                class="flex items-center gap-2 pl-4 first:pl-0 shrink-0 hover:text-blue-600 cursor-pointer transition-colors group"
              >
                <span class="font-bold text-slate-900 group-hover:text-blue-600">{{ game.matchup }}</span>
                <span class="text-emerald-600 font-semibold bg-emerald-50 px-1.5 py-0.5 rounded text-[11px] border border-emerald-200/60">
                  {{ game.time }}
                </span>
                <span class="text-slate-600 text-[11px] font-medium hidden sm:inline">
                  &bull; 🔥 {{ game.prospectFocus }}
                </span>
              </div>
            </template>
          </div>

          <!-- Link to Games Page -->
          <router-link 
            :to="activeTicker === 'nfl' ? '/nfl/games' : '/college/games'" 
            class="shrink-0 text-[11px] font-semibold text-blue-600 hover:text-blue-700 pl-2 hidden md:inline-flex items-center gap-0.5"
          >
            All Games →
          </router-link>
        </div>
      </div>
    </section>

    <!-- 2. Main Two-Column Layout -->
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

        <!-- Featured Visualization Card 1 (D3 Chart Preview) -->
        <article class="bg-white border border-slate-200 rounded-xl p-5 hover:border-blue-400 hover:shadow-xs transition-all cursor-pointer group">
          <div class="flex items-center gap-2 mb-2.5">
            <span class="px-2 py-0.5 rounded text-xs font-bold bg-emerald-100 text-emerald-800">
              Interactive D3 Chart
            </span>
            <span class="text-xs text-slate-400">Oct 28, 2026 • 5 min read</span>
          </div>

          <h3 class="text-base font-bold text-slate-900 group-hover:text-blue-600 transition-colors">
            2027 WR Separation vs. Contested Catch Rate
          </h3>

          <p class="text-xs sm:text-sm text-slate-600 mt-1.5 leading-relaxed">
            An interactive scatter plot tracking Jeremiah Smith and Ryan Williams across true separation yards, route depth, and third-down target efficiency against Power 4 coverage schemes.
          </p>

          <!-- Mock Chart Graphic Preview -->
          <div class="mt-3.5 h-28 bg-slate-50 border border-slate-100 rounded-lg flex items-center justify-center text-xs text-slate-400 font-mono">
            [ Interactive Scatter Plot Graphic Placeholder ]
          </div>

          <div class="mt-3.5 pt-3 border-t border-slate-100 flex items-center justify-between text-xs text-slate-500">
            <span class="font-medium">🎯 Targets: Jeremiah Smith, Ryan Williams</span>
            <span class="text-blue-600 font-semibold group-hover:translate-x-0.5 transition-transform flex items-center gap-1">
              Explore Chart →
            </span>
          </div>
        </article>

        <!-- Featured Card 2 (Salary Cap Article) -->
        <article class="bg-white border border-slate-200 rounded-xl p-5 hover:border-blue-400 hover:shadow-xs transition-all cursor-pointer group">
          <div class="flex items-center gap-2 mb-2.5">
            <span class="px-2 py-0.5 rounded text-xs font-bold bg-purple-100 text-purple-800">
              Cap Simulation Model
            </span>
            <span class="text-xs text-slate-400">Oct 26, 2026 • 8 min read</span>
          </div>

          <h3 class="text-base font-bold text-slate-900 group-hover:text-blue-600 transition-colors">
            The 2027 Salary Cap Cliff: Which Contenders Face Dead Money Traps?
          </h3>

          <p class="text-xs sm:text-sm text-slate-600 mt-1.5 leading-relaxed">
            Visualizing void year rollovers, restructure penalties, and franchise tag projections for Dallas, Kansas City, and Baltimore ahead of the upcoming free agency market.
          </p>

          <div class="mt-3.5 pt-3 border-t border-slate-100 flex items-center justify-between text-xs text-slate-500">
            <span class="font-medium">💰 Includes interactive cut/restructure preview</span>
            <span class="text-blue-600 font-semibold group-hover:translate-x-0.5 transition-transform flex items-center gap-1">
              Read Analysis →
            </span>
          </div>
        </article>

        <!-- Featured Card 3 (Combine Analytics) -->
        <article class="bg-white border border-slate-200 rounded-xl p-5 hover:border-blue-400 hover:shadow-xs transition-all cursor-pointer group">
          <div class="flex items-center gap-2 mb-2.5">
            <span class="px-2 py-0.5 rounded text-xs font-bold bg-blue-100 text-blue-800">
              Athletic Testing Breakdown
            </span>
            <span class="text-xs text-slate-400">Oct 24, 2026 • 4 min read</span>
          </div>

          <h3 class="text-base font-bold text-slate-900 group-hover:text-blue-600 transition-colors">
            Bend & Burst: Comparing Colin Simmons to Micah Parsons at Age 20
          </h3>

          <p class="text-xs sm:text-sm text-slate-600 mt-1.5 leading-relaxed">
            A deep-dive radar chart comparing 10-yard splits, 3-cone flexibility, and Relative Athletic Score (RAS) projections between Texas edge phenom Colin Simmons and NFL All-Pro Micah Parsons.
          </p>

          <div class="mt-3.5 pt-3 border-t border-slate-100 flex items-center justify-between text-xs text-slate-500">
            <span class="font-medium">⚡ RAS Comparison: 9.55 vs 9.88</span>
            <span class="text-blue-600 font-semibold group-hover:translate-x-0.5 transition-transform flex items-center gap-1">
              View Radar Chart →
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
</template>

<script>
export default {
  name: 'HomeView',
  data() {
    return {
      activeTicker: 'nfl',
      nflGames: [
        {
          id: 1,
          matchup: 'DAL @ PHI',
          time: 'Sun 4:25 PM',
          note: 'NFC East Rivalry • Micah Parsons pass rush'
        },
        {
          id: 2,
          matchup: 'BAL @ KC',
          time: 'Sun 8:20 PM',
          note: 'MVP Showdown: Lamar Jackson vs. Patrick Mahomes'
        },
        {
          id: 3,
          matchup: 'CHI @ GB',
          time: 'Sun 1:00 PM',
          note: 'Divisional Clash • Caleb Williams on road'
        },
        {
          id: 4,
          matchup: 'DET @ MIN',
          time: 'Sun 1:00 PM',
          note: 'NFC North Title Race • Justin Jefferson target share'
        }
      ],
      collegeGames: [
        {
          id: 1,
          matchup: '#2 OSU @ #5 PSU',
          time: 'Sat 12:00 PM',
          prospectFocus: 'Jeremiah Smith (#1 WR) vs. elite Big Ten secondary'
        },
        {
          id: 2,
          matchup: '#1 TEX @ #4 UGA',
          time: 'Sat 3:30 PM',
          prospectFocus: 'Colin Simmons (#1 EDGE) SEC trench showcase'
        },
        {
          id: 3,
          matchup: '#8 BAMA @ #12 LSU',
          time: 'Sat 7:30 PM',
          prospectFocus: 'Ryan Williams (WR) deep-threat battle in Death Valley'
        },
        {
          id: 4,
          matchup: 'NEB @ #14 MICH',
          time: 'Sat 3:30 PM',
          prospectFocus: 'Dylan Raiola (QB) road test against defensive front'
        }
      ]
    }
  }
}
</script>
