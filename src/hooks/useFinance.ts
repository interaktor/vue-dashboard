import {ref,watch,computed} from 'vue'
export default function() {
    const finance = ref([
        {id:crypto.randomUUID(),icon:'🍜',type:'Ex',name:'noodles',date:'today',money:10}
    ])

    if(localStorage.getItem('finance')) {
       let data:any = localStorage.getItem('finance')
       let fin_data = JSON.parse(data)
       //这里不能用push是因为，push只能一个，每个新增数据都会存入localStorage，刷新时直接把存储里面的所以替换掉finance.value
       finance.value = fin_data
    }

    watch(finance,(newVal,oldVal)=>{
        localStorage.setItem('finance',JSON.stringify(finance.value))
    //这里不加deep:true是没法删除的，因为默认watch只看finance而不看它的value
    },{deep:true})

    //balance in ex计算
    const income = computed(()=>{
        let total = 0
        for(let val of finance.value){
            if(val.type === 'In'){
                total += val.money
            } 
        }
        return total
    })
    const expense = computed(()=>{
        let total = 0
        for(let val of finance.value){
            if(val.type === 'Ex'){
                total += val.money
            } 
        }
        return total
    })
    const balance = computed(()=>{
        return  income.value - expense.value
    })

    return {finance,balance,income,expense}
}