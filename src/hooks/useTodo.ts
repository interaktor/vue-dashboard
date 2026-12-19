import {ref,watch} from 'vue'
export default function() {
    //tasks
    const tasks = ref([
        //这里要用一个示例放着，如果TS发现这里没东西，那TS会默认为never[]，Todo.vue那边又有一个对象传进来，那么它就不能接收
        //还可以使用interface来定义规则
        {id:crypto.randomUUID(),done:false,title:'study',info:'information',date:'today',favorites:true}
    ])
    
    //刷新时检测是否有localStorage
    if(localStorage.getItem('todo')) {
        let data:any = localStorage.getItem('todo')
        let localStorage_todo = JSON.parse(data)
        tasks.value = localStorage_todo
    }

    //watch
    watch(tasks,(newVal,oldVal)=>{
        //a.每当数据tasks发生改变时，就会执行setItem。deep:true就是把深层的fav和checkbox等都记录下来了，当数据删除时也会触发watch
        //b.所以根本不需要在del那里添加东西，当数据'增删改'的时候，都会执行watch，重新set最新的item，所以才会有删除的效果
        //c.也就是你操作的东西只要触及到了tasks，不管那个是数据是什么状态，watch都会第一时候去执行localStorage重新覆盖
        //提示：如果没有deep:true那就无法检测到tasks里面对象的详细信息
        //总结：别去追着操作跑，去追着数据跑！（只管主体，不管影子）
        localStorage.setItem('todo',JSON.stringify(tasks.value))
    },{deep:true})
    return {tasks}
}