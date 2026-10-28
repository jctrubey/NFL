<template>
  <div class="space-y-6">
    <PlayerTable 
      fixed-type="COLLEGE_PROSPECT"
      title="College Football Prospects"
      subtitle="2027 NFL Draft eligible prospects, collegiate stats, and athletic testing measurements"
    />
  </div>
</template>

<script>
import PlayerTable from '../components/PlayerTable.vue'

export default {
  name: 'CollegePlayersView',
  components: {
    PlayerTable
  }
}
</script>
