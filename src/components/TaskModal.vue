<template>
        <div class="task-modal">
            <input type="text" placeholder="title" v-model="title">
            <input type="text" placeholder="info" v-model="info">
            <button @click="sendData">OK</button>
        </div>
</template>

<script setup lang='ts'>
    import {ref} from 'vue'
    //这里不需要传false，只需要用空emit调用一下父组件那边的函数，让父组件函数完成赋值false即可
    const emit = defineEmits<{submit:[data:{title:any;info:any}]}>()
    const title = ref('')
    const info = ref('')
    //在这里提前把emit打包成一个函数，存我们需要的数据
    const sendData = () =>{
        emit('submit',{
            title: title.value,
            info: info.value,
        })
        // 提交后清空输入框
        // title.value = ''
        // info.value = ''
    }
</script>

<style scoped>
 .task-modal {
        width: 200px;
        height: 100px;
        background: lightblue;
        position: fixed;
        top: 20%;
        left: 40%;
    }

</style>