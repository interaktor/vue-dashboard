import {computed} from 'vue'

export default function() {
    const date = new Date()
    let month = date.getMonth()
    let year = date.getFullYear()


    //计算出日期和数据
    let dataArr = computed(()=>{
        //用来存这个月的数据（包括前面有多少空格和这个月有多少天）
        let arr = []

        //当月第一天是周几（用来算出前面有多少个空格子）
        let firstDate = new Date(year,month,1) 
        let firstWeek = firstDate.getDay()

        //当月一共有多少天（用来算出有多少天）
        //lastDate：是获取下个月的第0天，但并没有，也就是上个月的最后一天(29,30)，但是它这里面不仅仅只有天数，还有年月等各种信息
        let lastDate = new Date(year, month + 1, 0)
        let totalDay = lastDate.getDate()

        //用算出来的fistWeek来补充前面的空格子
        for(let i=0;i<firstWeek;i++) {
            arr.push('')
        }

        //用算出来的totalDay来补充剩下的天数
        for(let j=1;j<=totalDay;j++) {
            arr.push(j)
        }

        //最终当月所以的空格 和 天数都统计完成
        return arr
    })


    //把还未加工好的 dataArr 打包成要显示的格式
    let SevenArr = computed(()=>{
        let list = []
        for(let i=0;i<dataArr.value.length;i+=7) {
            //一行7个数据，i每次加7，取也刚好取7个

            //slice（切片）不改原数组，只负责“复制截取”；
            //splice（拼接）会直接修改原数组，能同时做“删除、替换、插入”。
            list.push(dataArr.value.slice(i,i+7))
        }
        return list
    })

       //显示当天判断
    //这里td可能是 空格子 所以要加string
    function displayNow(td:number | string, year:number, month:number) {
        //直接用return可以返回true或false 
        //主要是判断Home传过来的td这个数，和当天匹配不（year和month是防止在下一个月显示一模一样的天数，这里可以不弄，因为没法切换到下一个月）
        return td === date.getDate() && year === date.getFullYear() && month === date.getMonth()
    }

    return {SevenArr,displayNow,year,month}
}