import { createRouter, createWebHistory } from 'vue-router'
import Home from '@/views/Home.vue'
import Todo from '@/views/Todo.vue'
import Finance from '@/views/Finance.vue'
const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
        path:'/',
        component:Home
    },
    {
        path:'/todo',
        component:Todo
    },
    {
        path:'/finance',
        component:Finance
    }
  ],
})

export default router
