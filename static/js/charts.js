// ===== 1. 分类占比饼图 =====
async function initCategoryPie() {
    const res = await fetch('/admin/dashboard/api/category-pie');
    const {data} = await res.json();
    const chart = echarts.init(document.getElementById('categoryPie'));
    chart.setOption({
        title: {text: '农产品类别占比', left: 'center'},
        tooltip: {trigger: 'item', formatter: '{b}: {c}种 ({d}%)'},
        series: [{
            type: 'pie', radius: ['40%', '70%'],
            label: {formatter: '{b}\n{d}%'},
            data: data,
            emphasis: {itemStyle: {shadowBlur: 10}},
            itemStyle: {
                color: params => ['#27ae60','#2ecc71','#3498db','#f39c12','#e74c3c','#9b59b6','#1abc9c','#e67e22'][params.dataIndex]
            }
        }]
    });
}

// ===== 2. 销量排行柱状图 =====
async function initSalesRanking() {
    const res = await fetch('/admin/dashboard/api/sales-ranking');
    const {data} = await res.json();
    const chart = echarts.init(document.getElementById('salesRanking'));
    chart.setOption({
        title: {text: '农产品销量排行', left: 'center'},
        tooltip: {trigger: 'axis'},
        xAxis: {type: 'value', name: '销量'},
        yAxis: {type: 'category', data: data.map(d => d.name).reverse(), axisLabel: {fontSize: 11}},
        series: [{
            type: 'bar', data: data.map(d => d.value).reverse(),
            itemStyle: {color: '#27ae60', borderRadius: [0, 4, 4, 0]},
            label: {show: true, position: 'right'},
        }]
    });
}

// ===== 3. 价格趋势折线图（含预测） =====
async function initPriceTrend(productId = 1) {
    const [trendRes, predRes] = await Promise.all([
        fetch('/admin/dashboard/api/price-trend?product_id=' + productId),
        fetch('/admin/dashboard/api/price-predict?product_id=' + productId)
    ]);
    const {data} = await trendRes.json();
    const predData = await predRes.json();

    const allDates = [...data.dates, ...(predData.data ? predData.data.months : [])];
    const predValues = predData.data
        ? [...new Array(data.dates.length).fill(null), ...predData.data.values]
        : [];

    const chart = echarts.init(document.getElementById('priceTrend'));
    const seriesConfig = [
        {name: '零售价', type: 'line', data: data.retail, smooth: true, lineStyle: {width: 2}, itemStyle: {color: '#27ae60'}},
        {name: '市场价', type: 'line', data: data.market, smooth: true, itemStyle: {color: '#3498db'}},
        {name: '批发价', type: 'line', data: data.wholesale, smooth: true, itemStyle: {color: '#f39c12'}},
    ];
    if (predData.data) {
        seriesConfig.push({
            name: '预测零售价', type: 'line', data: predValues, smooth: true,
            lineStyle: {type: 'dashed', color: '#e74c3c', width: 2},
            itemStyle: {color: '#e74c3c'},
        });
    }
    chart.setOption({
        title: {text: '价格趋势（含预测）', left: 'center'},
        tooltip: {trigger: 'axis'},
        legend: {data: seriesConfig.map(s => s.name), bottom: 0},
        xAxis: {type: 'category', data: allDates},
        yAxis: {type: 'value', name: '元'},
        series: seriesConfig,
    });
}

// ===== 4. 产地分布 =====
async function initOriginDistribution() {
    const res = await fetch('/admin/dashboard/api/origin-distribution');
    const {data} = await res.json();
    const chart = echarts.init(document.getElementById('originDistribution'));
    chart.setOption({
        title: {text: '产地分布统计', left: 'center'},
        tooltip: {trigger: 'axis'},
        xAxis: {type: 'category', data: data.map(d => d.name), axisLabel: {rotate: 30, fontSize: 10}},
        yAxis: {type: 'value'},
        series: [{type: 'bar', data: data.map(d => d.value), itemStyle: {color: '#3498db', borderRadius: [4, 4, 0, 0]}}]
    });
}

