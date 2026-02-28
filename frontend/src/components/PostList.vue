<template>
  <div>
    <h1>Posts</h1>
    <p v-if="loading">Loading...</p>
    <p v-if="error">{{ error }}</p>
    <ul>
      <li v-for="post in posts" :key="post.id">
        {{ post.title }}
      </li>
    </ul>
  </div>
</template>

<script>
import api from '../api'

export default {
  data() {
    return {
      posts: [],
      loading: false,
      error: null,
    }
  },
  async mounted() {
    this.loading = true
    try {
      const response = await api.get('/posts/')
      this.posts = response.data
    } catch (err) {
      this.error = 'Failed to load posts'
    } finally {
      this.loading = false
    }
  }
}
</script>