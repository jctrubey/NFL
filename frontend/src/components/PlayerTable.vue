<template>
  <div class="players-container">
    <header class="header">
      <div class="header-titles">
        <h1>NFL & Prospect Database</h1>
        <p class="subtitle">Real-time player stats, combine metrics, and physical measurements</p>
      </div>

      <!-- Controls: Search & Tabs -->
      <div class="controls">
        <div class="tabs">
          <button 
            :class="['tab-btn', { active: activeFilter === 'ALL' }]" 
            @click="setFilter('ALL')"
          >
            All Players
          </button>
          <button 
            :class="['tab-btn', { active: activeFilter === 'COLLEGE_PROSPECT' }]" 
            @click="setFilter('COLLEGE_PROSPECT')"
          >
            Draft Prospects
          </button>
          <button 
            :class="['tab-btn', { active: activeFilter === 'NFL_PLAYER' }]" 
            @click="setFilter('NFL_PLAYER')"
          >
            Active NFL Players
          </button>
        </div>

        <div class="search-box">
          <input 
            v-model="searchQuery" 
            @input="onSearchInput"
            type="text" 
            placeholder="Search player, school, or team..."
          />
        </div>
      </div>
    </header>

    <!-- Loading State -->
    <div v-if="loading" class="state-box">
      <div class="spinner"></div>
      <p>Loading player data from backend...</p>
    </div>

    <!-- Error State -->
    <div v-else-if="error" class="state-box error">
      <p>⚠️ {{ error }}</p>
      <button class="retry-btn" @click="fetchPlayers">Retry</button>
    </div>

    <!-- Empty State -->
    <div v-else-if="players.length === 0" class="state-box">
      <p>No players found matching your criteria.</p>
    </div>

    <!-- Player Table -->
    <div v-else class="table-wrapper">
      <table class="player-table">
        <thead>
          <tr>
            <th>Player</th>
            <th>Pos</th>
            <th>Type</th>
            <th>School / Team</th>
            <th>Height / Wt</th>
            <th>40-Yd Dash</th>
            <th>Vertical</th>
            <th>RAS Score</th>
            <th>Draft Info</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="player in players" :key="player.id">
            <!-- Name & Number -->
            <td class="player-cell">
              <span class="player-name">{{ player.full_name }}</span>
              <span v-if="player.jersey_number" class="jersey-num">#{{ player.jersey_number }}</span>
            </td>

            <!-- Position Badge -->
            <td>
              <span :class="['badge', `pos-${player.position}`]">{{ player.position }}</span>
            </td>

            <!-- Player Type Badge -->
            <td>
              <span :class="['badge', player.player_type === 'COLLEGE_PROSPECT' ? 'badge-prospect' : 'badge-nfl']">
                {{ player.player_type === 'COLLEGE_PROSPECT' ? 'Prospect' : 'NFL' }}
              </span>
            </td>

            <!-- School / Team -->
            <td>
              <span v-if="player.player_type === 'COLLEGE_PROSPECT'" class="school-name">
                🎓 {{ player.college }}
              </span>
              <span v-else class="team-name">
                🏈 {{ player.nfl_team }} <span class="sub-school">({{ player.college }})</span>
              </span>
            </td>

            <!-- Height / Weight -->
            <td>
              <span v-if="player.measurements?.height_formatted">
                {{ player.measurements.height_formatted }} • {{ player.measurements.weight_lbs }} lbs
              </span>
              <span v-else class="text-muted">—</span>
            </td>

            <!-- 40-Yard Dash -->
            <td>
              <strong v-if="player.combine_metrics?.forty_yard_dash" class="metric-highlight">
                {{ player.combine_metrics.forty_yard_dash }}s
              </strong>
              <span v-else class="text-muted">—</span>
            </td>

            <!-- Vertical Jump -->
            <td>
              <span v-if="player.combine_metrics?.vertical_jump_inches">
                {{ player.combine_metrics.vertical_jump_inches }}"
              </span>
              <span v-else class="text-muted">—</span>
            </td>

            <!-- Relative Athletic Score (RAS) -->
            <td>
              <span 
                v-if="player.combine_metrics?.ras_score" 
                :class="['ras-badge', getRasClass(player.combine_metrics.ras_score)]"
              >
                {{ player.combine_metrics.ras_score }}
              </span>
              <span v-else class="text-muted">—</span>
            </td>

            <!-- Draft Info -->
            <td class="draft-info">
              <div v-if="player.consensus_draft_projection">
                {{ player.consensus_draft_projection }}
              </div>
              <div v-else-if="player.draft_year">
                {{ player.draft_year }} (Rd {{ player.draft_round }}, Pick {{ player.draft_pick }})
              </div>
              <span v-else class="text-muted">—</span>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <footer class="footer-stats">
      Showing <strong>{{ players.length }}</strong> player{{ players.length === 1 ? '' : 's' }}
    </footer>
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
        // If paginated response: response.data.results, else: response.data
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
      if (score >= 9.0) return 'ras-elite'
      if (score >= 8.0) return 'ras-great'
      if (score >= 5.0) return 'ras-average'
      return 'ras-low'
    }
  }
}
</script>

