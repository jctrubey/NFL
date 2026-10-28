<template>
  <div class="flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
    <div class="w-full max-w-md space-y-8 bg-white border border-slate-200 rounded-2xl p-8 sm:p-10 shadow-xs">
      <!-- Header -->
      <div class="text-center">
        <span class="text-4xl">🏈</span>
        <h2 class="mt-3 text-2xl font-bold tracking-tight text-slate-900">
          Sign in to your account
        </h2>
        <p class="mt-2 text-xs text-slate-500">
          Access your saved mock drafts, big boards, and salary cap simulations
        </p>
      </div>

      <!-- Form (Placeholder - non-functional for now) -->
      <form class="mt-8 space-y-5" @submit.prevent>
        <!-- Email Input -->
        <div>
          <label for="email" class="block text-xs font-semibold text-slate-700 uppercase tracking-wider mb-1.5">
            Email address
          </label>
          <div class="relative">
            <input
              id="email"
              v-model="email"
              type="email"
              autocomplete="email"
              required
              placeholder="you@example.com"
              class="w-full px-3.5 py-2.5 bg-slate-50/50 border border-slate-300 rounded-lg text-sm text-slate-900 placeholder-slate-400 focus:bg-white focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all"
            />
          </div>
        </div>

        <!-- Password Input -->
        <div>
          <div class="flex items-center justify-between mb-1.5">
            <label for="password" class="block text-xs font-semibold text-slate-700 uppercase tracking-wider">
              Password
            </label>
            <a href="#" class="text-xs font-medium text-blue-600 hover:text-blue-500 transition-colors" @click.prevent>
              Forgot password?
            </a>
          </div>
          <div class="relative">
            <input
              id="password"
              v-model="password"
              type="password"
              autocomplete="current-password"
              required
              placeholder="••••••••"
              class="w-full px-3.5 py-2.5 bg-slate-50/50 border border-slate-300 rounded-lg text-sm text-slate-900 placeholder-slate-400 focus:bg-white focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all"
            />
          </div>
        </div>

        <!-- Remember Me Checkbox -->
        <div class="flex items-center">
          <input
            id="remember-me"
            v-model="rememberMe"
            type="checkbox"
            class="h-4 w-4 rounded border-slate-300 text-blue-600 focus:ring-blue-500 cursor-pointer"
          />
          <label for="remember-me" class="ml-2 block text-xs text-slate-600 cursor-pointer select-none">
            Remember me for 30 days
          </label>
        </div>

        <!-- Submit Button -->
        <div>
          <button
            type="submit"
            class="w-full flex justify-center py-2.5 px-4 border border-transparent rounded-lg text-sm font-semibold text-white bg-blue-600 hover:bg-blue-500 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 shadow-sm transition-all duration-150 cursor-pointer"
          >
            Sign In
          </button>
        </div>
      </form>

      <!-- Footer / Sign up link -->
      <div class="text-center pt-2 border-t border-slate-100">
        <p class="text-xs text-slate-500">
          Don't have an account?
          <a href="#" class="font-semibold text-blue-600 hover:text-blue-500 ml-1 transition-colors" @click.prevent>
            Create an account
          </a>
        </p>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'LoginView',
  data() {
    return {
      email: '',
      password: '',
      rememberMe: false
    }
  }
}
</script>

