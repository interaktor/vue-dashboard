<template>
  <div class="home">
    <!-- 1. Clock 区域 -->
    <div class="card clock">
      <Clock />
    </div>

    <!-- 2. 右上角两个独立方块（去掉外层 .null） -->
    <div class="card box1"></div>
    <div class="card box2"></div>

    <!-- 3. 左下 Calendar 区域 -->
    <div class="card calendar">
        <table>
            <thead>
                <td>Su</td>
                <td>Mo</td>
                <td>Tu</td>
                <td>We</td>
                <td>Th</td>
                <td>Fr</td>
                <td>Sa</td>
            </thead>

            <tbody>
                <tr v-for="(tr,Rid) in SevenArr" :key="Rid">
                    <td v-for="(td,Did) in tr" :key="Did" :class="{today: displayNow(td,year,month)}">{{ td }}</td>
                </tr>
            </tbody>
        </table>
    </div>

    <!-- 4. 右下 Todo 和 Finance（去掉外层 .todo_finance） -->
    <div class="card todo">
       <ul v-for="value in list">
        <li>{{ value.title }}</li>
        <li>{{ value.info }}</li>
        <li>{{ value.date }}</li>
       </ul>
    </div>
    <div class="card finance">
        <div>Balance: ${{ balance }}</div>
        <div>Income: +${{ income }}</div>
        <div>Expense: -${{ expense }}</div>
    </div>
  </div>
</template>

<script setup lang="ts">
import {computed} from 'vue'
import Clock from '@/components/Clock.vue';
import useTodo from '@/hooks/useTodo';
import useFinance from '@/hooks/useFinance';
import useCalendar from '@/hooks/useCalendar';
const {tasks} = useTodo()
const {balance,income,expense} = useFinance()
const {SevenArr,displayNow,year,month} = useCalendar()
let list = computed(()=>{
    return tasks.value.slice(0,3)
    
})
</script>

<style scoped>
.today {
    background: lightblue;
}
/* 建议用 class 控制圆角，避免 * 选择器影响到内部小元素 */
.home,
.card {
  border-radius: 24px;
  box-sizing: border-box;
}

.home {
  display: grid;
  /* 划分 4 等份列、3 等份行（比写死 200px 更不容易溢出） */
  grid-template-columns: repeat(4, 1fr);
  grid-template-rows: repeat(3, 1fr);
  gap: 20px;

  /* 直接在父容器上定义整体大小和间距 */
  width: 100%;
  height: 730px;
  padding: 15px;
  margin: 0 auto;
  background: #fff;

  /* 画图纸：对应 4 列 × 3 行 */
  grid-template-areas:
    "clock    clock    box1     box2"
    "calendar calendar todo     todo"
    "calendar calendar finance  finance";
}

/* 卡片通用样式：不写死宽高，自动填满自己所在的网格区域 */
.card {
  border: 2px solid #333;
  padding: 16px;
  overflow: hidden; /* 防止内部组件（如 Clock）撑破圆角 */
}

/* 各自对号入座 */
.clock {
  grid-area: clock;
  background: #000;
  color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  
}

.box1 {
  grid-area: box1;
  background: lightblue;
}

.box2 {
  grid-area: box2;
  background: lightblue;
}

.calendar {
  grid-area: calendar;
  border-color: #a5c8e4;
}


.todo {
  grid-area: todo;
  display: flex;
  flex-direction: row;
  justify-content: space-between;
}

.finance {
  grid-area: finance;
}
</style>