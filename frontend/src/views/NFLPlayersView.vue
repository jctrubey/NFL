<template>
  <div class="space-y-6">
    <PlayerTable 
      fixed-type="NFL_PROS"
      title="NFL Players & Free Agents"
      subtitle="Active NFL roster players, free agents, and career athletic metrics"
    />
  </div>
</template>

<script>
import PlayerTable from '../components/PlayerTable.vue'

export default {
  name: 'NFLPlayersView',
  components: {
    PlayerTable
  }
}
</script>
