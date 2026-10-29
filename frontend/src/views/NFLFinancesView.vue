<template>
  <div class="space-y-6">
    <!-- Breadcrumb / Back Link -->
    <div class="flex items-center gap-2 text-xs text-slate-500">
      <router-link to="/nfl/teams" class="hover:text-blue-600 font-semibold flex items-center gap-1">
        ← Back to NFL Teams
      </router-link>
      <template v-if="teamCode">
        <span>/</span>
        <router-link :to="`/nfl/teams/${teamCode}`" class="hover:text-blue-600 font-semibold">
          {{ teamCode }} Team Page
        </router-link>
        <span>/</span>
        <span class="text-slate-800 font-bold">Finances & Salary Cap</span>
      </template>
    </div>

    <!-- Main Header Card -->
    <div class="bg-white rounded-xl border border-slate-200 p-6 sm:p-8 shadow-xs">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <div class="flex items-center gap-2.5 flex-wrap">
            <h1 class="text-2xl sm:text-3xl font-extrabold text-slate-900 tracking-tight">
              {{ teamCode ? `${teamCode} Finances & Salary Cap` : 'NFL Finances & Salary Cap' }}
            </h1>
            <span class="px-2.5 py-0.5 rounded text-xs font-bold bg-amber-50 text-amber-800 border border-amber-300">
              Under Development
            </span>
          </div>
          <p class="text-slate-600 mt-2 text-sm max-w-2xl">
            {{ teamCode
              ? `Future home of the ${teamCode} financial breakdown, multi-year salary cap projections, active contracts, and cap casualty simulations.`
              : 'League-wide salary cap tracking, franchise dead money burdens, contract databases, and interactive cap management tools.'
            }}
          </p>
        </div>

        <div v-if="teamCode" class="shrink-0">
          <router-link
            :to="`/nfl/teams/${teamCode}`"
            class="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg bg-slate-900 hover:bg-slate-800 text-white text-xs font-semibold shadow-xs transition-colors"
          >
            ← Return to {{ teamCode }} Overview
          </router-link>
        </div>
      </div>
    </div>

    <!-- Notice / Non-functional Banner -->
    <div class="bg-blue-50 border border-blue-200 rounded-xl p-5 text-sm text-blue-900 shadow-xs flex items-start gap-3">
      <span class="text-xl">ℹ️</span>
      <div>
        <h2 class="font-bold text-blue-950">Module Notice: Salary Cap Engine Pending Integration</h2>
        <p class="text-xs text-blue-800 mt-1 leading-relaxed">
          The financial and salary cap engine is currently in development. When complete, this view will feature live contract tables, base salary vs. signing bonus prorations, restructure calculators, and dead money estimations for the {{ teamCode || 'selected franchise' }}.
        </p>
      </div>
    </div>

    <!-- Placeholder Metrics Grid -->
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      <div class="bg-white rounded-xl border border-slate-200 p-5 shadow-xs">
        <div class="text-[11px] font-bold text-slate-400 uppercase tracking-wider">Projected Cap Space</div>
        <div class="text-2xl font-black text-emerald-600 mt-1">$18,450,000</div>
        <div class="text-[11px] text-slate-400 mt-1">2026 Top 51 Cap Space (Est.)</div>
      </div>

      <div class="bg-white rounded-xl border border-slate-200 p-5 shadow-xs">
        <div class="text-[11px] font-bold text-slate-400 uppercase tracking-wider">Active Cap Liabilities</div>
        <div class="text-2xl font-black text-slate-900 mt-1">$238,120,000</div>
        <div class="text-[11px] text-slate-400 mt-1">Committed to active roster</div>
      </div>

      <div class="bg-white rounded-xl border border-slate-200 p-5 shadow-xs">
        <div class="text-[11px] font-bold text-slate-400 uppercase tracking-wider">Dead Money</div>
        <div class="text-2xl font-black text-red-600 mt-1">$14,230,000</div>
        <div class="text-[11px] text-slate-400 mt-1">Prorated dead cap charges</div>
      </div>

      <div class="bg-white rounded-xl border border-slate-200 p-5 shadow-xs">
        <div class="text-[11px] font-bold text-slate-400 uppercase tracking-wider">2027 Cap Outlook</div>
        <div class="text-2xl font-black text-blue-600 mt-1">+$42,100,000</div>
        <div class="text-[11px] text-slate-400 mt-1">Effective space with rollovers</div>
      </div>
    </div>

    <!-- Placeholder Content Wireframe -->
    <div class="bg-white rounded-xl border border-dashed border-slate-300 p-12 text-center text-slate-400">
      <div class="text-3xl mb-2">📊</div>
      <h3 class="text-sm font-bold text-slate-700">Contract Table & Cap Simulator Placeholder</h3>
      <p class="text-xs text-slate-400 mt-1 max-w-md mx-auto">
        Individual player contracts, cap hit rankings, guarantees, and waiver release calculations will be displayed here once connected.
      </p>
    </div>
  </div>
</template>

<script>
export default {
  name: 'NFLFinancesView',
  computed: {
    teamCode() {
      const code = this.$route.params.id || this.$route.query.team || this.$route.query.college
      return code ? code.toString().toUpperCase() : ''
    }
  }
}
</script>
