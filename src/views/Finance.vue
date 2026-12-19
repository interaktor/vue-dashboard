<template>
    <div class="finance">
        <div class="finance_left">
            <div class="count">
                <div class="amount">
                    <p>Balance</p>
                   {{ balance.toFixed(2) }}
                </div>
                <div class="In">
                   +${{ income.toFixed(2) }}
                </div>
                <div class="Ex">
                   -${{ expense.toFixed(2) }}
                </div>
            </div>

            <div class="add">
                <span id="add_left">
                    <span class="add_text">Finance</span>
                    <button @click="fn_filter(all_)" >{{ all_}}</button>
                    <button @click="fn_filter(in_)">{{ in_ }}</button>
                    <button @click="fn_filter(ex_)">{{ex_}}</button>
                </span>
                <button @click="fin_modal = true">add</button>
            </div>

            <div class="list">
                <ul>
                    <li v-for="value in show_list">
                        <span id="list_left">
                            <p>{{ value.icon }}</p>
                            <p>{{ value.name }}</p>
                        </span>
                        <p>{{ value.date}}</p>
                        <p>{{ value.type }}</p>
                        <p>${{ value.money  }}</p>
                        <p class="pointer" @click="del(value)">❌</p>
                    </li>
                </ul>
            </div>

            <FinanceModal v-if="fin_modal" @submit="send"></FinanceModal>
        </div>
       
        <div class="finance_right">
            <h1>Categories:</h1>
            <p>Ex:</p>
            <div>
                🍜 -${{ EX.food }}
            </div>
            <div>
                🚗 -${{ EX.car }}
            </div>
            <div>
                📚 -${{ EX.study }}
            </div>
            <div>
                🎮 -${{ EX.game }}
            </div>
            <br>
            <p>In:</p>
            <div>
                💼 +${{ IN.salary }}
            </div>
            <div>
                📈 +${{ IN.investment }}
            </div>
            <div>
                🧧 +${{ IN.bonus }}
            </div>
            <div>
                🪙 +${{ IN.other_income }}
            </div>
        </div>
    </div>
    
</template>

<script setup lang='ts'> 
    import {computed, ref, vShow} from 'vue'
    import FinanceModal from '@/components/FinanceModal.vue';
    import useFinance from '@/hooks/useFinance';
    const {finance,balance,income,expense} = useFinance()

    //账单列表
    const date = new Date()
    const month = date.getMonth()
    const day = date.getDate()
    const monthArr = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    const fin_modal = ref(false)
    function send(data:{category:string,type:string,name:any,money:number}) {
        fin_modal.value = false
        finance.value.push({id:crypto.randomUUID(),icon:data.category,type:data.type,name:data.name,date:`${monthArr[month]} ${day}`,money:data.money})
    }

    //---balance in ex计算---已搬到useFinance

    //分类筛选
    let in_ = 'In'
    let ex_ = 'Ex'
    let all_ = 'All'
    let _filter = ref('All')
    function fn_filter(val:any) {
       _filter.value = val
       
    }
    let show_list = computed(()=>{
        if(_filter.value === 'All') {
            return finance.value
        }
        return finance.value.filter( val => val.type === _filter.value)
    })
    
    //删除
    function del(val:any) {
       let now = finance.value.findIndex(item => item === val)
       //splice(起始，多少个)
        finance.value.splice(now,1)
        
    }


    const EX = computed(()=>{
        let food = 0
        let car = 0
        let study = 0
        let game = 0
        for(let val of finance.value) {
            if(val.icon === '🍜' && val.type === 'Ex') {
                food += val.money
            }else if(val.icon === '🚗' && val.type === 'Ex') {
                car +=val.money
            }else if(val.icon === '📚' && val.type === 'Ex') {
                study +=val.money
            }else if(val.icon === '🎮' && val.type === 'Ex') {
                game +=val.money
            }
        }
        // 突然想到，如果用对象，就不需要写那么多重复的东西了。然后我试着将返回的值改成对象类型，然后这个food的它也变成了对象类型新发现
        return {food,car,study,game}
    })
    const IN = computed(()=>{
        let salary = 0
        let investment = 0
        let bonus = 0
        let other_income = 0
        for(let val of finance.value) {
            if(val.icon === '💼' && val.type === 'In') {
                salary += val.money
            }else if(val.icon === '📈' && val.type === 'In') {
                investment +=val.money
            }else if(val.icon === '🧧' && val.type === 'In') {
                bonus +=val.money
            }else if(val.icon === '🪙' && val.type === 'In') {
                other_income +=val.money
            }
        }
        return {salary,investment,bonus,other_income}
    })
</script>

<style scoped>
.pointer {
    cursor: pointer;
}
    img {
        height: 40px;
    }
    .finance {
        display: flex;  
    }
    .finance_left {
       display: flex;
       flex-direction: column;
       width: 71.8%;
       gap: 20px;
       padding: 10px;
    }
    .count {
        display: flex;
        gap: 15px;
    }
    .count .amount {
        width: 360px;
        height: 200px;
        border-radius: 10px;
        background: lightgrey;
        
    }
    .count .In,.Ex {
        width: 250px;
        height: 200px;
        border-radius: 10px;
    }
    .count .In {
        background: lightgreen;
    }
    .count .Ex {
        background: lightcoral;
    }
    .add {
        display: flex;
        justify-content: space-between;
    }
    #add_left {
        display: flex;
        gap: 25px;
    }
    ul {
        height: 450px;
        overflow-y:scroll
    }
    .list ul li {
        display: flex;
        align-items: center;
        justify-content: space-between;
        width: 100%;
        height: 60px;
        border-radius: 5px;
        padding: 0 5px;
        margin-bottom: 20px;
        background: lightgoldenrodyellow;
    }
    #list_left {
        display: flex;
        gap:15px;
        align-items: center;
    }



    .finance_right {
        display: flex;
        flex-direction: column;
       width: 70%;
        padding: 10px;
        
    }
    .finance_right div {
        font-size: 25px;
    }
    .finance_right p {
        font-size: 25px;
    }
</style>