<template>
  
   <div class="home">
      <Header class="header_app"></Header>
      <SideNav class="sidenav_app"></SideNav>
      <main class="content">
        <router-view></router-view>
      </main>
      <!-- <a href="http://s05.flagcounter.com/more/wr"><img src="https://s05.flagcounter.com/count2/wr/bg_FFFFFF/txt_000000/border_CCCCCC/columns_4/maxflags_12/viewers_0/labels_0/pageviews_0/flags_0/percent_0/" alt="Flag Counter" border="0"></a> -->
   </div>

  
</template>

<script setup lang="ts">
import { RouterView } from 'vue-router';
    import Header from './components/Header.vue';
    import SideNav from './components/SideNav.vue';
</script>

<style>
  *{
    padding: 0;
    margin: 0;
    list-style: none;
    box-sizing: border-box;
  }
  .home {
    height: 100vh;
    display: grid;
    /* 写二个代表 划分成2列，第一个是第一列的宽度，第二个1fr意思是吃掉剩下的区域 */
    grid-template-columns: 200px 1fr;
    grid-template-rows: 64px 1fr;
  }
  .sidenav_app{
    /* 这个sidenav_app放在第1列，写2的话就是第二列 */
      grid-column: 1;
      /* 1 / 3 让sidenav_app突破下面的格子让它占满，线是从最顶上算，到最下面刚好3条 */
      grid-row: 1 / 3 ;  
  }
  /* .header_app{

  } */
  .content {
    /* background: lightgreen; */
  }
</style>