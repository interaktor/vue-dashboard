<template>
    <div class="fin_modal">
        Expense:
        <select name="" id="" v-model="category">
            <option value="🍜">Food</option>
            <option value="🚗">Car</option>
            <option value="📚">Study</option>
            <option value="🎮">Game</option>
            <option value="line">------</option>
             <option value="💼">Salary</option>
            <option value="📈">Investment</option>
            <option value="🧧">Bonus</option>
            <option value="🪙">Other Income</option>
        </select>
        In:
        <input type="radio" name="In_Ex" value="In" v-model="type">
        Ex:
        <input type="radio" name="In_Ex" value="Ex" v-model="type">
        <br>
        Name:
        <input type="text" v-model="name">
         <br>
        Price:
        <input type="number" v-model="money">
         <br>
        <button @click="sendData">OK</button>
    </div>
</template>

<script setup lang='ts'>
    import {ref} from 'vue'
    const emit = defineEmits<{submit:[data:{category:string,type:string,name:any,money:number}]}>()
    let name = ref('')
    let money = ref()
    let category = ref()
    let type = ref()
    const sendData = ()=> {
        emit('submit',{
            category:category.value,
            type:type.value,
            name:name.value,
            money:Number(money.value)
        })
    }
</script>

<style scoped>
    .fin_modal {
        position: absolute;
        left: 40%;
        top: 35%;
        width: 290px;
        height: 150px;
        background: greenyellow;
    }
</style>