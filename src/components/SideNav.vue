<template>
    <div class="sidenav">
        <div class="logo">logo</div>
        <ul>
            <router-link to="/">Home</router-link>
            <router-link to="/todo">Todo</router-link>
            <router-link to="/finance">Finance</router-link>
        </ul>
    </div>
</template>

<script setup lang='ts'>
    import { RouterLink } from 'vue-router';
</script>

<style scoped>
    .sidenav{
        display: flex;
        flex-direction: column;
        height: 100%;
        background: lightblue;
    }
    .logo {
        height: 64px;
        border-bottom: 1px solid black;
    }
    ul {
       display: flex;
       flex-direction: column;
       text-align: center;
       gap: 30px;
    }
     .router-link-exact-active {
        color: red;
    }
</style>