import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'home',
    component: () => import('./views/HomeView.vue')
  },
  {
    path: '/players',
    name: 'all-players',
    component: () => import('./views/AllPlayersView.vue')
  },
  {
    path: '/college/players',
    name: 'college-players',
    component: () => import('./views/CollegePlayersView.vue')
  },
  {
    path: '/college/teams',
    name: 'college-teams',
    component: () => import('./views/CollegeTeamsView.vue')
  },
  {
    path: '/college/teams/:id',
    name: 'college-team-detail',
    component: () => import('./views/CollegeTeamDetailView.vue')
  },
  {
    path: '/college/teams/:id/finances',
    name: 'college-team-finances',
    component: () => import('./views/NFLFinancesView.vue')
  },
  {
    path: '/college/games',
    name: 'college-games',
    component: () => import('./views/CollegeGamesView.vue')
  },
  {
    path: '/college/visualizations',
    name: 'college-visualizations',
    component: () => import('./views/CollegeVisualizationsView.vue')
  },
  {
    path: '/nfl/players',
    name: 'nfl-players',
    component: () => import('./views/NFLPlayersView.vue')
  },
  {
    path: '/nfl/teams',
    name: 'nfl-teams',
    component: () => import('./views/NFLTeamsView.vue')
  },
  {
    path: '/nfl/teams/:id',
    name: 'nfl-team-detail',
    component: () => import('./views/NFLTeamDetailView.vue')
  },
  {
    path: '/nfl/teams/:id/finances',
    name: 'nfl-team-finances',
    component: () => import('./views/NFLFinancesView.vue')
  },
  {
    path: '/nfl/games',
    name: 'nfl-games',
    component: () => import('./views/NFLGamesView.vue')
  },
  {
    path: '/nfl/finances',
    name: 'nfl-finances',
    component: () => import('./views/NFLFinancesView.vue')
  },
  {
    path: '/nfl/visualizations',
    name: 'nfl-visualizations',
    component: () => import('./views/NFLVisualizationsView.vue')
  },
  {
    path: '/mock-draft',
    name: 'mock-draft',
    component: () => import('./views/MockDraftView.vue')
  },
  {
    path: '/login',
    name: 'login',
    component: () => import('./views/LoginView.vue')
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router

