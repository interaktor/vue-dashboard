<template>
    <div class="clock">
        <span>{{ hour }}:{{ minutes }}</span>
    </div>
</template>

<script setup lang='ts'>
  import {ref,onUnmounted} from 'vue'
  //定义日期
    const date = new Date()
    let hour = ref<number | string>(date.getHours())
    let minutes = ref<number | string>(date.getMinutes())
    let seconds = ref<number | string>(date.getSeconds())
  //更新日期
    updateTime()
    function updateTime() {
        const dates = new Date()
        //只需要修改hour,minutes,seconds的value即可，让它们的 value 等于 当前时间（还有补0判断）
        hour.value = dates.getHours()
        hour.value = dates.getHours() < 10 ? '0' + hour.value : dates.getHours()

        minutes.value = dates.getMinutes()
        minutes.value = dates.getMinutes() < 10 ? '0' + minutes.value : dates.getMinutes()

        // seconds.value = dates.getSeconds()
        // seconds.value = dates.getSeconds() < 10 ? '0' + seconds.value : dates.getSeconds()
    } 
    let time = setInterval(updateTime,1000)
    //关闭页面时卸载定时器
    onUnmounted(()=>{
        clearInterval(time)
    })
</script>

<style scoped>
    .clock {
        font-size: 220px;
        color: white;
    }
</style>