<style scoped>
.players-container {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  color: #1f2937;
  text-align: left;
}

.header {
  margin-bottom: 1.5rem;
}

.header-titles h1 {
  font-size: 1.85rem;
  font-weight: 700;
  margin: 0 0 0.35rem 0;
  color: #111827;
}

.subtitle {
  margin: 0;
  font-size: 0.95rem;
  color: #6b7280;
}

.controls {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 1rem;
  margin-top: 1.25rem;
}

.tabs {
  display: flex;
  background-color: #f3f4f6;
  padding: 4px;
  border-radius: 8px;
}

.tab-btn {
  background: transparent;
  border: none;
  padding: 6px 14px;
  font-size: 0.875rem;
  font-weight: 500;
  color: #4b5563;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.15s ease;
}

.tab-btn.active {
  background-color: #ffffff;
  color: #111827;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.search-box input {
  padding: 8px 14px;
  border: 1px solid #d1d5db;
  border-radius: 6px;
  font-size: 0.875rem;
  min-width: 260px;
  outline: none;
  transition: border-color 0.15s ease;
}

.search-box input:focus {
  border-color: #2563eb;
  box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.15);
}

.table-wrapper {
  overflow-x: auto;
  background-color: #ffffff;
  border-radius: 8px;
  border: 1px solid #e5e7eb;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
}

.player-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.875rem;
}

.player-table th {
  background-color: #f9fafb;
  color: #4b5563;
  font-weight: 600;
  padding: 12px 16px;
  border-bottom: 1px solid #e5e7eb;
  text-transform: uppercase;
  font-size: 0.75rem;
  letter-spacing: 0.05em;
}

.player-table td {
  padding: 12px 16px;
  border-bottom: 1px solid #f3f4f6;
  vertical-align: middle;
}

.player-table tbody tr:hover {
  background-color: #f9fafb;
}

.player-cell {
  display: flex;
  align-items: center;
  gap: 8px;
}

.player-name {
  font-weight: 600;
  color: #111827;
}

.jersey-num {
  font-size: 0.75rem;
  background: #f3f4f6;
  color: #6b7280;
  padding: 2px 5px;
  border-radius: 4px;
}

.badge {
  display: inline-block;
  padding: 2px 8px;
  font-size: 0.75rem;
  font-weight: 600;
  border-radius: 9999px;
  text-align: center;
}

.pos-QB { background: #dbeafe; color: #1e40af; }
.pos-RB { background: #dcfce7; color: #166534; }
.pos-WR { background: #fae8ff; color: #86198f; }
.pos-CB, .pos-EDGE { background: #fee2e2; color: #991b1b; }

.badge-prospect {
  background: #fef3c7;
  color: #92400e;
}

.badge-nfl {
  background: #e0e7ff;
  color: #3730a3;
}

.sub-school {
  font-size: 0.75rem;
  color: #9ca3af;
}

.metric-highlight {
  color: #111827;
}

.ras-badge {
  font-weight: 700;
  padding: 2px 6px;
  border-radius: 4px;
  font-size: 0.8rem;
}

.ras-elite { background: #dcfce7; color: #15803d; }
.ras-great { background: #e0f2fe; color: #0369a1; }
.ras-average { background: #fef9c3; color: #854d0e; }
.ras-low { background: #fee2e2; color: #b91c1c; }

.draft-info {
  font-size: 0.8rem;
  color: #4b5563;
}

.text-muted {
  color: #9ca3af;
}

.state-box {
  padding: 3rem;
  text-align: center;
  background: #ffffff;
  border-radius: 8px;
  border: 1px solid #e5e7eb;
  color: #6b7280;
}

.state-box.error {
  color: #b91c1c;
  background: #fef2f2;
  border-color: #fecaca;
}

.retry-btn {
  margin-top: 10px;
  background: #dc2626;
  color: white;
  border: none;
  padding: 6px 14px;
  border-radius: 6px;
  cursor: pointer;
}

.spinner {
  width: 32px;
  height: 32px;
  border: 3px solid #e5e7eb;
  border-top-color: #2563eb;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
  margin: 0 auto 12px auto;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.footer-stats {
  margin-top: 1rem;
  font-size: 0.85rem;
  color: #6b7280;
}
</style>

