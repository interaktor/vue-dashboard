    <template>
        <div class="todo">
            <!-- todolist_left -->
        <div class="todolist">
            <h1>Today</h1>
            <div class="time_btn">
                <span>{{weekArr[week]}} {{monthArr[month]}} {{day}}</span>
                <button @click="model_isShow = true">add Task</button>
            </div>
            <ul>
                <li v-for="task in tasks" :key="task.id" :class="{li_done:task.done === true}">
                    <input type="checkbox" name="" id="" v-model="task.done">
                    <div class="text">
                        <a href="javascript:;" class="title" @click="title(task)">{{ task.title }}</a><br>
                        <span>{{ task.info }}</span>&nbsp;
                        <span>{{task.date}}</span>
                    </div>
                    <span class="fav" @click="task.favorites = !task.favorites">{{ task.favorites === true ? '★' : '☆' }}</span>
                </li>
            </ul>
            <TaskModal v-if="model_isShow" @submit="submit"></TaskModal>
        </div>

        <!-- todolist_right -->
            <div class="todolist_info">
                <div class="task">
                    <h1>Task:</h1>
                    <input v-if="active_task != null ? active_task.title : null" v-model="change_title" > <!-- 因为Input这里无法显示原本数据，用placeholder代替-->
                    <br>
                    <input v-if="active_task != null ? active_task.info : null" v-model="change_info" >
                    <br>
                    <button v-show="active_task != null" @click="del()">Delete</button>
                    <button v-show="active_task != null" @click="cha()">Change</button>
                </div>
            </div>

        </div>
        
    </template>

    <script setup lang='ts'>
        import {ref} from 'vue'
        import useTodo from '@/hooks/useTodo';
        import TaskModal from '@/components/TaskModal.vue';
        const {tasks} = useTodo()

        //1.addtask弹窗相关代码
        const model_isShow = ref(false)
        const date = new Date()
        const month = date.getMonth()
        const monthArr = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
        const weekArr = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat']
        const day = date.getDate()
        const week = date.getDay()
        //这个data用来接收Model提交的
        function submit(data:{title:any;info:any}) {
            model_isShow.value = false
            tasks.value.push({id:crypto.randomUUID(),done:false,title:data.title,info:data.info,date:`${monthArr[month]} ${day}`,favorites:false})
        }
        
        //2.点击title显示右侧详细信息
        let active_task = ref()
        let del_now = ref()
        //点击a标签获取tasks的task数据  
        function title(task:any) {
            active_task.value = task
            del_now.value = task

            //每次点击把当前的数据给 change_title/info 这样就不用placeholder，并且解决了切换显示上一个'输入中'问题
            change_title.value = task.title
            change_info.value  = task.info

            console.log(active_task.value);
            
        }

        //3.点击删除按钮 删除对应数据
        function del() {
            //a.这里是tasks用的findIndex所以里面的数据源直接用的tasks的，itme 就是数据源里面的每一个数据
            //b.然后找item.id也就是源数据里面对象的每一个 id，遍历循环和 del_now.value.id 进行对比
            //c.findIndex返回的是找到的数组的「下标」，找不到返回-1
            let now = tasks.value.findIndex(item => item.id === del_now.value.id)
            //通过下标删除当前点击的list
            tasks.value.splice(now,1)

            //删除后把 点击状态 和 删除状态 清空
            active_task.value = null
            del_now.value = null
            
        }

        //修改右侧详细信息
        let change_title = ref()
        let change_info = ref()
        function cha(){
            active_task.value.title = change_title.value
            active_task.value.info = change_info.value
        }
    </script>

<style scoped>
    .todo {
        display: flex;
        flex-direction: row;
    }
    .todolist {
        display: flex;
        flex-direction: column;
        gap: 10px;
        width: 70.87%;
        padding: 10px;
        background: lightslategray;
        
    }
    h1 {
        font-size: 39px;
    }
    .time_btn {
        display: flex;
        justify-content:space-between;
    }
    ul {
        overflow-y: scroll;
        height: 628px;
    }
    li {
        display: flex;
        padding: 10px 0;
        gap: 10px;
    }
    li a {
        color: white;
        text-decoration: none;
    }
    li .text span {
        margin-left: auto;
    }
    .text{
        flex: 1;
    }
    .li_done {
        text-decoration: line-through;
        font-style: italic;
    }
    .fav {
        cursor: pointer;
    }
   
    .todolist_info {
        width: 29.13%;
        padding: 10px;
        background: lightgoldenrodyellow;
    }
</style>