// ===== 5. 月度销售额 =====
async function initMonthlySales() {
    const res = await fetch('/admin/dashboard/api/monthly-sales');
    const {data} = await res.json();
    const chart = echarts.init(document.getElementById('monthlySales'));
    chart.setOption({
        title: {text: '月度销售额', left: 'center'},
        tooltip: {trigger: 'axis'},
        xAxis: {type: 'category', data: data.map(d => d.month)},
        yAxis: {type: 'value', name: '元'},
        series: [{
            type: 'line', data: data.map(d => d.value), smooth: true,
            areaStyle: {color: 'rgba(39,174,96,0.15)'},
            itemStyle: {color: '#27ae60'},
        }]
    });
}

// ===== 6. 中国地图（加分项A） =====
let chinaGeoJSON = null;
async function loadChinaMap() {
    const res = await fetch('https://geo.datav.aliyun.com/areas_v3/bound/100000_full.json');
    chinaGeoJSON = await res.json();
    echarts.registerMap('china', chinaGeoJSON);
}

async function initChinaMap() {
    if (!chinaGeoJSON) await loadChinaMap();
    const res = await fetch('/admin/dashboard/api/china-map');
    const {data} = await res.json();
    const maxVal = Math.max(...data.map(d => d.value), 1);
    const chart = echarts.init(document.getElementById('chinaMap'));
    chart.setOption({
        tooltip: {
            trigger: 'item',
            backgroundColor: 'rgba(13, 99, 27, 0.9)',
            borderColor: '#0d631b',
            textStyle: { color: '#fff', fontSize: 14 },
            formatter: function(p) {
                var val = p.data && p.data.value ? p.data.value + ' 种农产品' : '暂无数据';
                return '<strong style="font-size:16px">' + p.name + '</strong><br/>' + val;
            }
        },
        visualMap: {
            min: 0,
            max: maxVal,
            left: 20,
            bottom: 20,
            calculable: true,
            orient: 'vertical',
            itemWidth: 16,
            itemHeight: 140,
            textStyle: { color: '#333', fontSize: 12 },
            inRange: {
                color: ['#f0f9e8', '#bae8bc', '#7bcd7b', '#43a047', '#2e7d32', '#1b5e20']
            },
            text: ['多', '少'],
        },
        series: [{
            type: 'map',
            map: 'china',
            roam: 'scale',
            scaleLimit: { min: 1, max: 3 },
            zoom: 1.2,
            top: '5%',
            bottom: '8%',
            itemStyle: {
                borderColor: '#fff',
                borderWidth: 1.5,
                areaColor: '#f0f9e8',
                shadowBlur: 4,
                shadowColor: 'rgba(0,0,0,0.08)',
            },
            label: {
                show: true,
                fontSize: 9,
                color: '#555',
            },
            emphasis: {
                label: { show: true, fontSize: 14, fontWeight: 'bold', color: '#0d631b' },
                itemStyle: {
                    areaColor: '#c8e6c9',
                    borderColor: '#0d631b',
                    borderWidth: 2,
                    shadowBlur: 20,
                    shadowColor: 'rgba(13,99,27,0.3)',
                }
            },
            select: {
                label: { show: true, color: '#fff' },
                itemStyle: { areaColor: '#0d631b' }
            },
            data: data,
        }]
    });
    chart.on('click', function(params) {
        if (params.data && params.data.value > 0) {
            Swal.fire({
                title: '<span style="color:#0d631b">' + params.name + '</span>',
                html: '<p style="font-size:18px">农产品数量: <strong style="color:#0d631b">' + params.data.value + ' 种</strong></p>',
                icon: 'info',
                confirmButtonColor: '#0d631b',
            });
        }
    });
}

// ===== 初始化所有图表 =====
document.addEventListener('DOMContentLoaded', function() {
    if (document.getElementById('categoryPie')) {
        initCategoryPie();
        initSalesRanking();
        initPriceTrend(1);
        initOriginDistribution();
        initMonthlySales();
        initChinaMap();
    }
});
